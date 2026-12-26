# MTH for ESPHome

ESPHome configurations for [Make Things Happy](https://makethingshappy.io) IoTextra modules on IoTsmart and IoTbase platforms.

## ESPHome Compatibility Matrix

<!-- IOTEXTRA_ESPHOME_COMPATIBILITY_START -->
# IoTextra ESPHome Compatibility
| IoTextra Module | IoTsmart ESP32-S3 | IoTsmart XIAO + XIAO ESP32-S3 | IoTbase PICO + Waveshare ESP32-S3-Pico | IoTbase PICO + Raspberry Pi Pico W | IoTbase PICO + Raspberry Pi Pico 2 W | IoTbase NANO + Waveshare ESP32-S3-NANO | IoTbase Feather + Adafruit ESP32-C6 Feather |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Input | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTsmart_ESP32-S3/iotextra-input-v3-02-iotsmart-esp32s3-v2-01-gpio.yaml) | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTsmart_XIAO_XIAO-ESP32-S3/iotextra-input-v3-02-iotsmart-xiao-v2-01-xiao-esp32s3-gpio.yaml) | 🔲 | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTbase_PICO_Raspberry-Pi-Pico-W/iotextra-input-v3-02-iotbase-pico-v3-05-pico-w-gpio.yaml) | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTbase_PICO_Raspberry-Pi-Pico-2-W/iotextra-input-v3-02-iotbase-pico-v3-06-pico2-w-gpio.yaml) | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTbase_NANO_Waveshare-ESP32-S3-NANO/iotextra-input-v3-02-iotbase-nano-v3-06-ws-esp32s3-nano-gpio.yaml) | 🔲 |
| Relay | 🔲 | 🔲 | 🔲 | 🔲 | 🔲 | 🔲 | 🔲 |
| Relay2 | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTsmart_ESP32-S3/iotextra-relay2-v3-02-iotsmart-esp32s3-v2-01-gpio.yaml) | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTsmart_XIAO_XIAO-ESP32-S3/iotextra-relay2-v3-02-iotsmart-xiao-v2-01-xiao-esp32s3-gpio.yaml) | 🔲 | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTbase_PICO_Raspberry-Pi-Pico-W/iotextra-relay2-v3-02-iotbase-pico-v3-05-pico-w-gpio.yaml) | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTbase_PICO_Raspberry-Pi-Pico-2-W/iotextra-relay2-v3-02-iotbase-pico-v3-06-pico2-w-gpio.yaml) | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTbase_NANO_Waveshare-ESP32-S3-NANO/iotextra-relay2-v3-02-iotbase-nano-v3-06-ws-esp32s3-nano-gpio.yaml) | 🔲 |
| SSR Small | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTsmart_ESP32-S3/iotextra-ssr-small-v3-02-iotsmart-esp32s3-v2-01-gpio.yaml) | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTsmart_XIAO_XIAO-ESP32-S3/iotextra-ssr-small-v3-02-iotsmart-xiao-v2-01-xiao-esp32s3-gpio.yaml) | 🔲 | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTbase_PICO_Raspberry-Pi-Pico-W/iotextra-ssr-small-v3-02-iotbase-pico-v3-05-pico-w-gpio.yaml) | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTbase_PICO_Raspberry-Pi-Pico-2-W/iotextra-ssr-small-v3-02-iotbase-pico-v3-06-pico2-w-gpio.yaml) | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTbase_NANO_Waveshare-ESP32-S3-NANO/iotextra-ssr-small-v3-02-iotbase-nano-v3-06-ws-esp32s3-nano-gpio.yaml) | 🔲 |
| MOSFET2 | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTsmart_ESP32-S3/iotextra-mosfet2-v3-02-iotsmart-esp32s3-v2-01-gpio.yaml) | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTsmart_XIAO_XIAO-ESP32-S3/iotextra-mosfet2-v3-02-iotsmart-xiao-v2-01-xiao-esp32s3-gpio.yaml) | 🔲 | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTbase_PICO_Raspberry-Pi-Pico-W/iotextra-mosfet2-v3-02-iotbase-pico-v3-05-pico-w-gpio.yaml) | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTbase_PICO_Raspberry-Pi-Pico-2-W/iotextra-mosfet2-v3-02-iotbase-pico-v3-06-pico2-w-gpio.yaml) | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTbase_NANO_Waveshare-ESP32-S3-NANO/iotextra-mosfet2-v3-02-iotbase-nano-v3-06-ws-esp32s3-nano-gpio.yaml) | 🔲 |
| Quadro | 🔲 | 🔲 | 🔲 | 🔲 | 🔲 | 🔲 | 🔲 |
| Octal | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTsmart_ESP32-S3/iotextra-octal-v3-04-iotsmart-esp32s3-v2-01-gpio.yaml) | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTsmart_XIAO_XIAO-ESP32-S3/iotextra-octal-v3-04-iotsmart-xiao-v2-01-xiao-esp32s3-gpio.yaml) | 🔲 | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTbase_PICO_Raspberry-Pi-Pico-W/iotextra-octal-v3-04-iotbase-pico-v3-05-pico-w-gpio.yaml) | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTbase_PICO_Raspberry-Pi-Pico-2-W/iotextra-octal-v3-04-iotbase-pico-v3-06-pico2-w-gpio.yaml) | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTbase_NANO_Waveshare-ESP32-S3-NANO/iotextra-octal-v3-04-iotbase-nano-v3-06-ws-esp32s3-nano-gpio.yaml) | 🔲 |
| Octal2 | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTsmart_ESP32-S3/iotextra-octal2-v3-02-iotsmart-esp32s3-v2-01-gpio.yaml) | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTsmart_XIAO_XIAO-ESP32-S3/iotextra-octal2-v3-02-iotsmart-xiao-v2-01-xiao-esp32s3-gpio.yaml) | 🔲 | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTbase_PICO_Raspberry-Pi-Pico-W/iotextra-octal2-v3-02-iotbase-pico-v3-05-pico-w-gpio.yaml) | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTbase_PICO_Raspberry-Pi-Pico-2-W/iotextra-octal2-v3-02-iotbase-pico-v3-06-pico2-w-gpio.yaml) | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTbase_NANO_Waveshare-ESP32-S3-NANO/iotextra-octal2-v3-02-iotbase-nano-v3-06-ws-esp32s3-nano-gpio.yaml) | 🔲 |
| Octal3 | 🔲 | 🔲 | 🔲 | 🔲 | 🔲 | 🔲 | 🔲 |
| Octal4 | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTsmart_ESP32-S3/iotextra-octal4-v3-02-iotsmart-esp32s3-v2-01-gpio.yaml) | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTsmart_XIAO_XIAO-ESP32-S3/iotextra-octal4-v3-02-iotsmart-xiao-v2-01-xiao-esp32s3-gpio.yaml) | 🔲 | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTbase_PICO_Raspberry-Pi-Pico-W/iotextra-octal4-v3-02-iotbase-pico-v3-05-pico-w-gpio.yaml) | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTbase_PICO_Raspberry-Pi-Pico-2-W/iotextra-octal4-v3-02-iotbase-pico-v3-06-pico2-w-gpio.yaml) | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTbase_NANO_Waveshare-ESP32-S3-NANO/iotextra-octal4-v3-02-iotbase-nano-v3-06-ws-esp32s3-nano-gpio.yaml) | 🔲 |
| Analog | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTsmart_ESP32-S3/iotextra-analog-v3-12-iotsmart-esp32s3-v2-01-i2c.yaml) | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTsmart_XIAO_XIAO-ESP32-S3/iotextra-analog-v3-12-iotsmart-xiao-v2-01-xiao-esp32s3-i2c.yaml) | 🔲 | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTbase_PICO_Raspberry-Pi-Pico-W/iotextra-analog-v3-12-iotbase-pico-v3-05-pico-w-i2c.yaml) | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTbase_PICO_Raspberry-Pi-Pico-2-W/iotextra-analog-v3-12-iotbase-pico-v3-06-pico2-w-i2c.yaml) | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTbase_NANO_Waveshare-ESP32-S3-NANO/iotextra-analog-v3-12-iotbase-nano-v3-06-ws-esp32s3-nano-i2c.yaml) | 🔲 |
| Analog2 | 🔲 | 🔲 | 🔲 | 🔲 | 🔲 | 🔲 | 🔲 |
| Analog3 | 🔲 | 🔲 | 🔲 | 🔲 | 🔲 | 🔲 | 🔲 |
| Combo | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTsmart_ESP32-S3/iotextra-combo-v3-04-iotsmart-esp32s3-v2-01-gpio.yaml) | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTsmart_XIAO_XIAO-ESP32-S3/iotextra-combo-v3-04-iotsmart-xiao-v2-01-xiao-esp32s3-gpio.yaml) | 🔲 | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTbase_PICO_Raspberry-Pi-Pico-W/iotextra-combo-v3-04-iotbase-pico-v3-05-pico-w-gpio.yaml) | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTbase_PICO_Raspberry-Pi-Pico-2-W/iotextra-combo-v3-04-iotbase-pico-v3-06-pico2-w-gpio.yaml) | [![Config](https://img.shields.io/badge/Config-green)](https://github.com/makethingshappy/MTH-for-ESPHome/blob/main/Configs/IoTbase_NANO_Waveshare-ESP32-S3-NANO/iotextra-combo-v3-04-iotbase-nano-v3-06-ws-esp32s3-nano-gpio.yaml) | 🔲 |
| Combo2 | 🔲 | 🔲 | 🔲 | 🔲 | 🔲 | 🔲 | 🔲 |

**Legend:**
- [![Config](https://img.shields.io/badge/Config-green)]() — config available and verified on hardware, click to open
- 🔶 — config published, not yet verified on hardware
- 🔲 — Planned

<!-- IOTEXTRA_ESPHOME_COMPATIBILITY_END -->

## How the configurations are built

Every configuration is derived from two `host-map.yaml` files that live next to the hardware design files:
the carrier's (which GPIO drives each HOST line `AP0`–`AP7`, and the I2C bus) and the module's (which HOST line or
I2C expander channel drives each channel).
For IoTsmart ESP32-S3 2.01 the carrier file is
[ESP32-S3/v.2.01/host-map.yaml](https://github.com/makethingshappy/IoTsmart/blob/main/ESP32-S3/v.2.01/host-map.yaml);
module files are in the [IoTextra-Digital](https://github.com/makethingshappy/IoTextra-Digital),
[IoTextra-Analog](https://github.com/makethingshappy/IoTextra-Analog) and
[IoTextra-Combo](https://github.com/makethingshappy/IoTextra-Combo) repositories.

[`Tools/esphome_check.py`](Tools/esphome_check.py) checks a configuration against both files.

## File naming

`iotextra-<module>-v<module version>-<carrier>-v<carrier version>[-<SoM>]-<gpio|i2c>.yaml`

For example `iotextra-mosfet2-v3-02-iotsmart-esp32s3-v2-01-gpio.yaml` is IoTextra MOSFET2 3.02 on IoTsmart ESP32-S3 2.01,
controlled through the HOST GPIO lines. Module and carrier versions are part of the name, so configurations for
different hardware revisions can coexist.
Carriers that take several SoMs (IoTsmart XIAO, IoTbase NANO, IoTbase PICO) also have the SoM in the name, for example
`iotextra-octal-v3-04-iotbase-pico-v3-06-pico2-w-gpio.yaml` is IoTextra Octal 3.04 on IoTbase PICO 3.06 with a
Raspberry Pi Pico 2 W. SoM tags: `xiao-esp32s3`, `ws-esp32s3-nano`, `pico-w`, `pico2-w`.
Do not rename published files: the `dashboard_import` URL inside a firmware points to the file name.

## Notes

- Octal: the configuration assumes solder bridge SB2 closed (AP4 drives RL1).
- Octal3 and Relay: set `tca_address` in the `substitutions` block at the top of the configuration to the I2C address of
  the module's expander: any of `0x20`–`0x27` (TCA9534) or `0x38`–`0x3F` (TCA9534A). The I2C scan in the device log shows
  it. The latching relays keep their position without power.
- Analog and Combo: each analog channel has its range in the `substitutions` block at the top of the configuration
  (ADC gain, scale factor, unit and device class `voltage` or `current`); the comment above the block lists the values
  for every range. For current inputs, connect the CS terminal of the channel to IN+.
- Combo 3.04 does not plug directly into IoTsmart 2.xx (V-HOST) or IoTbase carriers: use a spacer (Height Extender) or
  a cable connection. See the [IoTextra Combo README](https://github.com/makethingshappy/IoTextra-Combo/tree/main/Combo).
- Setup instructions: [Documentation/Setup.md](Documentation/Setup.md).

## License

[MIT](LICENSE)
