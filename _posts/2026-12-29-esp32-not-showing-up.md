---
layout: post
title: "ESP32 Not Showing Up on Your Computer? Try This"
description: "ESP32 not showing up in Arduino IDE, or uploads failing? Check the cable, the driver and the BOOT button, in that order. With a test program."
date: 2026-12-29
permalink: /guides/esp32-not-showing-up/
guide_topic: "ESP32 and LEDs"
categories: [guides]
tags: [esp32, arduino, troubleshooting]
products:
  - B0HT72Q4WM
  - B0DJPZHZ1X
---

**Try another USB cable first.** Many cables only charge and can't carry data. The board's light comes on, but your computer never sees it.

**No port in Arduino IDE?** Start at step 1. **Port is there, but uploads fail?** Go to [upload fails](#the-port-is-there-but-uploads-fail).

## The board doesn't show up

1. **Swap the cable** for one you know moves files, such as a phone's data cable.
2. **Plug straight into the computer,** not a USB hub. Try another USB port too.
3. **Unplug everything wired to the ESP32.** A wiring mistake can stop it starting.
4. **See if a port appears.** Use the check below.
5. **Still nothing?** Install [the driver](#install-the-driver).

### Check for the port

| Computer | Look here |
|---|---|
| Windows | Device Manager > Ports (COM & LPT) |
| Mac | Terminal: `ls /dev/cu.*` |
| Linux | Terminal: `ls /dev/tty*` |

Look with the board unplugged, then again with it plugged in. **The new one is your ESP32.** In Arduino IDE, pick it under **Tools > Port**.

### Install the driver

The small USB chip on the board needs a driver. Pick the one for your board:

| Board | USB chip | Driver |
|---|---|---|
| Our 38-pin | CP2102 | [Silicon Labs](https://www.silabs.com/developer-tools/usb-to-uart-bridge-vcp-drivers) |
| Our 30-pin | CH340 | [WCH for Windows](https://www.wch-ic.com/downloads/ch341ser_exe.html) or [Mac](https://www.wch-ic.com/downloads/ch341ser_mac_zip.html) |
| Another make | Read the small chip near the USB port | Match the name |

Install it, unplug the board, then plug it back in.

**In Device Manager with a yellow triangle?** Windows sees the board but has no driver. Install it and the triangle goes.

## The port is there, but uploads fail

<img src="/assets/images/esp32-boot-button.svg" alt="Hold the BOOT button, click Upload, and let go when it starts writing" width="520" height="430" style="width:100%;max-width:440px;height:auto">

Find your message:

| What it says | What to do |
|---|---|
| Failed to connect | Hold **BOOT**, click Upload, let go when it writes |
| Wrong boot mode detected | Same as above |
| Port busy, or access denied | Close other programs using the port |
| Permission denied (Linux) | See [Linux](#linux-says-permission-denied) |

**Still failing?**

1. Check **Tools > Board** says **ESP32 Dev Module**.
2. Take any wires off **TX, RX, GPIO 0, 2 and 12**. They can block an upload.
3. Set **Tools > Upload Speed** to **115200**.

## Test it

This sends a message every second. Set the Serial Monitor to **115200**.

```cpp
#include <Arduino.h>

const int LED_PIN = 2;   // the blue light on our 30-pin board

int count = 0;

void setup() {
  Serial.begin(115200);
  pinMode(LED_PIN, OUTPUT);
}

void loop() {
  digitalWrite(LED_PIN, count % 2);
  Serial.print("It works! ");
  Serial.println(count);
  count = count + 1;
  delay(1000);
}
```

You should see "It works!" and a number going up. The 30-pin board's light blinks too. The 38-pin board has no light you can control, so just watch the messages.

**Strange symbols instead?** The speed is wrong. Set the Serial Monitor to 115200.

## Using an ESP32-C3 or S3?

Many of these plug straight into the main chip, so there's no driver to install.

**No port, or uploads fail:**

1. Hold **BOOT**.
2. Tap **RST** (or EN) once.
3. Let go of **BOOT**.
4. Pick the port, as it may have changed, and upload.
5. Tap **RST** to start your program.

**Uploads work, but the Serial Monitor is empty:** set **Tools > USB CDC On Boot** to **Enabled** and upload again.

**Our round display board** stays off until you hold **PWR** for about 3 seconds. See its [setup guide](/setup/round-display/).

## Linux says "permission denied"

Run this, then log out and back in:

```bash
sudo usermod -a -G dialout $USER
```

On Arch Linux, use `uucp` instead of `dialout`.

## Is the board broken?

Try it on another computer with another cable. If there's still no light and no port, it may be faulty.

**Bought it from us?** Message us through your Amazon order and we'll help.

## Where these facts come from

- Upload errors, cables and hubs: [Espressif's Arduino troubleshooting](https://docs.espressif.com/projects/arduino-esp32/en/latest/troubleshooting.html).
- Finding the port, and Linux: [Espressif's serial connection guide](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/get-started/establish-serial-connection.html).
- The BOOT button: [Espressif's boot mode guide](https://docs.espressif.com/projects/esptool/en/latest/esp32/advanced-topics/boot-mode-selection.html).
- USB chips and lights: our own boards.
