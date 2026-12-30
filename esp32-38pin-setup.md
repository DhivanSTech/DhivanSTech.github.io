---
layout: page
guide_topic: "Board setup"
title: "ESP32 38-Pin Board: Setup Guide"
permalink: /setup/esp32-38pin/
description: "Setup guide for the DST ESP32-WROOM-32E 38-pin USB-C board: driver, Arduino settings, pinout, which pins to use and a first program."
---

<div class="post-content" markdown="1">

For the [DST ESP32-WROOM-32E 38-pin board](/shop/dst-esp32-wroom-32e-development-board-38-pin-usb-c-cp2102/) (USB-C, CP2102).

**Just starting?** Follow the steps below. **Wiring something up?** Jump to the [pinout](#pinout) or [which pins to use](#which-pins-to-use). **Stuck?** See [if something isn't working](#if-something-isnt-working).

## Get it running

1. Plug in a USB-C **data** cable. The power light comes on.
2. In Arduino IDE, open **Boards Manager** and install **esp32** by Espressif.
3. Under **Tools > Board**, pick **ESP32 Dev Module**.
4. Under **Tools > Port**, pick the port that appeared when you plugged the board in.
5. Click **Upload**. No button press needed.

No new port? Install the [CP210x driver from Silicon Labs](https://www.silabs.com/developer-tools/usb-to-uart-bridge-vcp-drivers), then plug the board in again.

## First program

This lists the Wi-Fi networks near you. Nothing to wire up. Open the Serial Monitor at **115200** to see them.

```cpp
#include <Arduino.h>
#include <WiFi.h>

void setup() {
  Serial.begin(115200);
  WiFi.mode(WIFI_STA);
}

void loop() {
  Serial.println("Looking for Wi-Fi networks...");
  int found = WiFi.scanNetworks();
  for (int i = 0; i < found; i++) {
    Serial.printf("%d: %s (%d dBm)\n", i + 1, WiFi.SSID(i).c_str(), (int)WiFi.RSSI(i));
  }
  Serial.printf("%d found\n\n", found);
  delay(10000);
}
```

## Pinout

<img src="/assets/images/esp32-38pin-pinout.jpg" alt="Pinout of the 38-pin ESP32 board, seen from above with the USB-C port at the bottom" width="1400" height="1400" loading="lazy" style="max-width:min(100%,720px);height:auto;border-radius:8px">

## Which pins to use

| Use | GPIO |
|---|---|
| Good for anything | 4, 13, 14, 16, 17, 18, 19, 21, 22, 23, 25, 26, 27, 32, 33 |
| Input only | 34, 35, 36, 39 |
| Read when the board starts, so take care | 0, 2, 5, 12, 15 |
| Used by USB | 1, 3 |
| Don't use (the board's own memory) | 6, 7, 8, 9, 10, 11 |

| For | Pins |
|---|---|
| I2C (screens, sensors) | SDA 21, SCL 22 |
| SPI | MOSI 23, MISO 19, SCK 18, SS 5 |
| Second serial port | RX 16, TX 17 |
| Analogue output | 25, 26 |
| Analogue input with Wi-Fi on | 32, 33, 34, 35, 36, 39 |

- The pins are **3.3 V**. Don't connect a 5 V signal straight to one.
- **5V** is power in or out. **3V3** is power out for sensors.

## PlatformIO

```ini
[env:esp32]
platform = espressif32
board = esp32dev
framework = arduino
monitor_speed = 115200
```

## If something isn't working

**No port.** Try another cable first, as many USB-C cables only charge. Then install the CP210x driver.

**Upload fails.** Hold **BOOT**, click Upload, and let go once it starts writing.

**Blink does nothing.** This board has no light on GPIO 2. Wire an LED and a 330 ohm resistor from a pin to GND.

**Won't start with something connected.** Unplug anything on GPIO 0, 2, 5, 12 or 15 and try again.

**Wi-Fi won't connect.** The board uses 2.4 GHz Wi-Fi only, not 5 GHz.

**Analogue readings go wrong with Wi-Fi on.** Use GPIO 32 to 39 instead.

## Need help?

Message us through your Amazon order and say what you see in Arduino IDE.

</div>
