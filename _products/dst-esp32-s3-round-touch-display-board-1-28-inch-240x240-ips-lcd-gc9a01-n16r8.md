---
layout: product
title: "DST ESP32-S3 Round Touch Display, 1.28 Inch"
description: "A round touch screen with an ESP32-S3 built in, so there is no wiring to do. Make a desk clock, gauge, weather display or Home Assistant dial."
guide_url: "/setup/round-display/"
keep_text: true  # our own text: the nightly Amazon sync leaves it alone
category: "electrical-components"
price: "£25.07"
stock: in
amazon_url: "https://www.amazon.co.uk/dp/B0HTZKPYMM"
asin: "B0HTZKPYMM"
image: "https://m.media-amazon.com/images/I/41UQRnee3HL.jpg"
images:
  - "https://m.media-amazon.com/images/I/71KWk-7Q97L.jpg"
  - "https://m.media-amazon.com/images/I/71q-4lu2aYL.jpg"
  - "https://m.media-amazon.com/images/I/61LYSzjAl6L.jpg"
  - "https://m.media-amazon.com/images/I/71eAheuK1qL.jpg"
  - "https://m.media-amazon.com/images/I/71v0fsD+78L.jpg"
  - "https://m.media-amazon.com/images/I/713K9HG-goL.jpg"
  - "https://m.media-amazon.com/images/I/715un34LzfL.jpg"
  - "https://m.media-amazon.com/images/I/71gYgllfH9L.jpg"
featured: false
badge: ""
tags: ['esp32', 'display']
specs:
  screen: "1.28 inch round IPS, 240x240 (GC9A01)"
  touch: "Capacitive (CST816D)"
  chip: "ESP32-S3, dual-core 240 MHz"
  memory: "16 MB flash, 8 MB PSRAM"
  wireless: "Wi-Fi 2.4 GHz, Bluetooth LE"
  usb: "USB-C (power, upload and serial)"
  buttons: "5 (Up, PWR, Down, BOOT, RST)"
  storage: "microSD card slot"
  battery: "LiPo connector (battery not included)"
verified_specs: [screen, touch, chip, memory, wireless, usb, buttons]
test_notes: "Tested on one board, 22 December 2026. Wi-Fi: 5 minutes connected with no drops, and it got the time online. Bluetooth: found by a phone app. Screen: colours right, no dead pixels. Touch: accurate to within 12 pixels over 5 taps. Memory: 4 MB written and read back with no errors. The microSD slot detected a 64 GB card; reading and writing files, and running from a battery, are not tested."
---
## Getting started

1. Plug in a USB-C **data** cable.
2. Hold the **PWR** button for about 3 seconds. The board stays off until you do, even on USB.
3. Upload your program with Arduino IDE or PlatformIO.

[Full setup guide: pinout, board settings and example code](/setup/round-display/)

## Good to know

- Wi-Fi is 2.4 GHz only, not 5 GHz.
- This is the screen-focused version. RGB LEDs, microphone, speaker, real-time clock (RTC) and motion sensor (IMU) are not fitted. A clock can get the time over Wi-Fi.
- In the box: 1 board.
