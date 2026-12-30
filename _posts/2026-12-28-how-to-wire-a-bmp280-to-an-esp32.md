---
layout: post
title: "How to Wire a BMP280 to an ESP32"
description: "Wire a BMP280 to an ESP32 with four wires: 3V3, GND, SCL to GPIO 22 and SDA to GPIO 21. Wiring picture, Arduino code and fixes if it isn't found."
date: 2026-12-28
permalink: /guides/bmp280-esp32/
guide_topic: "Sensors"
categories: [guides]
tags: [esp32, bmp280, sensor]
products:
  - B0DJYT1J4H
  - B0HT72Q4WM
  - B0DJPZHZ1X
---

The BMP280 measures air pressure and temperature. It needs four wires and a short program.

This guide uses our [DST 38-pin ESP32 board](/shop/dst-esp32-wroom-32e-development-board-38-pin-usb-c-cp2102/). The 30-pin one uses the same four pins, so either works.

**Already wired it up?** Jump to [the code](#the-code). **Not working?** See [if the sensor isn't found](#if-the-sensor-isnt-found).

## Wiring

<img src="/assets/images/bmp280-esp32-wiring.svg" alt="ESP32 to BMP280 wiring: 3V3 to VCC, GND to GND, GPIO 22 to SCL, GPIO 21 to SDA" width="800" height="470" style="width:100%;max-width:640px;height:auto">

| BMP280 | ESP32 |
|---|---|
| VCC (or VIN) | 3V3 |
| GND | GND |
| SCL | GPIO 22 |
| SDA | GPIO 21 |

**Finding the pins on the 38-pin board:** hold it with the USB-C port at the bottom.

- **3V3** is the top pin on the left.
- **GND** is the top pin on the right.
- **GPIO 22** is third from the top on the right.
- **GPIO 21** is sixth from the top on the right.

See the [full pinout](/setup/esp32-38pin/#pinout) for a picture.

**Before you start:**

- Follow the names printed on your sensor, not the order of the pins. Boards differ.
- Use **3V3**, not 5V, even if your sensor is sold as a 5 V one. The ESP32's pins are 3.3 V.
- Most sensors come with the pins loose. Solder them on first: pushing them through the holes gives a bad connection.
- Unplug the USB cable while you change wires.

**Two extra pins, CSB and SDO?** Most 6-pin boards set these for you, so leave them empty. If yours isn't found, connect CSB to 3V3 and SDO to GND.

## The code

1. In Arduino IDE, open **Tools > Manage Libraries**.
2. Install **Adafruit BMP280 Library**. Say yes to the extra libraries it asks for.
3. Under **Tools > Board**, pick **ESP32 Dev Module**.
4. Paste this in and click **Upload**.
5. Open the Serial Monitor and set it to **115200**.

```cpp
#include <Arduino.h>
#include <Wire.h>
#include <Adafruit_BMP280.h>

Adafruit_BMP280 sensor;

void setup() {
  Serial.begin(115200);
  delay(1000);
  Wire.begin(21, 22);  // SDA, SCL

  if (!sensor.begin(0x76) && !sensor.begin(0x77)) {
    Serial.println("No BMP280 found. Check the wiring.");
    while (true) delay(1000);
  }
}

void loop() {
  Serial.printf("%.1f C   %.1f hPa\n",
                sensor.readTemperature(),
                sensor.readPressure() / 100.0);
  delay(2000);
}
```

You should see a new line every two seconds. Pressure near sea level is usually between 980 and 1040 hPa, and drops by about 12 hPa for every 100 m you go up.

## 0x76 or 0x77?

That's the sensor's address, which the ESP32 uses to find it. The SDO pin sets it:

| SDO connected to | Address |
|---|---|
| GND | 0x76 |
| 3V3 | 0x77 |

The code above tries both. This also means you can use two BMP280s on the same wires, one at each address.

## If the sensor isn't found

1. **Swap SDA and SCL.** This is the easiest mistake to make.
2. **Check the pins are soldered.**
3. **Check for 3.3 V** between VCC and GND with a multimeter.
4. **On a 6-pin board,** connect CSB to 3V3 and SDO to GND. CSB has to be high for this kind of wiring (I2C), and SDO must not be left floating.
5. **Check it's really a BMP280.** The BME280 looks almost the same but needs the **Adafruit BME280 Library**.

## If the readings look wrong

**Temperature a bit high.** The chip warms itself slightly, so it usually reads above the room temperature. Keep it away from the ESP32, which gets warm too.

**No humidity.** The BMP280 can't measure it. You need a BME280: [here's the difference](/guides/2026/09/03/what-the-bmp280-actually-measures.html).

**Height is off.** `sensor.readAltitude(1013.25)` gives a height in metres, but 1013.25 is only an average. Use today's sea-level pressure from a local weather report instead. The sensor is much better at height changes, down to about 1 m, than at exact height.

## Where these facts come from

Addresses, pin rules and accuracy are from [Bosch's BMP280 datasheet](https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bmp280-ds001.pdf).
