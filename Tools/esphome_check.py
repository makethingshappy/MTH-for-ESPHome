#!/usr/bin/env python3
"""
Check an ESPHome GPIO config against the two host-map.yaml files it is built from
(module + carrier), and print the channel table for the devices.esphome.io page.

Usage:
  esphome_check.py MODULE_HOST_MAP CARRIER_HOST_MAP CONFIG.yaml [--board NAME] [--table]

  --board NAME  for carriers whose host-map has a `boards:` section (IoTbase NANO,
                IoTsmart XIAO): the plug-in board to check against, e.g. esp32-s3-nano
                or xiao-esp32s3.

Checks (exit code 1 on any ERROR):
  - every module channel with a HOST line exists in the config under the same name
  - GPIO number == carrier host map (AP line -> GPIO)
  - inverted == (active: low)
  - entity kind: DI -> binary_sensor, outputs -> switch
  - I2C SDA/SCL == carrier host map
  - no extra GPIO entities in the config
  - latching relays (type relay_latching): hbridge switch under the same name, on_pin / off_pin ==
    expander bits IN1 / IN2, state restored after a restart (not ALWAYS_ON / ALWAYS_OFF), and the
    enable line (nSLEEP) == carrier host map, not inverted, ALWAYS_ON, placed before the relays
  - module/carrier revision in host-map matches the version in the config file name
    (iotextra-<module>-v3-02-...-v2-01-...)
--table prints the Markdown table (two halves side by side) built from the host maps.
"""
import re
import sys

import yaml

OUTPUT_TYPES = {"npn", "mosfet", "ssr", "relay_spst", "relay_spdt", "relay"}
INPUT_TYPES = {"DI"}


class Loader(yaml.SafeLoader):
    pass


Loader.add_multi_constructor("!", lambda loader, suffix, node: None)


def load(path):
    with open(path, encoding="utf-8") as f:
        return yaml.load(f, Loader=Loader)


def gpio_num(value):
    m = re.fullmatch(r"(?:GPIO)?(\d+)", str(value))
    return int(m.group(1)) if m else None


def expander_bit(pin, hubs):
    """Return "P<n>" for a pin of a pca9554 hub defined in the config, else None."""
    if not isinstance(pin, dict) or pin.get("pca9554") not in hubs or pin.get("inverted"):
        return None
    return f"P{pin.get('number')}"


def check_latching(channels, host, cfg):
    """Check channels of type relay_latching. Returns (checked names, enable GPIOs, errors)."""
    switches = cfg.get("switch") or []
    hubs = {h.get("id") for h in cfg.get("pca9554") or []}
    relays = {s.get("name"): s for s in switches if s.get("platform") == "hbridge"}
    latching = {n: c for n, c in channels.items() if c.get("type") == "relay_latching"}
    checked, enables, errors = set(), set(), []
    for name, ch in latching.items():
        item = relays.get(name)
        if item is None:
            errors.append(f"{name}: hbridge switch missing in config")
            continue
        checked.add(name)
        for key, sig in (("on_pin", "IN1"), ("off_pin", "IN2")):
            bit = expander_bit(item.get(key), hubs)
            if bit != ch[sig]:
                errors.append(f"{name}: {key} is {bit}, host-map says {sig} = {ch[sig]}")
        if not str(item.get("restore_mode", "ALWAYS_OFF")).startswith("RESTORE_"):
            errors.append(f"{name}: restore_mode must be RESTORE_..., the relay keeps its position without power")
        enables.add(ch["enable"])
    for name in relays:
        if name not in latching:
            errors.append(f"{name}: in config but not a latching relay of the module host-map")
    first_relay = next((i for i, s in enumerate(switches) if s.get("platform") == "hbridge"), None)
    gpios = set()
    for ap in enables:
        want = host[ap]
        gpios.add(want)
        for i, s in enumerate(switches):
            pin = s.get("pin")
            num = gpio_num(pin.get("number") if isinstance(pin, dict) else pin)
            if s.get("platform") != "gpio" or num != want:
                continue
            if isinstance(pin, dict) and pin.get("inverted"):
                errors.append(f"enable {ap}: must not be inverted")
            if s.get("restore_mode") != "ALWAYS_ON":
                errors.append(f"enable {ap}: restore_mode must be ALWAYS_ON")
            if i > first_relay:
                errors.append(f"enable {ap}: must be placed before the hbridge switches")
            break
        else:
            errors.append(f"enable {ap}: no gpio switch on GPIO{want}")
    return checked, gpios, errors


def main(argv):
    table = "--table" in argv
    args = [a for a in argv if a != "--table"]
    board = None
    if "--board" in args:
        i = args.index("--board")
        board = args[i + 1] if i + 1 < len(args) else None
        del args[i:i + 2]
    if len(args) != 3:
        print(__doc__)
        return 2
    mod_path, car_path, cfg_path = args
    mod, car, cfg = load(mod_path), load(car_path), load(cfg_path)
    errors, notes = [], []
    if "host" not in car:
        boards = car.get("boards") or {}
        if board not in boards:
            print(f"carrier host-map has several boards, use --board with one of: {', '.join(boards)}")
            return 2
        car = dict(car, host=boards[board]["host"])

    host = {k: int(v) for k, v in car["host"].items() if re.fullmatch(r"AP\d", k)}
    channels = mod["channels"]

    # revision vs file name
    fn = cfg_path.replace("\\", "/").split("/")[-1]
    vers = re.findall(r"-v(\d+-\d+)", fn)
    if len(vers) == 2:
        for label, ver, rev in (("module", vers[0], str(mod["revision"])),
                                ("carrier", vers[1], str(car["revision"]))):
            if ver.replace("-", ".") != rev:
                errors.append(f"{label} revision: file name says {ver}, host-map says {rev}")
    else:
        errors.append(f"file name has no two -vX-XX versions: {fn}")

    latching, enable_gpios, latching_errors = check_latching(channels, host, cfg)
    errors += latching_errors

    # config entities
    entities = {}
    for kind in ("binary_sensor", "switch"):
        for item in cfg.get(kind) or []:
            if item.get("platform") != "gpio":
                continue
            pin = item["pin"]
            if isinstance(pin, dict):
                num, inv = gpio_num(pin.get("number")), bool(pin.get("inverted", False))
            else:
                num, inv = gpio_num(pin), False
            if num in enable_gpios and kind == "switch" and "name" not in item:
                continue  # enable line of the latching relays, checked above
            entities[item.get("name", item.get("id"))] = (kind, num, inv)

    checked = set()
    for name, ch in channels.items():
        ap, typ = ch.get("ap"), ch.get("type")
        if typ == "relay_latching":
            continue
        if ap is None or (typ not in OUTPUT_TYPES and typ not in INPUT_TYPES):
            notes.append(f"skipped {name} (type {typ})")
            continue
        want_kind = "binary_sensor" if typ in INPUT_TYPES else "switch"
        want_gpio = host[ap]
        want_inv = ch.get("active") == "low"
        if name not in entities:
            errors.append(f"{name}: missing in config")
            continue
        kind, num, inv = entities[name]
        checked.add(name)
        if kind != want_kind:
            errors.append(f"{name}: is {kind}, host-map type {typ} needs {want_kind}")
        if num != want_gpio:
            errors.append(f"{name}: GPIO{num} in config, host-map says {ap} = GPIO{want_gpio}")
        if inv != want_inv:
            errors.append(f"{name}: inverted={inv} in config, host-map active={ch.get('active')}")
    for name in entities:
        if name not in checked:
            errors.append(f"{name}: in config but not a channel of the module host-map")

    # I2C
    i2c = cfg.get("i2c")
    if isinstance(i2c, list):
        i2c = i2c[0]
    if i2c:
        for key, hk in (("sda", "SDA"), ("scl", "SCL")):
            if gpio_num(i2c.get(key)) != int(car["host"]["I2C"][hk]):
                errors.append(f"i2c {key}: GPIO{gpio_num(i2c.get(key))} in config, "
                              f"host-map says GPIO{car['host']['I2C'][hk]}")
    else:
        notes.append("no i2c block in config")

    print(f"module : {mod['product']} {mod['revision']}  ({mod_path})")
    print(f"carrier: {car['product']} {car['revision']}  ({car_path})")
    print(f"config : {fn}")
    for n in notes:
        print("note :", n)
    for e in errors:
        print("ERROR:", e)
    print("RESULT:", "FAILED" if errors else f"OK ({len(checked) + len(latching)} channels checked)")

    if table:
        rows = [(n, c["ap"], host[c["ap"]]) for n, c in channels.items()
                if c.get("ap") and (c.get("type") in OUTPUT_TYPES or c.get("type") in INPUT_TYPES)]
        print()
        if len(rows) > 4:
            half = (len(rows) + 1) // 2
            print("| Channel | HOST line | GPIO | Channel | HOST line | GPIO |")
            print("|---|---|---|---|---|---|")
            for i in range(half):
                l = rows[i]
                r = rows[i + half] if i + half < len(rows) else None
                left = f"| {l[0]} | {l[1]} | GPIO{l[2]} |"
                right = f" {r[0]} | {r[1]} | GPIO{r[2]} |" if r else " | | |"
                print(left + right)
        else:
            print("| Channel | HOST line | GPIO |")
            print("|---|---|---|")
            for n, ap, g in rows:
                print(f"| {n} | {ap} | GPIO{g} |")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
