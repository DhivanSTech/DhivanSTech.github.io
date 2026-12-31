---
layout: post
title: "How to Make an ESP32 Mood Light with a Rotary Encoder"
description: "Make a mood light with an ESP32, an LED ring and a knob. Turn it for colour or brightness, click to change mode. Wiring picture and Arduino code."
date: 2026-12-28
permalink: /guides/esp32-mood-light/
redirect_from: /projects/2026-06-20-esp32-rotary-rgb-mood-ring/
project:          # its card on /go/youtube/; words are what people might search for
  name: "Mood light"
  line: "A ring of light. Turn the knob to change colour."
  picture: /assets/images/esp32-mood-light.svg
  words: "lamp, night light, rgb, rainbow, colours, glow, strip, neopixel"
guide_topic: "ESP32 and LEDs"
categories: [guides]
tags: [esp32, ws2812b, led, rotary-encoder]
products:
  - B0HT72Q4WM
  - B0DNNQQGND
  - B0DJPYB5N8
  - B0DLYTCS3J
---

A ring of 16 LEDs and one knob. **Turn** the knob to change the colour. **Click** it to switch between colour, brightness and a moving rainbow.

**Only want the knob?** The [encoder wiring](#wire-the-knob) works for any project. **Not working?** See [the fixes](#if-something-isnt-working).

This guide uses our [DST 38-pin ESP32 board](/shop/dst-esp32-wroom-32e-development-board-38-pin-usb-c-cp2102/).

## What you need

- An ESP32 board and its USB cable
- A [WS2812B LED ring](/shop/ws2812b-rgb-full-colour-led-ring-modules-dc-5v-blackwhite-pcb/) with 16 LEDs
- A [KY-040 rotary encoder](/shop/ky-040-360-degree-rotary-encoder-module-with-knob-cap-5v/), which is the knob
- Jumper wires
- A 330 Ω resistor
- A breadboard, to join the resistor and the ring's wires

<img src="/assets/images/esp32-mood-light-wiring.svg" alt="ESP32 to LED ring: 5V to 5V, GND to GND, GPIO 13 through a 330 ohm resistor to DIN. ESP32 to KY-040: 3V3 to plus, GND to GND, GPIO 18 to CLK, GPIO 19 to DT, GPIO 21 to SW" width="520" height="800" style="width:100%;max-width:440px;height:auto">

Unplug the USB cable while you change wires.

## Wire the ring

| ESP32 | LED ring |
|---|---|
| 5V | 5V |
| GND | GND |
| GPIO 13 | 330 Ω resistor, then DIN |

- Our ring has three wires that end in a small plug (JST SM, 3-pin). Use a matching plug, or cut it off and strip the wires.
- Check the labels on the ring to see which wire is which.

New to these LEDs? See [how to wire WS2812B LEDs](/guides/ws2812b-esp32/).

## Wire the knob

| ESP32 | KY-040 |
|---|---|
| 3V3 | + |
| GND | GND |
| GPIO 18 | CLK |
| GPIO 19 | DT |
| GPIO 21 | SW |

**Use 3V3, not 5V.** The knob is sold as a 5V part, but on 5V it sends 5V back to the ESP32's pins, which can damage them. It's only switches inside, so 3.3V works.

See the [full pinout](/setup/esp32-38pin/#pinout) to find the pins.

## The code

1. In Arduino IDE, open **Tools > Manage Libraries**.
2. Install **Adafruit NeoPixel**.
3. Under **Tools > Board**, pick **ESP32 Dev Module**.
4. Paste this in. If your ring isn't 16 LEDs, change `LED_COUNT`.
5. Click **Upload**.

```cpp
#include <Arduino.h>
#include <Adafruit_NeoPixel.h>

const int LED_PIN = 13;
const int LED_COUNT = 16;        // how many LEDs you have
const int CLK_PIN = 18;
const int DT_PIN = 19;
const int SW_PIN = 21;
const int STEPS_PER_CLICK = 4;   // try 2 if the knob feels slow
const int MAX_BRIGHTNESS = 150;  // keeps the power low enough for USB

Adafruit_NeoPixel ring(LED_COUNT, LED_PIN, NEO_GRB + NEO_KHZ800);

// Reads the knob. Runs by itself each time the knob moves
const int8_t MOVES[16] = {0, -1, 1, 0, 1, 0, 0, -1, -1, 0, 0, 1, 0, 1, -1, 0};
volatile int steps = 0;
volatile uint8_t last = 3;

void IRAM_ATTR knobMoved() {
  uint8_t now = (digitalRead(CLK_PIN) << 1) | digitalRead(DT_PIN);
  steps = steps + MOVES[(last << 2) | now];
  last = now;
}

// How many clicks the knob has turned since we last asked
int readKnob() {
  noInterrupts();
  int clicks = steps / STEPS_PER_CLICK;
  steps = steps - clicks * STEPS_PER_CLICK;
  interrupts();
  return clicks;
}

// True once each time the knob is pressed
bool knobPressed() {
  static bool wasDown = false;
  static unsigned long lastChange = 0;
  bool down = digitalRead(SW_PIN) == LOW;
  if (down == wasDown || millis() - lastChange < 50) return false;
  wasDown = down;
  lastChange = millis();
  return down;
}

enum Mode { COLOUR, BRIGHTNESS, RAINBOW };
int mode = COLOUR;
uint16_t hue = 0;        // the colour, 0 to 65535
int brightness = 60;
int speed = 4;           // rainbow speed
uint16_t rainbowStart = 0;

void setup() {
  pinMode(CLK_PIN, INPUT_PULLUP);
  pinMode(DT_PIN, INPUT_PULLUP);
  pinMode(SW_PIN, INPUT_PULLUP);
  last = (digitalRead(CLK_PIN) << 1) | digitalRead(DT_PIN);
  attachInterrupt(digitalPinToInterrupt(CLK_PIN), knobMoved, CHANGE);
  attachInterrupt(digitalPinToInterrupt(DT_PIN), knobMoved, CHANGE);
  ring.begin();
}

void loop() {
  if (knobPressed()) mode = (mode + 1) % 3;

  int turn = readKnob();
  if (mode == COLOUR) hue += turn * 2048;   // 32 clicks for every colour
  if (mode == BRIGHTNESS) brightness = constrain(brightness + turn * 10, 10, MAX_BRIGHTNESS);
  if (mode == RAINBOW) speed = constrain(speed + turn, 1, 12);

  ring.setBrightness(brightness);
  if (mode == RAINBOW) {
    rainbowStart += speed * 64;
    ring.rainbow(rainbowStart);
  } else {
    ring.fill(ring.ColorHSV(hue));
  }
  ring.show();
  delay(15);
}
```

The ring should light up red.

| Click | Turning the knob changes |
|---|---|
| Start | The colour |
| 1st | The brightness |
| 2nd | The rainbow's speed |
| 3rd | Back to colour |

**Is USB power enough?** Yes, with this code. It never shows full white, and it limits the brightness. 16 LEDs at full white could take about 1 A, which needs [a separate 5V supply](/guides/ws2812b-esp32/#a-strip).

## If something isn't working

**The ring stays dark.** Check you're connected to **DIN**, and that 5V and GND are the right way round.

**The knob does nothing.** Check CLK and DT, and that the knob's **+** goes to **3V3**.

**The knob works backwards.** Swap CLK and DT.

**You need two clicks for each change.** Set `STEPS_PER_CLICK` to 2.

**The knob jumps about.** Use shorter wires and check GND. Cheap knobs can be a bit noisy.

**Clicking does nothing.** Check SW goes to GPIO 21.

**Red shows as green.** Change `NEO_GRB` to `NEO_RGB`.

**The ESP32 keeps restarting.** Lower `MAX_BRIGHTNESS`, or try another USB port or cable.

## Where these facts come from

- LED voltage and data: the [WS2812B datasheet](https://cdn-shop.adafruit.com/datasheets/WS2812B.pdf).
- Resistor and power: Adafruit's [NeoPixel guide](https://learn.adafruit.com/adafruit-neopixel-uberguide/best-practices).
- Highest safe pin voltage: Espressif's [ESP32 datasheet](https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf).
