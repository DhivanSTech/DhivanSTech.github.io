---
layout: page
guide_topic: "Board setup"
title: "Round Touch Display: Setup Guide"
permalink: /setup/round-display/
description: "Setup guide for the DST ESP32-S3 1.28 inch round touch display board: how to switch it on, pinout, board settings and example code."
---

<div class="post-content" markdown="1">

For the [DST ESP32-S3 1.28" round touch display board](/shop/dst-esp32-s3-round-touch-display-board-1-28-inch-240x240-ips-lcd-gc9a01-n16r8/) (N16R8, 240x240).

**Just want it on?** Follow the three steps below. **Writing code?** Jump to the [pinout](#pinout), [board settings](#board-settings) or [first program](#first-program). **Stuck?** See [if something isn't working](#if-something-isnt-working).

## Switch it on

1. Plug in a USB-C **data** cable.
2. Hold the **PWR** button (the middle one on the edge) for about 3 seconds.
3. The board starts, and a COM port appears on your computer.

A flashing red light on its own only means the battery charger has power. The board is still off until you hold PWR, even on USB.

<img src="/assets/images/round-display-start.jpg" alt="Where the PWR button is, and the three steps to switch on" width="1000" height="1000" loading="lazy" style="max-width:min(100%,560px);height:auto;border-radius:8px">

## Pinout

| Part | Signal | GPIO |
|---|---|---|
| Screen (GC9A01, SPI) | SCLK | 3 |
| | MOSI | 10 |
| | CS | 2 |
| | DC | 18 |
| | RST | 21 |
| | Backlight (high = on) | 42 |
| Touch (CST816D, I2C, address 0x15) | SDA | 8 |
| | SCL | 9 |
| | INT | 11 |
| | RST (shared with BOOT) | 0 |
| Buttons (low when pressed) | Up | 14 |
| | PWR | 15 |
| | Down | 16 |
| | BOOT | 0 |
| microSD (SPI) | CS | 40 |
| | SCK | 41 |
| | MOSI | 47 |
| | MISO | 48 |
| USB | D- / D+ | 19 / 20 |

Use the pins above with any library. Turn colour inversion **on** for the screen, or the colours look like a negative.

## Board settings

**Arduino IDE** (Tools menu):

| Setting | Value |
|---|---|
| Board | ESP32S3 Dev Module |
| USB CDC On Boot | Enabled |
| Flash Size | 16MB |
| Flash Mode | QIO 80MHz |
| PSRAM | OPI PSRAM |

**PlatformIO** (`platformio.ini`):

```ini
[env:round]
platform = espressif32
board = esp32-s3-devkitc-1
framework = arduino
lib_deps = lovyan03/LovyanGFX@^1.2.0
board_build.arduino.memory_type = qio_opi
board_build.flash_mode = qio
board_upload.flash_size = 16MB
board_build.partitions = default_16MB.csv
build_flags =
    -DBOARD_HAS_PSRAM
    -DARDUINO_USB_CDC_ON_BOOT=1
monitor_speed = 115200
```

## First program

This draws on the screen and puts a dot where you touch. It needs the **LovyanGFX** library (Arduino IDE: Tools > Manage Libraries).

```cpp
#include <Arduino.h>
#define LGFX_USE_V1
#include <LovyanGFX.hpp>

class RoundDisplay : public lgfx::LGFX_Device {
  lgfx::Panel_GC9A01 panel;
  lgfx::Bus_SPI bus;
  lgfx::Light_PWM light;
  lgfx::Touch_CST816S touch;

 public:
  RoundDisplay() {
    auto b = bus.config();
    b.spi_host = SPI3_HOST;
    b.freq_write = 40000000;
    b.spi_3wire = true;
    b.pin_sclk = 3;
    b.pin_mosi = 10;
    b.pin_miso = -1;
    b.pin_dc = 18;
    bus.config(b);
    panel.setBus(&bus);

    auto p = panel.config();
    p.pin_cs = 2;
    p.pin_rst = 21;
    p.panel_width = 240;
    p.panel_height = 240;
    p.readable = false;
    p.invert = true;       // without this the colours look like a negative
    p.bus_shared = false;
    panel.config(p);

    auto l = light.config();
    l.pin_bl = 42;
    l.freq = 12000;
    l.pwm_channel = 7;
    light.config(l);
    panel.setLight(&light);

    auto t = touch.config();
    t.i2c_port = 0;
    t.i2c_addr = 0x15;
    t.pin_sda = 8;
    t.pin_scl = 9;
    t.pin_int = 11;
    t.pin_rst = -1;        // touch reset shares GPIO0 with BOOT, so we do it below
    t.freq = 400000;
    t.x_min = 0;
    t.x_max = 239;
    t.y_min = 0;
    t.y_max = 239;
    t.bus_shared = false;
    touch.config(t);
    panel.setTouch(&touch);

    setPanel(&panel);
  }
};

RoundDisplay lcd;

void setup() {
  Serial.begin(115200);

  pinMode(40, OUTPUT);     // keep the microSD card deselected
  digitalWrite(40, HIGH);

  pinMode(0, OUTPUT);      // reset the touch chip, then let go of GPIO0
  digitalWrite(0, LOW);
  delay(5);
  pinMode(0, INPUT_PULLUP);
  delay(50);

  lcd.init();
  lcd.setBrightness(200);
  lcd.fillScreen(TFT_BLACK);
  lcd.drawCircle(120, 120, 118, TFT_CYAN);
  lcd.setTextColor(TFT_WHITE);
  lcd.setTextDatum(middle_center);
  lcd.setTextSize(2);
  lcd.drawString("Hello!", 120, 105);
  lcd.drawString("Touch me", 120, 135);
}

void loop() {
  int32_t x, y;
  if (lcd.getTouch(&x, &y)) {
    lcd.fillCircle(x, y, 5, TFT_ORANGE);
    Serial.printf("touch %d, %d\n", (int)x, (int)y);
  }
  delay(10);
}
```

## If something isn't working

**Nothing on the screen.** Hold PWR for 3 seconds. A new program must also turn on the backlight (GPIO 42).

**No COM port.** Hold PWR first, then try another cable. Many USB-C cables only charge.

**Upload fails.** Hold BOOT, press and release RST, let go of BOOT, then upload again. Press RST when it's done.

**Colours look like a negative.** Turn colour inversion on.

**Wi-Fi won't connect.** The board uses 2.4 GHz Wi-Fi only, not 5 GHz.

## What isn't on this version

The RGB LEDs, microphone, speaker, real-time clock (RTC) and motion sensor (IMU) are not fitted. Their spaces on the board are empty, so code that looks for them won't find them. A clock can get the time over Wi-Fi.

There is a connector for a LiPo battery. The battery isn't included.

## Need help?

Message us through your Amazon order and say what you see on the screen and what the red light is doing.

</div>
