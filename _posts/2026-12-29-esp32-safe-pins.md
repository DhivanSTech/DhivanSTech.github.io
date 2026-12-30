---
layout: post
title: "Which ESP32 Pins Are Safe to Use?"
description: "ESP32 pins you can use for anything, the ones to avoid, and which to pick for screens, sensors and LEDs. One picture, plus the C3 and S3."
date: 2026-12-29
permalink: /guides/esp32-safe-pins/
guide_topic: "ESP32 and LEDs"
categories: [guides]
tags: [esp32, pinout, gpio]
products:
  - B0HT72Q4WM
  - B0DJPZHZ1X
---

**Start with 4, 13, 14, 16 to 19, 21 to 23, 25 to 27, 32 or 33.** They're safe for almost anything on an ESP32-WROOM-32 board.

**Know what you're connecting?** Go to [pick a pin for the job](#pick-a-pin-for-the-job). **Got a C3 or S3?** Their numbers are [different](#esp32-c3-and-s3).

## All the pins

<img src="/assets/images/esp32-safe-pins.svg" alt="Use first: 4, 13, 14, 16, 17, 18, 19, 21, 22, 23, 25, 26, 27, 32, 33. Input only: 34, 35, 36, 39. Take care: 0, 2, 5, 12, 15. Used by USB: 1, 3. Never use: 6 to 11" width="520" height="650" style="width:100%;max-width:460px;height:auto">

**The number is the GPIO number,** not its place on the board. Look for `D4`, `IO4`, `G4` or just `4` printed next to the pin. They all mean GPIO 4.

**VP** is GPIO 36 and **VN** is GPIO 39.

Our 38-pin board has every pin above ([see its pinout](/setup/esp32-38pin/#pinout)). Our 30-pin board leaves out GPIO 0 and 6 to 11, so there's less to avoid.

## Pick a pin for the job

| Job | Use |
|---|---|
| LED or relay module | 4, 13, 16 to 19, 21 to 23, 25 to 27, 32, 33 |
| Button | The same pins, with `INPUT_PULLUP` |
| Screen or sensor (I2C) | SDA 21, SCL 22 |
| SD card or fast screen (SPI) | MOSI 23, MISO 19, SCK 18, CS 5 |
| WS2812B LEDs | 13 |
| Knob or analogue sensor | 32 to 36, 39 |
| Second serial device | RX 16, TX 17 |
| Real analogue output | 25, 26 |

**Out of pins?** Several I2C parts can share GPIO 21 and 22, as long as each has a different address.

## The pins to watch

**6 to 11: never.** They run the board's own memory. Using one can crash the board.

**1 and 3: leave free.** USB uses them for uploads and messages.

**34, 35, 36 and 39: input only.** They can read a sensor, but can't light an LED. They don't have a built-in pull-up, so a button here needs its own 10k resistor.

**0, 2, 5, 12 and 15: take care.** The board reads them as it starts. The wrong signal at that moment can stop it starting:

| Pin | The problem |
|---|---|
| 0 | Held low, the board waits for an upload |
| 2 | Held high, uploads can fail |
| 12 | Held high, the board may not start |
| 5, 15 | Usually fine, may change state at start |

**4, 13, 14, 25, 26 and 27 with Wi-Fi on:** fine for LEDs and buttons, but they **can't read a knob or analogue sensor**. Use 32 to 39 for that.

## Don't break a pin

- **3.3 V only.** Never put 5 V on a GPIO pin.
- **Small loads only.** An LED with a 330 ohm resistor is fine. A motor, a bare relay or an LED strip needs its own power.
- **Always join the grounds.** If a part has its own supply, connect its GND to the ESP32's GND.

## Test a pin

Not sure a pin works? Wire an LED and a **330 ohm** resistor from the pin to GND. The LED's long leg goes towards the pin.

```cpp
#include <Arduino.h>

const int TEST_PIN = 4;   // the pin you want to test

void setup() {
  pinMode(TEST_PIN, OUTPUT);
}

void loop() {
  digitalWrite(TEST_PIN, HIGH);   // on
  delay(500);
  digitalWrite(TEST_PIN, LOW);    // off
  delay(500);
}
```

The LED should blink. New to breadboards? See [how one works](/guides/how-a-breadboard-works/).

## ESP32-C3 and S3

The numbers above are **only for the original ESP32**.

| | C3 | S3 |
|---|---|---|
| Take care at start | 2, 8, 9 | 0, 3, 45, 46 |
| Used by USB | 18, 19 | 19, 20 |
| Board's own memory | 12 to 17 | 26 to 32 (some boards to 37) |
| Analogue with Wi-Fi on | 0 to 4 | 1 to 10 |

**C3 Super Mini:** start with **0, 1, 3, 4, 5, 6, 7 and 10**.

**Our round S3 display:** its screen already uses many of the pins. Its [setup guide](/setup/round-display/) shows which ones.

## If something isn't working

**The board won't start with a part connected.** Take the wires off 0, 2, 5, 12 and 15. If it starts, move that wire to another pin.

**The LED on 34 or 35 never lights.** Those pins are input only. Move it to GPIO 4.

**A knob reads nonsense once Wi-Fi connects.** Move it to GPIO 32, 33, 34 or 35.

**Computer can't see the board?** See [ESP32 not showing up](/guides/esp32-not-showing-up/).

## Where these facts come from

- Pins, memory, input only and Wi-Fi: Espressif's pin guides for the [ESP32](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/gpio.html), [C3](https://docs.espressif.com/projects/esp-idf/en/stable/esp32c3/api-reference/peripherals/gpio.html) and [S3](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/peripherals/gpio.html).
- Pins read at start, and voltage: [Espressif's ESP32 datasheet](https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf).
- What's on each board: our own boards.
