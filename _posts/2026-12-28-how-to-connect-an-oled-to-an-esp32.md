---
layout: post
title: "How to Connect an OLED Screen to an ESP32"
description: "Connect a 0.96 inch SSD1306 OLED to an ESP32 with four wires: 3V3, GND, GPIO 22 and GPIO 21. Wiring picture, Arduino code and fixes for a blank screen."
date: 2026-12-28
permalink: /guides/oled-esp32/
guide_topic: "ESP32 and LEDs"
categories: [guides]
tags: [esp32, oled, ssd1306]
products:
  - B0HT72Q4WM
  - B0F2ZGGHVG
  - B0F2ZD243Y
---

A 0.96 inch OLED needs just four wires. This guide shows text and a moving bar on it.

**Already wired?** Go to [the code](#the-code). **Screen blank?** See [the fixes](#if-something-isnt-working).

It uses our [0.96 inch OLED](/shop/oled-display-module-096-inch-128x64-lcd-ssd1306-i2c-iic-spi-serial-interface-yel/) and our [DST 38-pin ESP32 board](/shop/dst-esp32-wroom-32e-development-board-38-pin-usb-c-cp2102/). The screen's pins are already soldered on.

## Wire it

<img src="/assets/images/oled-esp32-wiring.svg" alt="OLED to ESP32: GND to GND, VCC to 3V3, SCL to GPIO 22, SDA to GPIO 21" width="520" height="500" style="width:100%;max-width:440px;height:auto">

| OLED | ESP32 |
|---|---|
| GND | GND |
| VCC | 3V3 |
| SCL | GPIO 22 |
| SDA | GPIO 21 |

1. Unplug the USB cable first.
2. **Read the labels on your screen.** Some have GND and VCC the other way round, and swapping them can kill the screen.
3. Connect the four wires.
4. Plug the USB cable back in.

See the [full pinout](/setup/esp32-38pin/#pinout) to find the pins.

## The code

1. In Arduino IDE, open **Tools > Manage Libraries**.
2. Install **Adafruit SSD1306**. If it asks about other libraries, pick **Install all**.
3. Under **Tools > Board**, pick **ESP32 Dev Module**.
4. Paste this in and click **Upload**.

```cpp
#include <Arduino.h>
#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

const int SDA_PIN = 21;
const int SCL_PIN = 22;
const int ADDRESS = 0x3C;   // try 0x3D if the screen isn't found

Adafruit_SSD1306 screen(128, 64, &Wire, -1);

void setup() {
  Serial.begin(115200);
  Wire.begin(SDA_PIN, SCL_PIN);

  if (!screen.begin(SSD1306_SWITCHCAPVCC, ADDRESS)) {
    Serial.println("Screen not found. Check the wiring.");
    while (true) delay(1000);
  }
  screen.setTextColor(SSD1306_WHITE);
}

void loop() {
  screen.clearDisplay();

  screen.setTextSize(2);      // big text
  screen.setCursor(0, 0);
  screen.println("Hello!");

  screen.setTextSize(1);      // small text
  screen.setCursor(0, 28);
  screen.print("Running for ");
  screen.print(millis() / 1000);
  screen.println(" s");

  screen.drawRect(0, 48, 128, 12, SSD1306_WHITE);                       // a box
  screen.fillRect(0, 48, (millis() / 100) % 128, 12, SSD1306_WHITE);    // fills up

  screen.display();           // nothing shows until you call this
  delay(100);
}
```

You should see "Hello!", a counter and a bar that fills up.

## Change what it shows

| To | Use |
|---|---|
| Move | `screen.setCursor(x, y);` |
| Resize | `screen.setTextSize(2);` |
| Write | `screen.print("Hi");` |
| Wipe | `screen.clearDisplay();` |
| Show | `screen.display();` |

- The screen is **128 dots wide and 64 high**. The top left is 0, 0.
- Size 1 fits 21 letters across. Size 2 fits 10.
- **Always finish with `screen.display();`**. Nothing changes until you do.

**It's one colour.** A blue screen is always blue. On a yellow-blue one, the top strip is always yellow.

**Leave it off when you don't need it.** OLEDs can fade where the same picture stays on for a long time.

## If something isn't working

**The screen is blank.** Open **Tools > Serial Monitor** and set it to 115200.

- **It says "Screen not found":** check SCL and SDA aren't swapped, then check VCC and GND. If it's still not found, change `0x3C` to `0x3D`.
- **It doesn't say that:** check that your code calls `screen.display();`.

**The back of my screen says 0x78.** That's the same address as `0x3C`, just written another way. Use `0x3C`.

**The picture is snowy or shifted sideways.** Your screen may use a different chip, the SH1106. Ours are SSD1306. For an SH1106, use the **Adafruit SH110X** library.

**It flickers or stops at random.** Use shorter wires and check they're pushed in.

**Want a sensor on the same pins?** That's fine. A [BMP280](/guides/bmp280-esp32/) can share GPIO 21 and 22 with the screen.

## Where these facts come from

- Address, voltage and pins: our own OLED board and its maker's drawing.
- The library: [Adafruit's OLED guide](https://learn.adafruit.com/monochrome-oled-breakouts/arduino-library-and-examples).
