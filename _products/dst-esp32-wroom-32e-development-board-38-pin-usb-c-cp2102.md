---
layout: product
title: "DST ESP32-WROOM-32E Board, 38-Pin, USB-C"
description: "An ESP32 board with Wi-Fi and Bluetooth, USB-C and 26 usable pins. It fits a breadboard with a free row on each side."
guide_url: "/setup/esp32-38pin/"
keep_text: true  # our own text: the Amazon sync leaves it alone
coming_soon: true  # not on sale yet: take this line out once it has been in stock
category: "electrical-components"
price: "From £10.99"
image: "https://m.media-amazon.com/images/I/41p5w2AzWQL.jpg"
images:
  - "https://m.media-amazon.com/images/I/81P-t1ZxWhL.jpg"
  - "https://m.media-amazon.com/images/I/81YG1i5ohmL.jpg"
  - "https://m.media-amazon.com/images/I/612R7ZkeI5L.jpg"
  - "https://m.media-amazon.com/images/I/71RFi0dOhrL.jpg"
  - "https://m.media-amazon.com/images/I/61l9NIbu0dL.jpg"
  - "https://m.media-amazon.com/images/I/71aTuwQz7HL.jpg"
  - "https://m.media-amazon.com/images/I/81Lq2Y-3iTL.jpg"
featured: false
badge: ""
tags: ['esp32', 'microcontroller']
related:
  - B0DLYXPZ17
  - B0DLYTCS3J
specs:
  connectivity: "Wi-Fi 802.11 b/g/n (2.4 GHz), Bluetooth 4.2 (Classic + BLE)"
  module: "ESP32-WROOM-32E, dual-core 240 MHz (chip revision v3)"
  supply_voltage: "5 V (USB-C or 5V pin), 3.3 V logic"
  flash_memory: "4 MB (no PSRAM)"
  gpio_count: 26
  usb_interface: "USB-C (CP2102)"
  buttons: "EN (reset) and BOOT"
  dimensions: "56 x 26 x 16 mm"
  weight: "10.1 g"
variants:
  - label: "1 board"
    asin: "B0HT72Q4WM"
    price: "£10.99"
    url: "https://www.amazon.co.uk/dp/B0HT72Q4WM"
    image: "https://m.media-amazon.com/images/I/41p5w2AzWQL.jpg"
    stock: out
  - label: "3 boards"
    asin: "B0HT73PYYT"
    price: "£30.00"
    url: "https://www.amazon.co.uk/dp/B0HT73PYYT"
    image: "https://m.media-amazon.com/images/I/51qdLkAEIlL.jpg"
    stock: out
---
## Getting started

1. Plug in a USB-C **data** cable.
2. In Arduino IDE, pick **ESP32 Dev Module** and the new port.
3. Click Upload. No button press needed.

[Full setup guide: pinout, board settings and example code](/setup/esp32-38pin/)

## Good to know

- 38 pins in two rows, 0.9" apart. On a breadboard, one row of holes stays free on each side.
- Don't use GPIO 6 to 11. They run the board's own memory.
- There is a power light, but no light your program can control. Blink examples need an LED of your own.
- Works with Arduino IDE, PlatformIO, ESP-IDF and MicroPython.
