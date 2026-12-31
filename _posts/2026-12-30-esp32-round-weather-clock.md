---
layout: post
title: "Make a Desk Clock That Tells You the Weather"
description: "A little round desk clock that sets itself and tells you the weather where you live. One board, no wires, no sign-ups. Code to copy and paste."
date: 2026-12-30
permalink: /guides/esp32-round-weather-clock/
project:          # its card on /go/youtube/; words are what people might search for
  name: "Desk clock"
  line: "Tells you the time and the weather."
  picture: /assets/images/esp32-round-weather-clock.gif
  words: "watch, time, forecast, temperature, rain, sun, date"
guide_topic: "ESP32 and screens"
categories: [guides]
tags: [esp32, round-display, clock, weather]
videos: []        # its YouTube videos, once public (see esp32-desk-buddy)
products:
  - B0HTZKPYMM
  - B0DH8D9N9F
---

A little round clock that **tells you the weather where you live**, so you know before you go out. Taking the coat is still your job. It **sets itself**, and the clocks go forward and back on their own. Tap it for clock hands, if you're feeling posh.

<img src="/assets/images/esp32-round-weather-clock.gif" alt="A round clock showing the time, the date, a sun behind a cloud and 14 degrees, then changing to clock hands" width="400" height="400" style="width:100%;max-width:400px;height:auto">

*Shown bigger than real life: the real screen is about 33 mm across. This is what the code draws, with made-up weather.*

## What you need

| | How many | What it is |
|---|---|---|
| [Round touch screen board, 1.28 inch](/shop/dst-esp32-s3-round-touch-display-board-1-28-inch-240x240-ips-lcd-gc9a01-n16r8/) | 1 | A small computer with a round colour touch screen built in |
| [USB-C cable, 1 m](/shop/usb-c-cable-android-charging-fast-charger-durable/) | 1 | To plug it into your computer. The other end is the ordinary USB plug |

You also need a **computer**, **2.4 GHz Wi-Fi** (most home Wi-Fi has it), a small cardboard box, tape and scissors. No wires, no soldering, nothing to sign up for, and about 45 minutes.{% include live-price.html asins="B0HTZKPYMM" before=" The board is about " after=", plus a cable if you need one." %}

*Prices come from Amazon and they change. The one at the checkout is the real one, and delivery may be extra.*

[Get the parts](#get-the-parts)

{% include build-video.html %}

## 1. Switch the board on

1. Plug it into your computer with the USB cable.
2. **Hold the middle button on the edge for 3 seconds.** It's marked **PWR** in this picture. Turn it over: this is the back.

<img src="/assets/images/esp32-round-weather-clock-start.jpg" alt="The back of the board, with an arrow to the PWR button in the middle of the left edge" width="1000" height="1000" style="width:100%;max-width:440px;height:auto">

**The screen turns on, and your computer finds the board.** Whatever is on the screen, your clock replaces it in step 3. Only a flashing red light? It's still off, so hold **PWR** a bit longer.

## 2. Set up your computer

**Open this page on your computer,** so you can copy the code later.

1. **Install the free [Arduino IDE](https://www.arduino.cc/en/software)** on your computer and open it. It's the app that sends code to the board.
2. **Add the board:** open **Tools > Board > Boards Manager**, search for **esp32**, and install the one by **Espressif**. It's a big download, so give it a few minutes.
3. **Add two helpers:** open **Tools > Manage Libraries**. Search for **LovyanGFX** and install it. Then do the same for **ArduinoJson**.
4. **Pick your board:** under **Tools > Board > esp32**, choose **ESP32S3 Dev Module**.
5. **Pick the port:** under **Tools > Port**, choose the one that appeared when you switched the board on.
6. **Change three lines in the Tools menu.** Leave everything else alone.

<img src="/assets/images/esp32-round-weather-clock-menu.svg" alt="Drawing of the Tools menu. USB CDC On Boot is Enabled, Flash Size is 16MB and PSRAM is OPI PSRAM" width="520" height="330" style="width:100%;max-width:480px;height:auto">

*Our drawing of the menu, not a screenshot. Yours has more lines.*

## 3. Put the code on

1. **Delete what's in the window** and paste in the code below.
2. Near the top, type in your **Wi-Fi name**, your **Wi-Fi password** and the **first half of your postcode**, like `SW1A`. Keep the quote marks.
3. Click the **arrow** at the top left. Wait for **Done uploading**. Red error text means the code isn't on the board yet.

In Northern Ireland, type your map position instead of a postcode, like `54.60,-5.93`. To find it, open Google Maps on a computer and right-click your area. The two numbers at the top are your map position. The clock always shows UK time.

<details markdown="1">
<summary><strong>Show the code to copy</strong></summary>

```cpp
#include <Arduino.h>
#include <WiFi.h>
#include <HTTPClient.h>
#include <NetworkClientSecure.h>
#include <ArduinoJson.h>
#include <time.h>
#define LGFX_USE_V1
#include <LovyanGFX.hpp>

// ---- Fill in these three lines ----
const char *WIFI_NAME = "your wifi name";
const char *WIFI_PASSWORD = "your wifi password";
const char *POSTCODE = "SW1A";      // just the first half of your postcode
// -----------------------------------
const bool HANDS = false;            // true = start with clock hands
const bool FLIP = false;             // true = turn the picture upside down

const int SCLK_PIN = 3, MOSI_PIN = 10, CS_PIN = 2, DC_PIN = 18, RST_PIN = 21, LIGHT_PIN = 42;
const int TOUCH_SDA_PIN = 8, TOUCH_SCL_PIN = 9, TOUCH_INT_PIN = 11, TOUCH_RST_PIN = 0, CARD_PIN = 40;

// Tells the code how the round screen is wired inside the board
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
    b.pin_sclk = SCLK_PIN;
    b.pin_mosi = MOSI_PIN;
    b.pin_miso = -1;
    b.pin_dc = DC_PIN;
    bus.config(b);
    panel.setBus(&bus);

    auto p = panel.config();
    p.pin_cs = CS_PIN;
    p.pin_rst = RST_PIN;
    p.panel_width = 240;
    p.panel_height = 240;
    p.readable = false;
    p.invert = true;
    p.bus_shared = false;
    panel.config(p);

    auto l = light.config();
    l.pin_bl = LIGHT_PIN;
    l.freq = 12000;
    l.pwm_channel = 7;
    light.config(l);
    panel.setLight(&light);

    auto t = touch.config();
    t.i2c_port = 0;
    t.i2c_addr = 0x15;
    t.pin_sda = TOUCH_SDA_PIN;
    t.pin_scl = TOUCH_SCL_PIN;
    t.pin_int = TOUCH_INT_PIN;
    t.pin_rst = -1;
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

const uint32_t BLACK = 0x000000U, WHITE = 0xFFFFFFU, PALE = 0x9AA7B5U;

RoundDisplay lcd;
LGFX_Sprite pic(&lcd);              // we draw here first, then show it all at once, so nothing flickers

void words(const char *text, int y, const lgfx::IFont *font, uint32_t colour) {
  pic.setFont(font);
  pic.setTextColor(colour);
  pic.setTextDatum(middle_center);
  pic.drawString(text, 120, y);
}

void message(const char *a, const char *b = "", const char *c = "") {
  pic.fillScreen(BLACK);
  words(a, 95, &fonts::FreeSansBold12pt7b, WHITE);
  words(b, 125, &fonts::FreeSans9pt7b, PALE);
  words(c, 148, &fonts::FreeSans9pt7b, PALE);
  pic.pushSprite(0, 0);
}

bool tapped(int &x, int &y) {       // true once for each tap
  static bool wasDown = false;
  int32_t tx, ty;
  bool down = lcd.getTouch(&tx, &ty);
  bool isNew = down && !wasDown;
  wasDown = down;
  if (isNew) { x = tx; y = ty; }
  return isNew;
}

// Fetches a web address and picks out only the parts we asked for. Gives back the web code: 200 means it worked
int fetch(const String &url, JsonDocument &filter, JsonDocument &out, String *since = nullptr) {
  NetworkClientSecure web;
  web.setHandshakeTimeout(8);       // give up after 8 seconds, so the screen can't freeze
  web.setInsecure();                // public data and no passwords are sent, so we skip the certificate check
  HTTPClient http;
  http.setTimeout(8000);
  http.setUserAgent("DST-round-clock/1.0 dhivanstech.co.uk");
  if (!http.begin(web, url)) return -1;
  const char *keep[] = {"Last-Modified"};
  http.collectHeaders(keep, 1);
  if (since && since->length()) http.addHeader("If-Modified-Since", *since);   // only send it if it's new
  int code = http.GET();
  if (code == 200) {
    String body = http.getString();
    if (deserializeJson(out, body, DeserializationOption::Filter(filter))) code = -2;
    else if (since) *since = http.header("Last-Modified");
  }
  http.end();
  return code;
}

float homeLat = 0, homeLon = 0;
bool haveHome = false;

int findHome() {                    // turns the first half of a postcode into a place on the map
  if (const char *comma = strchr(POSTCODE, ',')) {        // a map position, like 54.60,-5.93
    homeLat = atof(POSTCODE);
    homeLon = atof(comma + 1);
    haveHome = true;
    return 200;
  }
  JsonDocument filter, out;
  filter["result"]["latitude"] = true;
  filter["result"]["longitude"] = true;
  String area = POSTCODE;
  area.trim();
  if (area.indexOf(' ') > 0) area = area.substring(0, area.indexOf(' '));
  int code = fetch("https://api.postcodes.io/outcodes/" + area, filter, out);
  if (code != 200 || !out["result"]["latitude"].is<float>()) return code;
  homeLat = out["result"]["latitude"];
  homeLon = out["result"]["longitude"];
  haveHome = true;
  return code;
}

float temp = 0, high = 0, low = 0;
String sky = "";                    // what the weather people call it, like "lightrain"
bool haveWeather = false;
unsigned long nextTry = 0, gotWeather = 0;

void getWeather() {
  static String since;
  nextTry = millis() + 5UL * 60000;                       // if anything goes wrong, try again in 5 minutes
  if (WiFi.status() != WL_CONNECTED) return;
  if (!haveHome && findHome() != 200) return;
  if (!haveHome) return;
  JsonDocument filter, out;
  JsonObject f = filter["properties"]["timeseries"][0]["data"].to<JsonObject>();
  f["instant"]["details"]["air_temperature"] = true;
  f["next_1_hours"]["summary"]["symbol_code"] = true;
  String url = "https://api.met.no/weatherapi/locationforecast/2.0/compact?lat=" + String(homeLat, 2) + "&lon=" + String(homeLon, 2);
  int code = fetch(url, filter, out, &since);
  if (code == 403 || code == 429) nextTry = millis() + 3600000UL;   // asked to slow down: wait an hour
  if (code == 200) {
    JsonArray hours = out["properties"]["timeseries"];
    if (hours.size() < 24) return;
    temp = hours[0]["data"]["instant"]["details"]["air_temperature"];
    sky = hours[0]["data"]["next_1_hours"]["summary"]["symbol_code"] | "";
    high = low = temp;
    for (int i = 1; i < 24; i++) {
      float t = hours[i]["data"]["instant"]["details"]["air_temperature"];
      high = max(high, t);
      low = min(low, t);
    }
    haveWeather = true;
  } else if (code != 304) return;                         // 304 means nothing has changed
  gotWeather = millis();
  nextTry = millis() + (60 + random(10)) * 60000UL;       // then about once an hour
}

const uint32_t SUN = 0xFFC93CU, MOON = 0xE8E4C9U, CLOUD = 0xB8C4D0U, WET = 0x4DA6FFU;

void cloud(int x, int y, uint32_t c) {
  pic.fillCircle(x - 11, y + 3, 8, c);
  pic.fillCircle(x, y - 3, 11, c);
  pic.fillCircle(x + 12, y + 3, 8, c);
  pic.fillRect(x - 11, y + 3, 24, 9, c);
}

void drawSky(int x, int y) {        // a little picture of the weather
  bool night = sky.endsWith("_night");
  bool clear = sky.startsWith("clearsky"), some = sky.startsWith("fair") || sky.startsWith("partly") || sky.indexOf("showers") >= 0;
  if (clear || some) {
    int sx = clear ? x : x + 9, sy = clear ? y : y - 9, r = clear ? 11 : 9;
    if (night) {
      pic.fillCircle(sx, sy, r, MOON);
      pic.fillCircle(sx + 5, sy - 4, r - 1, BLACK);
    } else {
      pic.fillCircle(sx, sy, r, SUN);
      for (int i = 0; i < 8; i++) {
        float a = i * PI / 4;
        pic.drawWideLine(sx + cos(a) * (r + 4), sy + sin(a) * (r + 4), sx + cos(a) * (r + 7), sy + sin(a) * (r + 7), 1, SUN);
      }
    }
  }
  if (clear) return;
  if (sky.startsWith("fog")) {
    for (int i = 0; i < 4; i++) pic.fillRoundRect(x - 16 + (i % 2) * 5, y - 10 + i * 7, 28, 3, 1, PALE);
    return;
  }
  cloud(x, y, CLOUD);
  bool snow = sky.indexOf("snow") >= 0, rain = sky.indexOf("rain") >= 0, sleet = sky.indexOf("sleet") >= 0;
  for (int i = -1; i <= 1; i++) {
    if (snow || (sleet && i == 0)) pic.fillCircle(x + i * 10, y + 19, 2, WHITE);
    else if (rain || sleet) pic.drawWideLine(x + i * 10 + 2, y + 15, x + i * 10 - 2, y + 22, 1, WET);
  }
  if (sky.indexOf("thunder") >= 0) pic.fillTriangle(x + 3, y + 8, x - 5, y + 20, x + 4, y + 18, SUN);
}

void drawWeather(int y) {
  if (!haveWeather || millis() - gotWeather > 3 * 3600000UL) {       // too old to trust
    words("no weather yet", y, &fonts::FreeSans9pt7b, PALE);
    return;
  }
  char t[24];
  drawSky(88, y);
  snprintf(t, sizeof t, "%d", (int)lround(temp));
  pic.setFont(&fonts::FreeSansBold18pt7b);
  pic.setTextColor(WHITE);
  pic.setTextDatum(middle_left);
  int w = pic.drawString(t, 116, y);
  pic.drawCircle(116 + w + 6, y - 10, 3, WHITE);                 // the degree sign
  snprintf(t, sizeof t, "low %d  high %d", (int)lround(low), (int)lround(high));
  words(t, y + 35, &fonts::FreeSans9pt7b, PALE);
}

void hand(float turn, int length, int width, uint32_t c) {
  float a = turn * 2 * PI - PI / 2;
  pic.drawWideLine(120, 120, 120 + cos(a) * length, 120 + sin(a) * length, width, c);
}

void drawClock(const tm &t, bool hands) {
  char s[32];
  pic.fillScreen(BLACK);
  if (hands) {
    drawWeather(152);
    for (int i = 0; i < 60; i++) {
      float a = i * PI / 30;
      int in = i % 5 ? 114 : 104;
      pic.drawWideLine(120 + cos(a) * in, 120 + sin(a) * in, 120 + cos(a) * 117, 120 + sin(a) * 117, i % 5 ? 0.5 : 1.5, i % 5 ? 0x55606BU : 0xFFFFFFU);
    }
    strftime(s, sizeof s, "%a %d", &t);
    words(s, 70, &fonts::FreeSans9pt7b, PALE);
    hand((t.tm_hour % 12 + t.tm_min / 60.0) / 12, 58, 4, WHITE);
    hand((t.tm_min + t.tm_sec / 60.0) / 60, 88, 3, WHITE);
    hand(t.tm_sec / 60.0, 98, 1, SUN);
    pic.fillCircle(120, 120, 6, SUN);
  } else {
    for (int i = 0; i < 60; i++) {                                    // seconds fill a ring of dots
      float a = i * PI / 30 - PI / 2;
      pic.fillCircle(120 + cos(a) * 113, 120 + sin(a) * 113, i <= t.tm_sec ? 3 : 1, i <= t.tm_sec ? SUN : 0x3A434DU);
    }
    strftime(s, sizeof s, "%a %d %b", &t);
    words(s, 52, &fonts::FreeSans12pt7b, PALE);
    strftime(s, sizeof s, "%H:%M", &t);
    words(s, 100, &fonts::DejaVu56, WHITE);
    drawWeather(153);
  }
  pic.pushSprite(0, 0);
}

void setup() {
  Serial.begin(115200);
  pinMode(CARD_PIN, OUTPUT);        // keep the memory card slot quiet
  digitalWrite(CARD_PIN, HIGH);
  pinMode(TOUCH_RST_PIN, OUTPUT);   // restart the touch part, then let go of its pin
  digitalWrite(TOUCH_RST_PIN, LOW);
  delay(5);
  pinMode(TOUCH_RST_PIN, INPUT_PULLUP);
  delay(50);
  lcd.init();
  lcd.setRotation(FLIP ? 2 : 0);
  lcd.setBrightness(160);
  pic.setPsram(true);
  pic.setColorDepth(16);
  pic.createSprite(240, 240);

  message("Joining Wi-Fi", WIFI_NAME);
  WiFi.mode(WIFI_STA);
  WiFi.begin(WIFI_NAME, WIFI_PASSWORD);
  unsigned long began = millis();
  while (WiFi.status() != WL_CONNECTED) {
    delay(250);
    if (millis() - began > 25000) message("Can't join Wi-Fi", "Check name and password", "It must be 2.4 GHz");
  }
  message("Getting the time", "Weather: MET Norway");
  configTzTime("GMT0BST,M3.5.0/1,M10.5.0", "time.cloudflare.com");    // UK time, and the clocks change by themselves
}

void loop() {
  static bool hands = HANDS;
  static int shown = -1;
  int x, y;
  if (tapped(x, y)) {
    hands = !hands;
    shown = -1;
  }
  time_t now = time(nullptr);
  if (now > 1700000000) {                                             // before this, the time isn't set yet
    tm t;
    localtime_r(&now, &t);
    if (t.tm_sec != shown) {
      shown = t.tm_sec;
      drawClock(t, hands);
    }
    if ((long)(millis() - nextTry) >= 0) getWeather();
  }
  delay(20);
}
```

</details>

**It joins your Wi-Fi, then shows the time.** The weather follows a few seconds later. **Tap the screen** to change the clock face.

<details markdown="1">
<summary><strong>What the numbers mean</strong></summary>

The big number is the temperature now, in °C. The low and high are for the next 24 hours. The weather updates about once an hour.

</details>

## 4. Give it a home

1. Cut a round hole **about 33 mm across** in the front of a small box, so the whole screen shows. Tape the board behind it by its edges.
2. **Cut a couple of small holes in the top** to let the heat out.
3. Cut a **big hole at the back** for the USB cable. It lets air in too. Make sure you can still reach the **PWR** button.
4. Paint the box, or cover it in paper you like. Or leave it as a box and call it modern. Keep the board off metal.

The code and your Wi-Fi details stay on the board, so a USB phone charger can run it from now on. **If you unplug it, hold PWR for 3 seconds to start it again.**

## What next?

Want more? Try one of these:

- **Start with clock hands.** In the code, change `HANDS = false` to `HANDS = true`, then click the arrow again.
- **Give the board a new job.** The same board can be a [plane radar](/guides/esp32-plane-radar/) or a [desk buddy that keeps you studying](/guides/esp32-round-desk-buddy/). Nothing to buy: you just put different code on. Want the clock back? Do step 3 again.
- **Want to add parts?** We don't have an add-on for this board yet.

## Get the parts

From us, on Amazon:

- [Round touch screen board, 1.28 inch](https://www.amazon.co.uk/dp/B0HTZKPYMM)
- [USB-C cable, 1 m](https://www.amazon.co.uk/dp/B0DH8D9N9F)

Already have a USB-C cable that carries data? That will do.

<details markdown="1">
<summary>Where the information comes from</summary>

- Weather: [MET Norway](https://api.met.no/), under the [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) licence. We round the numbers and work out the low and high.
- Time: [Cloudflare's time service](https://www.cloudflare.com/time/).
- Turning a postcode into a place: [postcodes.io](https://postcodes.io/). Contains OS data © Crown copyright and database right 2026, Royal Mail data © Royal Mail copyright and database right 2026, NRS data © Crown copyright and database right 2026, and National Statistics data © Crown copyright and database right 2026.
- The board: our own [set-up page](/setup/round-display/).

</details>

## If something isn't right

**The screen stays black.** Hold the **PWR** button for 3 seconds. Then check the three settings in step 2.

**No port to pick.** Hold **PWR** first. Then try another cable, because some only charge.

**The upload fails.** Find the two tiny buttons on the back: **RST** and **BOOT**, which may be marked **IO0**. Hold **BOOT**, press and let go of **RST**, then let go of **BOOT**. Upload again, and press **RST** when it's done.

**It's upside down.** In the code, change `FLIP = false` to `FLIP = true` and click the arrow again.

**It says "Can't join Wi-Fi".** Check the name and password in the code. Capital letters matter. It can't use 5 GHz Wi-Fi.

**It stays on "Getting the time".** Your Wi-Fi is working but the internet may not be. Wait a minute, then unplug it and start it again.

**It says "no weather yet".** Check the postcode in the code. If it's right, wait. It tries again every 5 minutes.
