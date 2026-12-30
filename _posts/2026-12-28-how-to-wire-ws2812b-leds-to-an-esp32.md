---
layout: post
title: "How to Wire WS2812B LEDs to an ESP32"
description: "Wire WS2812B LEDs to an ESP32 with three wires: 5V, GND and GPIO 13. Wiring pictures, Arduino code, what power supply you need, and common fixes."
date: 2026-12-28
permalink: /guides/ws2812b-esp32/
guide_topic: "ESP32 and LEDs"
categories: [guides]
tags: [esp32, ws2812b, led]
products:
  - B0HT72Q4WM
  - B0DKLWDS16
  - B0HTSH59ZR
---

WS2812B LEDs need three wires: power, ground and one data wire. That one wire sets the colour of every LED separately.

**Up to 8 LEDs?** Use [the simple wiring](#up-to-8-leds). **A strip?** It needs [its own power supply](#a-strip). **Not working?** See [the fixes](#if-something-isnt-working).

This guide uses our [DST 38-pin ESP32 board](/shop/dst-esp32-wroom-32e-development-board-38-pin-usb-c-cp2102/). WS2812B LEDs are also sold as **NeoPixels**.

## Up to 8 LEDs

A few LEDs can run from the ESP32's own 5V pin. Our [1x8 LED board](/shop/ws2812b-rgb-full-colour-led-ringarray-modules-dc-5v-blackwhite-pcb/) is an easy one to start with.

<img src="/assets/images/ws2812b-esp32-small.svg" alt="ESP32 to a board of 8 WS2812B LEDs: 5V to 5V, GND to GND, GPIO 13 to DIN" width="520" height="440" style="width:100%;max-width:440px;height:auto">

| ESP32 | LEDs |
|---|---|
| 5V | 5V (or VCC) |
| GND | GND |
| GPIO 13 | DIN (or DI) |

**Finding the pins on the 38-pin board:** hold it with the USB-C port at the bottom. All three are on the left. Counting up from the bottom:

- **5V** is the 1st pin.
- **GPIO 13** is the 5th.
- **GND** is the 6th.

See the [full pinout](/setup/esp32-38pin/#pinout) for a picture. On 30-pin boards, 5V is marked **VIN**.

**Use the DIN end.** The data only goes one way, in at **DIN** and out at **DOUT**. On a strip, the arrows point away from the end you connect to.

Unplug the USB cable while you change wires.

## The code

1. In Arduino IDE, open **Tools > Manage Libraries**.
2. Install **Adafruit NeoPixel**.
3. Under **Tools > Board**, pick **ESP32 Dev Module**.
4. Paste this in and set `LED_COUNT` to how many LEDs you have.
5. Click **Upload**.

```cpp
#include <Arduino.h>
#include <Adafruit_NeoPixel.h>

const int DATA_PIN = 13;
const int LED_COUNT = 8;     // how many LEDs you have
const int BRIGHTNESS = 40;   // 0 to 255. Start low

Adafruit_NeoPixel leds(LED_COUNT, DATA_PIN, NEO_GRB + NEO_KHZ800);

void setup() {
  leds.begin();
  leds.setBrightness(BRIGHTNESS);

  // Test: red, green, then blue, one second each
  uint32_t colours[] = {leds.Color(255, 0, 0), leds.Color(0, 255, 0), leds.Color(0, 0, 255)};
  for (uint32_t colour : colours) {
    leds.fill(colour);
    leds.show();
    delay(1000);
  }
}

void loop() {
  // A rainbow that moves along the LEDs
  static uint16_t start = 0;
  leds.rainbow(start);
  leds.show();
  start += 256;
  delay(20);
}
```

The LEDs should go red, green, then blue, and then show a moving rainbow.

**To set just one LED,** use `leds.setPixelColor(0, leds.Color(255, 0, 0));` and then `leds.show();`. The first LED is number 0.

## A strip

A strip needs more power than the ESP32's 5V pin can give. Use a separate 5 V supply.

<img src="/assets/images/ws2812b-esp32-strip.svg" alt="5 V supply to 5V and GND on the strip with a 1000 microfarad capacitor across them, ESP32 GND to strip GND, GPIO 13 through a 330 ohm resistor to DIN" width="520" height="860" style="width:100%;max-width:440px;height:auto">

| From | To |
|---|---|
| Supply + | Strip 5V |
| Supply − | Strip GND |
| ESP32 GND | Strip GND |
| ESP32 GPIO 13 | 330 Ω resistor, then strip DIN |

1. **Join the grounds.** The ESP32 and the strip must share GND, or the data won't work.
2. **Put the resistor close to the strip.** Anything from 300 to 500 Ω is fine. It protects the first LED.
3. **Put the capacitor across 5V and GND,** where the power joins the strip. Use 1000 µF, 6.3 V or higher. The side with the stripe goes to GND.
4. **Turn the LED supply on first,** then plug in the ESP32.

**Don't join the supply's + to the ESP32's 5V pin** while the USB cable is plugged in. That would connect two supplies together.

## What power supply do I need?

It must be **5 V**. More than that kills the LEDs. For the amps, allow 60 mA for each LED at full white:

| LEDs | Everyday use | Full white |
|---|---|---|
| 8 | 0.2 A | 0.5 A |
| 60 | 1.2 A | 3.6 A |
| 120 | 2.4 A | 7.2 A |
| 144 | 2.9 A | 8.6 A |
| 300 | 6 A | 18 A |

- "Everyday use" is a rule of thumb of 20 mA for each LED, for mixed colours.
- A supply with more amps than you need is fine. The LEDs only take what they use.
- Keep `BRIGHTNESS` low and they use much less. The code above uses 40 out of 255.
- **Long strip?** Connect 5V and GND at both ends, or the far end looks dim and orange.
- Use thick wire for the power, and a proper enclosed supply.

## If something isn't working

**Nothing lights up**

1. Check you're connected to **DIN**, not DOUT.
2. Check the ESP32 and the LEDs share **GND**.
3. Check for about 5 V between 5V and GND on the LEDs with a multimeter.

**The LEDs flicker or show random colours.** The ESP32 sends 3.3 V data, but WS2812B LEDs running on 5 V are meant to get at least 3.5 V. It often works anyway, more so with a short data wire. If yours flickers, shorten the wire first. The proper fix is a **74AHCT125** level shifter chip on the data wire.

**Red and green are swapped.** Change `NEO_GRB` to `NEO_RGB` in the code.

**The colours are jumbled along the strip.** You may have RGBW LEDs (SK6812), which have a white LED too. Change `NEO_GRB` to `NEO_GRBW`.

**The far end is dim or orange.** The strip is losing voltage. Connect 5V and GND at the far end too.

**The ESP32 keeps restarting.** The LEDs are taking too much power. Lower `BRIGHTNESS`, or give them their own supply.

**One LED is dead and so is everything after it.** The data passes from LED to LED. Cut the bad one out and join the strip back up.

## Where these facts come from

- Voltage and data levels: the [WS2812B datasheet](https://cdn-shop.adafruit.com/datasheets/WS2812B.pdf).
- Resistor, capacitor and power figures: Adafruit's [NeoPixel guide](https://learn.adafruit.com/adafruit-neopixel-uberguide/best-practices).
