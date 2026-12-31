---
layout: post
title: "Make a Room Humidity Sensor (ESP32)"
description: "A little screen that shows how warm and how damp a room is, and says so when it's too damp. Works without Wi-Fi, or shows on your phone too."
date: 2026-12-30
permalink: /guides/esp32-humidity-sensor/
project:          # its card on /go/youtube/; words are what people might search for
  name: "Humidity sensor"
  line: "Says when a room is too damp."
  picture: /assets/images/esp32-humidity-sensor.gif
  words: "thermometer, hygrometer, weather, mould, mold, moisture, wet windows, condensation, washing, heat, hot, cold, home assistant"
guide_topic: "ESP32 and screens"
categories: [guides]
tags: [esp32, oled, dht22, humidity, temperature, damp]
videos: []        # its YouTube videos, once public (see esp32-desk-buddy)
products:
  - B0DJPZHZ1X
  - B0F2ZGGHVG
  - B0DH8D9N9F
---

Wet windows in the morning? This little screen shows **how warm and how damp the room is**, in big numbers. When the air gets too damp it says **DAMP**, so you know to open a window. It also knows about the washing on the radiator.

<img src="/assets/images/esp32-humidity-sensor.gif" alt="The screen showing 21.5 degrees and 48 percent, then climbing to 69 percent with the word DAMP" width="528" height="272" style="width:100%;max-width:528px;height:auto">

*Shown much bigger than real life: the real screen is about as wide as a £1 coin. This is what the code draws, run on a computer.*

It works on its own, with **no Wi-Fi and no app**. If you like, it can [show on your phone too](#3-see-it-on-your-phone-if-you-like).

## What you need

| | How many | What it is |
|---|---|---|
| [ESP32 board, 30-pin, USB-C](/shop/esp32-development-boards/) | 1 | The small computer that runs it |
| [Small screen, 0.96 inch, blue](/shop/oled-display-module-096-inch-128x64-lcd-ssd1306-i2c-iic-spi-serial-interface-yel/) | 1 | 128 x 64 dots that light up blue |
| DHT22 temperature and humidity sensor, on a 3-pin board | 1 | Feels how warm and how damp the air is. White sensor on a red board, marked DHT22 or AM2302. Not the blue DHT11. **Not in our shop yet** |
| [Jumper wires, female to female](https://www.amazon.co.uk/s?k=female+to+female+jumper+wires+20cm+40) | 7 | Wires with a push-on socket at both ends, no tools. 20 cm long is right, and one pack of 40 is plenty |
| [USB-C cable, 1 m](/shop/usb-c-cable-android-charging-fast-charger-durable/) | 1 | To plug it into your computer. The other end is the ordinary USB plug |

You also need a **computer**, a small cardboard box, tape and scissors. A USB phone charger can run it once it's finished. No soldering, and about an hour.

{% include live-price.html asins="B0DJPZHZ1X,B0F2ZGGHVG" before="The board and screen come to about " after=". That leaves out the sensor, which isn't in our shop yet, and the wires and a cable." %} Prices come from Amazon and they change. The one at the checkout is the real one, and delivery may be extra.

[Get the parts](#get-the-parts)

{% include build-video.html %}

## 1. Push the wires on

**Keep the USB cable unplugged for now.**

The letters on each part are just names for its pins. **Match the names in the picture** and you're done. Turn the board over and left and right swap, so go by the letters printed beside the pins.

The picture shows our red sensor board. Other makers' boards may say +, OUT and - instead of VCC, DAT and GND, in a different order.

<img src="/assets/images/esp32-humidity-sensor-30.svg" alt="Screen: SCL to D22, SDA to D21, GND to GND, VCC to 3V3. Sensor: DAT to D14, VCC to D13, GND to GND" width="520" height="520" style="width:100%;max-width:460px;height:auto">

The pins on your screen may be in a different order from the picture. **Match the letters, not the position.**


Use female to female jumper wires, the ones with a socket on both ends. One end goes on the part, the other on the board.

**The board has two GND pins.** The screen uses the one next to 3V3. The sensor uses the one next to VIN.

**Check these before you plug in:**

- **The screen's VCC goes to 3V3, and the sensor's VCC goes to D13.** Nothing goes to VIN.
- **GND and VCC are the right way round** on the screen and the sensor. Swapped, they can damage it.

If a wire comes out later, unplug the USB cable straight away.

<details markdown="1">
<summary><strong>Which wire goes where</strong></summary>

| Screen | ESP32 board |
|---|---|
| SCL | **D22** |
| SDA | **D21** |
| GND | **GND** (the one next to 3V3) |
| VCC | **3V3** |

&nbsp;

| Sensor | ESP32 board |
|---|---|
| DAT | **D14** |
| VCC | **D13** |
| GND | **GND** (the one next to VIN) |

</details>

## 2. Put the code on

**Open this page on your computer,** so you can copy the code.

1. **Install the free [Arduino IDE](https://www.arduino.cc/en/software)** on your computer and open it. It's the app that sends code to the board.
2. **Add the board:** open **Tools > Board > Boards Manager**, search for **esp32**, and install the one by **Espressif**. It's a big download, so give it a few minutes.
3. **Add the screen:** open **Tools > Manage Libraries**, search for **Adafruit SSD1306**, and install it. If it asks about other libraries, pick **Install all**.
4. **Plug the board in** with the USB cable.
5. **Pick your board:** under **Tools > Board > esp32**, choose **ESP32 Dev Module**.
6. **Pick the port:** under **Tools > Port**, choose the one that appeared when you plugged the board in.
7. **Delete what's in the window,** paste in the code below, and click the **arrow** at the top left. Wait for **Done uploading**. Red error text means the code isn't on the board yet.

It says **Connecting...** and stays there? Hold the **BOOT** button on the board until it moves on. No port to pick? See [ESP32 not showing up](/guides/esp32-not-showing-up/).

<details markdown="1">
<summary><strong>Show the code to copy</strong></summary>

```cpp
#include <Arduino.h>
#include <WiFi.h>
#include <WebServer.h>
#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>
#include <Fonts/FreeSans9pt7b.h>
#include <Fonts/FreeSansBold18pt7b.h>

// ---- Change these if you like ----
const char *WIFI_NAME = "";        // leave this empty if you don't want the phone page
const char *WIFI_PASSWORD = "";
const int DAMP_ABOVE = 65;         // says DAMP when the humidity is higher than this
const bool FLIP = false;           // true = turn the picture upside down
// ----------------------------------

const int SDA_PIN = 21;
const int SCL_PIN = 22;
const int DATA_PIN = 14;
const int POWER_PIN = 13;          // this pin powers the sensor

Adafruit_SSD1306 screen(128, 64, &Wire, -1);
WebServer page(80);

float temperature, humidity;
bool good = false, damp = false;   // good = there is a real reading to show
int misses = 0;
String address;                    // the phone page's address, once it's on the Wi-Fi
unsigned long joinedAt = 0;

// ---- The sensor ----
int lasts(int level) {             // how long the signal stays high or low, in millionths of a second
  unsigned long start = micros();
  while (digitalRead(DATA_PIN) == level)
    if (micros() - start > 200) return 0;
  return micros() - start;
}

bool readSensor() {
  byte data[5] = {};
  pinMode(DATA_PIN, OUTPUT);       // a short low signal asks for a reading
  digitalWrite(DATA_PIN, LOW);
  delay(3);
  pinMode(DATA_PIN, INPUT_PULLUP);
  delayMicroseconds(55);
  noInterrupts();
  bool ok = lasts(LOW) && lasts(HIGH);
  for (int i = 0; ok && i < 40; i++) {
    int low = lasts(LOW), high = lasts(HIGH);
    ok = low && high;
    data[i / 8] = data[i / 8] * 2 + (high > low);     // a long high is a 1, a short one is a 0
  }
  interrupts();
  if (!ok || byte(data[0] + data[1] + data[2] + data[3]) != data[4]) return false;
  float h = (data[0] * 256 + data[1]) / 10.0, t = ((data[2] & 127) * 256 + data[3]) / 10.0;
  if (data[2] & 128) t = -t;
  if (h <= 0 || h > 100 || t < -40 || t > 80) return false;       // not possible, so don't show it
  humidity = h;
  temperature = t;
  return true;
}

void takeReading() {
  if (readSensor()) {
    misses = 0;
    good = true;
    damp = round(humidity) > (damp ? DAMP_ABOVE - 2 : DAMP_ABOVE);     // the 2 stops it flickering
  } else if (++misses >= 3) {      // three in a row: stop showing the old numbers
    good = damp = false;
    digitalWrite(POWER_PIN, LOW);  // and switch the sensor off and on again
    delay(300);
    digitalWrite(POWER_PIN, HIGH);
  }
}

// ---- The screen ----
void words(int x, int y, int size, const char *text) {
  screen.setFont();
  screen.setTextSize(size);
  screen.setCursor(x, y);
  screen.print(text);
}

int bigNumber(int y, float number, int decimals) {                // gives back where the number ends
  screen.setFont(&FreeSansBold18pt7b);
  screen.setTextSize(1);
  screen.setCursor(0, y);
  screen.print(String(number, decimals).c_str());
  return screen.getCursorX();
}

void draw() {
  screen.clearDisplay();
  screen.setTextColor(SSD1306_WHITE);
  if (address.length() && millis() - joinedAt < 30000) {          // on its own for half a minute, so you can type it in
    words(0, 4, 1, "On your phone, open:");
    screen.setFont(address.length() > 14 ? nullptr : &FreeSans9pt7b);
    screen.setCursor(0, address.length() > 14 ? 30 : 38);
    screen.print(address.c_str());
  } else if (!good) {
    words(0, 8, 2, misses < 3 ? "STARTING" : "NO READING");
    if (misses >= 3) words(0, 32, 1, "Check the sensor's\nthree wires");
  } else {
    int y = WIFI_NAME[0] ? 0 : 5;
    int x = bigNumber(y + 25, temperature, 1);
    screen.drawCircle(x + 6, y + 4, 3, SSD1306_WHITE);
    words(x + 12, y + 1, 2, "C");
    x = bigNumber(y + 53, humidity, 0);
    words(x + 3, y + 29, 2, "%");
    if (damp) {
      screen.fillRect(76, y + 30, 52, 22, SSD1306_WHITE);
      screen.setTextColor(SSD1306_BLACK);
      words(79, y + 34, 2, "DAMP");
      screen.setTextColor(SSD1306_WHITE);
    }
    if (WIFI_NAME[0]) words(0, 56, 1, address.length() ? address.c_str() : millis() < 20000 ? "Joining Wi-Fi..." : "No Wi-Fi. Retrying");
  }
  screen.display();
}

// ---- The phone page ----
void sendPage() {
  String html = "<!DOCTYPE html><html lang='en'><meta charset='utf-8'><meta name='viewport' content='width=device-width'>"
                "<meta http-equiv='refresh' content='10'><title>My room</title>"
                "<body style='background:#0d1117;color:#fff;font:bold 20vw sans-serif;text-align:center;margin:10vw 0'>";
  if (good) html += String(temperature, 1) + "&deg;C<br>" + String(humidity, 0) + "%<br>" + (damp ? "<span style='background:#fff;color:#0d1117;padding:0 4vw'>DAMP</span>" : "");
  else html += "<span style='font-size:8vw'>No reading. Check the sensor's three wires.</span>";
  page.send(200, "text/html", html);
}

void sendData() {                  // the same numbers for other gadgets, such as Home Assistant
  page.send(200, "application/json", String("{\"temperature\":") + (good ? String(temperature, 1) : String("null")) + ",\"humidity\":" + (good ? String(humidity, 1) : String("null")) + "}");
}

void lookAfterWifi() {
  static unsigned long tried = 0;
  if (!WIFI_NAME[0]) return;
  if (WiFi.status() == WL_CONNECTED) {
    if (!address.length()) {
      address = WiFi.localIP().toString();
      if (!joinedAt) joinedAt = millis();
      page.begin();
    }
    page.handleClient();
  } else {
    address = "";
    if (tried == 0 || millis() - tried > 30000) {
      tried = millis();
      WiFi.disconnect();
      WiFi.begin(WIFI_NAME, WIFI_PASSWORD);
    }
  }
}

void setup() {
  Serial.begin(115200);
  pinMode(POWER_PIN, OUTPUT);
  digitalWrite(POWER_PIN, HIGH);
  Wire.begin(SDA_PIN, SCL_PIN, 400000);
  while (true) {
    Wire.beginTransmission(0x3C);
    if (Wire.endTransmission() == 0 && screen.begin(SSD1306_SWITCHCAPVCC, 0x3C, true, false)) break;
    Serial.println("Screen not found. Check its wires.");
    delay(1000);
  }
  screen.setRotation(FLIP ? 2 : 0);
  if (WIFI_NAME[0]) {
    WiFi.setHostname("humidity-sensor");
    WiFi.mode(WIFI_STA);
    page.on("/", sendPage);
    page.on("/data", sendData);
  }
}

void loop() {
  static unsigned long lastReading = 0, lastDraw = 0;
  if (millis() - lastReading >= 3000) {
    lastReading = millis();
    takeReading();
  }
  lookAfterWifi();
  if (millis() - lastDraw >= 250) {
    lastDraw = millis();
    draw();
  }
  delay(2);
}
```

</details>

**The screen says STARTING, then shows two numbers.** The top one is the temperature. The bottom one is the humidity, which is how damp the air is. The screen is black until the code is on.

**Try it out:** breathe slowly on the sensor. The bottom number climbs, and above **65%** it says **DAMP**. That's not a comment on your breath. It clears once the number is back to 63.

**A jump after a shower or cooking is normal.** Look for a room that stays high.

## 3. See it on your phone (if you like)

Skip this and it carries on without Wi-Fi.

1. Near the top of the code, type your Wi-Fi name and password between the quote marks: `WIFI_NAME = "your wifi name"` and `WIFI_PASSWORD = "your password"`. Capital letters matter.
2. Click the **arrow** again and wait for **Done uploading**.
3. **The screen shows an address, like 192.168.1.123.** It has the screen to itself for half a minute, then sits along the bottom.
4. On a phone that's on the same Wi-Fi, type that address where you'd type a website.

<img src="/assets/images/esp32-humidity-sensor-phone.png" alt="The phone page: 21.5 degrees and 72 percent in big white numbers, with the word DAMP" width="440" height="500" style="width:100%;max-width:260px;height:auto">

The page updates every 10 seconds. It only opens at home, on your own Wi-Fi. If it stops opening one day, check the screen, because the address can change.

It needs **2.4 GHz Wi-Fi**, which most home Wi-Fi has.

## 4. Give it a home

**Unplug the USB cable first.**

1. Cut a hole **23 mm wide and 12 mm tall** in the front of your box. Tape the screen behind it.
2. **Keep the sensor outside the box,** so it measures the room and not the warm board. Pull its three wires off, poke them through a small hole, and tape the sensor to the side. Then push each wire back on by its name, and check GND and VCC again.
3. **Cut a couple of small holes in the top** to let the heat out.
4. Cut a **big hole at the back** for the USB cable. It lets air in too.
5. Sit the board inside, off any metal, and plug it back in.

The code stays on the board, so the phone charger can run it from now on. Put it on a shelf, away from radiators, sunshine and splashes.

## What next?

You can stop there. When you want more:

- **Get a phone alert when it's damp.** Already run Home Assistant? [Add your humidity sensor to it](/guides/esp32-humidity-sensor-home-assistant/). Do step 3 first. Nothing to buy, and no new wires.
- **Pick your own number.** In the code, change `DAMP_ABOVE = 65` and click the arrow again.
- **Take it on tour.** Try a night in each room and find the dampest. The winner gets the window open.

## Get the parts

From us, on Amazon:

- [ESP32 board, 30-pin, USB-C](https://www.amazon.co.uk/dp/B0DJPZHZ1X)
- [Small screen, 0.96 inch, blue](https://www.amazon.co.uk/dp/B0F2ZGGHVG)
- [USB-C cable, 1 m](https://www.amazon.co.uk/dp/B0DH8D9N9F)

**The DHT22 sensor isn't in our shop yet.** You'll also need [female to female jumper wires](https://www.amazon.co.uk/s?k=female+to+female+jumper+wires+20cm+40). Any USB-C cable that carries data will do.

<details markdown="1">
<summary>Where these facts come from</summary>

- Why 65%: the government's [ventilation guidance for new homes in England](https://www.gov.uk/government/publications/ventilation-approved-document-f) (Volume 1, 2026, table B3) uses it as the limit for a room's average over a month in the colder part of the year. For one day the limit is 85%.
- The sensor: [the datasheet](https://cdn-shop.adafruit.com/datasheets/Digital+humidity+and+temperature+sensor+AM2302.pdf) for the DHT22, also called the AM2302.
- The board: Espressif's [ESP32 datasheet](https://documentation.espressif.com/esp32_datasheet_en.pdf).
- The screen: our own product photos and [Adafruit's OLED guide](https://learn.adafruit.com/monochrome-oled-breakouts/arduino-library-and-examples).

</details>

## If something isn't right

**Unplug the USB cable before you touch any wires.**

**The screen stays black.** Check the code finished uploading. Then push the screen's four wires fully on and check each name: VCC to 3V3, GND to GND, SCL to D22, SDA to D21.

**It says NO READING.** Check the sensor's three wires: VCC to D13, DAT to D14, GND to GND. Then check it's a **DHT22** or **AM2302**, which is white. The blue DHT11 won't work with this code.

**It's upside down.** In the code, change `FLIP = false` to `FLIP = true` and click the arrow again.

**It says "No Wi-Fi. Retrying".** Check the name and password in the code. It can't use 5 GHz Wi-Fi.

**The phone page won't open.** Check the phone is on the same Wi-Fi, not mobile data or the guest Wi-Fi. Type the address exactly as the screen shows it.

**The temperature looks too high.** Move the sensor further from the board, the charger and any radiator.
