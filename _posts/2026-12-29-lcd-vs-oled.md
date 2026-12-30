---
layout: post
title: "LCD vs OLED: Which Screen for Your Project?"
description: "OLED or LCD for an Arduino or ESP32 project? The real differences, how each one wires up and which pins to use."
date: 2026-12-29
permalink: /guides/lcd-vs-oled/
guide_topic: "ESP32 and LEDs"
categories: [guides]
tags: [oled, lcd, esp32, arduino, displays]
products:
  - B0F2ZGGHVG
  - B0HTZKPYMM
---

- **Small, sharp and easy to wire? OLED.** Four wires, and it's easy to read indoors.
- **Big, simple text that stays on all day? Character LCD.** The classic two-line screen.
- **Colour, pictures or touch? Colour LCD.** More wires, or buy one built onto a board.

## How they make light

<img src="/assets/images/lcd-vs-oled-light.svg" alt="An LCD has a backlight that is always on, with liquid crystal shutters in front. In an OLED each dot makes its own light, and black dots are off." width="720" height="420" style="width:100%;max-width:600px;height:auto">

**An LCD is a set of tiny shutters.** A light behind them stays on, and the shutters let it through or block it.

**An OLED has no backlight.** Each dot makes its own light, so a black dot is simply off.

Most of the differences come from that.

## The differences

These are the three screens you'll meet most in hobby projects.

| | Small OLED | Character LCD | Colour LCD |
|---|---|---|---|
| Typical one | 0.96 inch, 128x64 | 16x2 letters | 1.3 inch, 240x240 |
| Shows | Text, graphs, icons | Text only | Photos, dials, menus |
| Colours | One | One | Thousands |
| Black looks | Properly black | Like the background | Dark grey |
| Wires | 4 | 4 with an adapter, 12 or more without | 7 or 8 |
| Usual power | 3.3 V | 5 V | 3.3 V |
| Left on for months | Fades | Fine | Fine |

## Wire an OLED

<img src="/assets/images/oled-esp32-wiring.svg" alt="OLED to ESP32: GND to GND, VCC to 3V3, SCL to GPIO 22, SDA to GPIO 21" width="520" height="500" style="width:100%;max-width:400px;height:auto">

Four wires: two for power, two for data. The data type is called **I2C**, and other I2C parts can share the same two pins.

The code and fixes are in [how to connect an OLED to an ESP32](/guides/oled-esp32/).

## Wire a 16x2 character LCD

On its own it has up to 16 pins. **Buy one with an "I2C backpack"**, a small board on the back that cuts it to four wires.

**On a 5 V Arduino Uno**, connect it straight up:

| LCD | Arduino Uno |
|---|---|
| GND | GND |
| VCC | 5V |
| SDA | A4 |
| SCL | A5 |

**On an ESP32, add a level shifter.** The screen runs on 5 V, but ESP32 pins are only made for 3.3 V. A level shifter is a cheap little board that sits between them.

<img src="/assets/images/lcd-esp32-level-shifter.svg" alt="ESP32 to level shifter to LCD. ESP32 3V3 to LV, GPIO 21 to LV1, GPIO 22 to LV2, GND to GND. On the other side, HV1 to SDA, HV2 to SCL, and 5V to both HV and VCC." width="720" height="520" style="width:100%;max-width:600px;height:auto">

| ESP32 | Level shifter | LCD |
|---|---|---|
| 3V3 | LV | |
| GPIO 21 | LV1, out of HV1 | SDA |
| GPIO 22 | LV2, out of HV2 | SCL |
| 5V | HV | VCC |
| GND | GND, both sides | GND |

**Blank, or just a row of blocks?** Turn the small blue screw on the backpack. It sets the contrast, and it's the most common fix.

**Still nothing?** Try address `0x27`, then `0x3F`. Those are the two usual ones.

## Wire a colour LCD

These use **SPI**, which needs more wires but is much faster. That matters when there's a whole picture to send.

<img src="/assets/images/lcd-spi-esp32-wiring.svg" alt="Colour LCD to ESP32: GND to GND, VCC to 3V3, SCL to GPIO 18, SDA to GPIO 23, RES to GPIO 26, DC to GPIO 27, CS to GPIO 25, BLK to 3V3" width="720" height="440" style="width:100%;max-width:600px;height:auto">

| Pin on the LCD | What it does | ESP32 |
|---|---|---|
| GND | Ground | GND |
| VCC | Power | 3V3 |
| SCL or SCK | Clock | GPIO 18 |
| SDA or MOSI | Picture data | GPIO 23 |
| RES or RST | Restarts the screen | GPIO 26 |
| DC | Says if it's a command or picture | GPIO 27 |
| CS | Picks this screen | GPIO 25 |
| BLK or BL | Backlight | 3V3 |

- **Check your screen's voltage first.** Most run on 3.3 V, but not all.
- **SCL and SDA don't always mean I2C.** If there's also a **DC** pin, it's an SPI screen.
- **No CS pin?** Some leave it out. Skip that wire.

**Don't fancy the wiring?** Our [round touch display](/shop/dst-esp32-s3-round-touch-display-board-1-28-inch-240x240-ips-lcd-gc9a01-n16r8/) is a colour LCD with an ESP32-S3 already on the back.

## Pick by project

| Project | Get |
|---|---|
| Temperature or sensor readout | OLED |
| Something small or worn | OLED |
| Bedside clock | OLED, no glowing background |
| Sign or counter that's always on | Character LCD |
| First Arduino kit project | Character LCD |
| Weather display, dial or menu | Colour LCD |
| Tiny game | OLED or colour LCD |

## Common questions

**Which is easier for a beginner?** An OLED. It has four wires, runs on 3.3 V and needs no contrast screw.

**Which is better in sunlight?** Neither small OLEDs nor colour LCDs are great. A character LCD with dark letters on a light background copes best.

**Can I use two screens at once?** Yes. Two I2C screens need different addresses. Two SPI screens can share most wires, but each needs its own CS pin.

## Where these facts come from

- How long an OLED lasts: [a 0.96 inch OLED datasheet](https://cdn-shop.adafruit.com/datasheets/UG-2864HSWEG01.pdf).
- Our own screens: the makers' drawings.
