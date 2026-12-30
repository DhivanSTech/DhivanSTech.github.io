---
layout: post
title: "How to Run an ESP32 from a Battery"
description: "Run an ESP32 from one lithium battery with a TP4056 charger and a 5V booster. Wiring picture, how long it lasts, and code to make the battery last longer."
date: 2026-12-28
permalink: /guides/esp32-battery/
guide_topic: "Batteries"
categories: [guides]
tags: [esp32, tp4056, battery]
products:
  - B0HV125CN9
  - B0HT72Q4WM
  - B0DFKNT4RG
  - B0DRW4GLJM
---

One lithium battery, a TP4056 charger and a small 5 V booster will run an ESP32 anywhere, and charge from USB-C.

**Just want the wiring?** It's [right here](#wiring). **Battery going flat too fast?** Jump to [make it last longer](#make-it-last-longer).

## What you need

- An ESP32 board. This guide uses our [DST 38-pin ESP32 board](/shop/dst-esp32-wroom-32e-development-board-38-pin-usb-c-cp2102/); the 30-pin one works the same way
- A TP4056 charger module with **OUT+** and **OUT−** pads
- **One** 3.7 V lithium battery (an 18650 or a flat LiPo) with its own protection circuit
- A battery holder, if it's an 18650
- A 5 V booster ("boost converter") that can give at least 0.5 A
- An on/off switch, like our [round rocker switch](/shop/round-rocker-switch-spst-2-pin-12v-dc-10a-black-20mm-mini-toggle-with-terminal-w/), and wire

**Get the first two together:** our [ESP32 Battery Bundle](/shop/dst-esp32-battery-bundle-esp32-wroom-32-development-board-with-tp4056-lithium/) has the 30-pin board and three TP4056 chargers.

**Choosing the battery:** the TP4056 usually charges at 1 A, which is too much for a small one. Pick a battery whose maker allows 1 A charging. For most, that means 2,000 mAh or more. [Why 2,000 mAh, and other battery questions answered](/guides/tp4056-battery/).

## Wiring

<img src="/assets/images/esp32-battery-wiring.svg" alt="Battery to B+ and B- on the TP4056, OUT+ through a switch to the 5 V booster, booster to 5V and GND on the ESP32" width="520" height="900" style="width:100%;max-width:440px;height:auto">

| From | To |
|---|---|
| Battery + | TP4056 B+ |
| Battery − | TP4056 B− |
| TP4056 OUT+ | Switch, then booster IN+ |
| TP4056 OUT− | Booster IN− |
| Booster VOUT+ | ESP32 5V |
| Booster VOUT− | ESP32 GND |

**On the 38-pin board,** with the USB-C port at the bottom, **5V** is the bottom pin on the left and **GND** is the top pin on the right. On the 30-pin board, 5V is marked **VIN**. See the [full pinout](/setup/esp32-38pin/#pinout).

1. Solder everything except two things: the battery, and the wire to the ESP32's 5V pin. Leave the switch off.
2. Check + and − twice. Connecting the battery backwards can destroy the charger.
3. Connect the battery. If nothing comes out of OUT+, plug USB-C into the charger for a moment to wake it, then unplug it.
4. Switch on and measure the booster's output with a multimeter. If it has a screw, turn it until you read 5.0 V.
5. Switch off, connect the ESP32's 5V wire, then switch on.

## Using it safely

- **Unplug the battery side before plugging USB into the ESP32.** Switch off and take the wire off the 5V pin, so the computer's 5 V can't flow back into the booster.
- **Switch the ESP32 off while charging.** The charger stops when the current gets low. A running ESP32 can keep it from ever getting there.
- Charge on a hard surface, where you can see it. Stop if the battery gets hot or swells.
- Don't solder straight onto an 18650. Use a holder.
- One battery only. Never wire two in a row (in series) to a TP4056.

## Can I skip the booster?

It can work, but it isn't reliable. A battery gives 4.2 V when full and about 3.7 V for most of its life. The ESP32 needs at least 3.0 V, and the regulator on our 38-pin board (an AMS1117) uses up another 1.1 to 1.3 V. So once the battery drops a little, the ESP32 can restart whenever Wi-Fi switches on.

**Never connect the battery to the 3V3 pin.** A full battery is 4.2 V, and the ESP32's limit is 3.6 V.

## How long will it last?

For a 3,000 mAh battery, after losses in the booster:

| What the ESP32 is doing | Average current | Lasts about |
|---|---|---|
| Wi-Fi on all the time | 100 mA | 19 hours |
| Asleep, waking now and then | 10 mA | 8 days |

These are estimates. Your board, booster and sensors will change them.

The ESP32 chip itself only needs about 0.01 mA asleep. On a development board, the power light, USB chip and regulator use far more than that, and so does the booster.

## Make it last longer

Let the ESP32 sleep between readings. This wakes it every 10 minutes, does its job, and goes back to sleep:

```cpp
#include <Arduino.h>

const int BATTERY_PIN = 34;
const uint64_t SLEEP_MINUTES = 10;

void setup() {
  Serial.begin(115200);

  // The two resistors halve the voltage, so double it back.
  float volts = analogReadMilliVolts(BATTERY_PIN) * 2 / 1000.0;
  Serial.printf("Battery: %.2f V\n", volts);

  // Read your sensors and send your data here.

  Serial.flush();
  esp_sleep_enable_timer_wakeup(SLEEP_MINUTES * 60 * 1000000ULL);
  esp_deep_sleep_start();
}

void loop() {}
```

It starts from the top each time it wakes, so everything goes in `setup()`.

**To read the battery level,** add two 100k resistors: one from booster IN+ to GPIO 34, and one from GPIO 34 to GND. Don't connect the battery straight to a pin. About 4.2 V is full, and 3.4 V means charge it soon. Without the resistors, ignore the number.

## If something isn't working

**ESP32 keeps restarting.** The power is dipping. Use shorter, thicker wires, or a booster that can give more current.

**Nothing on OUT+.** Plug in USB-C for a moment. The protection chip switches off when a battery is first connected or runs flat.

**Charger light never changes.** Something is still drawing power. Switch the ESP32 off.

**Gets warm while charging.** The TP4056 does run warm at 1 A. Give it some air. The battery shouldn't get hot.

## Where these facts come from

The charging figures are from the TP4056 datasheet, and the voltage limits and sleep current are from Espressif's [ESP32-WROOM-32](https://documentation.espressif.com/esp32-wroom-32_datasheet_en.pdf) and [ESP32](https://documentation.espressif.com/esp32_datasheet_en.pdf) datasheets. The regulator figure is from the [AMS1117 datasheet](https://files.waveshare.com/upload/b/b8/AMS1117-datasheet.pdf).
