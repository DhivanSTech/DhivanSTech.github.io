---
layout: post
title: "What the BMP280 Actually Measures (and What It Doesn't)"
description: "Does the BMP280 measure humidity? No, only pressure and temperature. What the sensor really does, and which one to buy if you need humidity."
date: 2026-09-03
guide_topic: "Sensors"
categories: [guides]
tags: [bmp280, sensor]
products:
  - B0DJYT1J4H
  - B0DJYTSDW5
---

The BMP280 measures **air pressure and temperature**. It does **not** measure humidity, even though many shops say it does.

**Need humidity?** Get a **BME280**, with an E.

## BMP280 or BME280?

| | BMP280 | BME280 |
|---|---|---|
| Pressure | Yes | Yes |
| Temperature | Yes | Yes |
| Humidity | **No** | Yes |

The names are one letter apart and the boards look almost the same, so they often get mixed up. We don't sell a BME280 at the moment.

## What the BMP280 can do

| | |
|---|---|
| Pressure | 300 to 1100 hPa |
| Usual accuracy | Within 1 hPa |
| Temperature | −40 to 85 °C |
| Connects by | I²C or SPI |

It's good for:

- **Weather:** falling pressure often means rain is on the way.
- **Height:** pressure drops as you go up, by about 1 hPa for every 8 metres near sea level.
- **Room temperature:** it can read a little high, because the board and anything near it get warm.

## Questions

**Which one do I have?** Read the chip ID. A BMP280 answers `0x58` and a BME280 answers `0x60`. If the code in our [wiring guide](/guides/bmp280-esp32/) finds your sensor, it's a BMP280.

**My code asks for humidity. What now?** Use a BMP280 library, not a BME280 one, and take the humidity lines out.

**Can I work out humidity from the other two?** No. You need a humidity sensor.

**How do I connect it?** See [how to wire a BMP280 to an ESP32](/guides/bmp280-esp32/).

## Where these facts come from

Bosch's datasheets for the [BMP280](https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bmp280-ds001.pdf) and the [BME280](https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bme280-ds002.pdf).
