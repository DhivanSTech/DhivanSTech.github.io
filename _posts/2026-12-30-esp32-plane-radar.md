---
layout: post
title: "Make a Desk Radar That Tells You What's Flying Nearby"
description: "A little round radar for your desk that tells you which planes are flying near your home. One board, no wires, no sign-ups. Code to copy and paste."
date: 2026-12-30
permalink: /guides/esp32-plane-radar/
project:          # its card on /go/youtube/; words are what people might search for
  name: "Plane radar"
  line: "Shows the planes flying near your home."
  picture: /assets/images/esp32-plane-radar.gif
  words: "aeroplane, airplane, aircraft, flight, flights, flight tracker, airport, sky, helicopter, jet"
guide_topic: "ESP32 and screens"
categories: [guides]
tags: [esp32, round-display, planes, radar]
videos: []        # its YouTube videos, once public (see esp32-desk-buddy)
products:
  - B0HTZKPYMM
  - B0DH8D9N9F
---

Hear a plane? Look down and **see which one it is, how high and how far away**. A little round radar for your desk, showing **the real planes flying near your home**.

<img src="/assets/images/esp32-plane-radar.gif" alt="A round green radar with small planes moving across it and one plane's details in a box" width="400" height="400" style="width:100%;max-width:400px;height:auto">

*Shown bigger than real life: the real screen is about 33 mm across. This is what the code draws, with made-up planes.*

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

<img src="/assets/images/esp32-plane-radar-start.jpg" alt="The back of the board, with an arrow to the PWR button in the middle of the left edge" width="1000" height="1000" style="width:100%;max-width:440px;height:auto">

**The screen turns on, and your computer finds the board.** Whatever is on the screen, your radar replaces it in step 3. Only a flashing red light? It's still off, so hold **PWR** a bit longer.

## 2. Set up your computer

**Open this page on your computer,** so you can copy the code later.

1. **Install the free [Arduino IDE](https://www.arduino.cc/en/software)** on your computer and open it. It's the app that sends code to the board.
2. **Add the board:** open **Tools > Board > Boards Manager**, search for **esp32**, and install the one by **Espressif**. It's a big download, so give it a few minutes.
3. **Add two helpers:** open **Tools > Manage Libraries**. Search for **LovyanGFX** and install it. Then do the same for **ArduinoJson**.
4. **Pick your board:** under **Tools > Board > esp32**, choose **ESP32S3 Dev Module**.
5. **Pick the port:** under **Tools > Port**, choose the one that appeared when you switched the board on.
6. **Change three lines in the Tools menu.** Leave everything else alone.

<img src="/assets/images/esp32-plane-radar-menu.svg" alt="Drawing of the Tools menu. USB CDC On Boot is Enabled, Flash Size is 16MB and PSRAM is OPI PSRAM" width="520" height="330" style="width:100%;max-width:480px;height:auto">

*Our drawing of the menu, not a screenshot. Yours has more lines.*

## 3. Put the code on

1. **Delete what's in the window** and paste in the code below.
2. Near the top, type in your **Wi-Fi name**, your **Wi-Fi password** and the **first half of your postcode**, like `SW1A`. Keep the quote marks.
3. Click the **arrow** at the top left. Wait for **Done uploading**. Red error text means the code isn't on the board yet.

In Northern Ireland or outside the UK, type your map position instead of a postcode, like `54.60,-5.93`. To find it, open Google Maps on a computer and right-click your area. The two numbers at the top are your map position.

<details markdown="1">
<summary><strong>Show the code to copy</strong></summary>

```cpp
#include <Arduino.h>
#include <WiFi.h>
#include <HTTPClient.h>
#include <NetworkClientSecure.h>
#include <ArduinoJson.h>
#define LGFX_USE_V1
#include <LovyanGFX.hpp>

// ---- Fill in these three lines ----
const char *WIFI_NAME = "your wifi name";
const char *WIFI_PASSWORD = "your wifi password";
const char *POSTCODE = "SW1A";      // just the first half of your postcode
// -----------------------------------
const float RANGE_MILES = 25;        // how far the edge of the screen is
const bool FLIP = false;             // true = turn the picture upside down

struct Plane {
  char name[10], type[6];
  float x, y;                       // miles east and north of you when we last heard
  float vx, vy;                     // miles moved each second
  float heading;
  int feet, mph;
};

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
int fetch(const String &url, JsonDocument &filter, JsonDocument &out) {
  NetworkClientSecure web;
  web.setHandshakeTimeout(8);       // give up after 8 seconds, so the screen can't freeze
  web.setInsecure();                // public data and no passwords are sent, so we skip the certificate check
  HTTPClient http;
  http.setTimeout(8000);
  http.setUserAgent("DST-plane-radar/1.0 dhivanstech.co.uk");
  if (!http.begin(web, url)) return -1;
  int code = http.GET();
  if (code == 200) {
    String body = http.getString();
    if (deserializeJson(out, body, DeserializationOption::Filter(filter))) code = -2;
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

const int MOST = 200;
Plane planes[MOST];
int count = 0;
char picked[10] = "";               // the plane you tapped
unsigned long gotPlanes = 0, nextTry = 0;
bool havePlanes = false;
const char *trouble = "";

const float MILES = 1.15078;        // miles in a sea mile, which is what planes use
const unsigned long EVERY = 200000; // ask every 200 seconds. The free feed allows 500 asks a day

void getPlanes() {
  nextTry = millis() + EVERY;
  if (WiFi.status() != WL_CONNECTED) { trouble = "no Wi-Fi"; nextTry = millis() + 5000; return; }
  if (!haveHome) {
    int code = findHome();
    if (!haveHome) { trouble = code == 404 ? "check postcode" : "no internet"; return; }
  }
  JsonDocument filter, out;
  JsonObject f = filter["ac"][0].to<JsonObject>();
  for (const char *k : {"flight", "r", "t", "alt_baro", "gs", "track", "dst", "dir"}) f[k] = true;
  // look a bit further than the screen shows, so new planes can fly in between asks
  String url = "https://api.adsb.lol/v2/point/" + String(homeLat, 2) + "/" + String(homeLon, 2) + "/" + String((int)ceil((RANGE_MILES + 20) / MILES));
  int code = fetch(url, filter, out);
  if (code != 200) {
    if (code == 429) nextTry = millis() + 3600000UL;                  // asked too often: wait an hour
    trouble = code == 429 ? "feed is resting" : "no plane data";
    return;
  }
  trouble = "";
  count = 0;
  for (JsonObject a : out["ac"].as<JsonArray>()) {
    if (count >= MOST) break;
    if (!a["alt_baro"].is<int>() || !a["dst"].is<float>()) continue;  // on the ground, or we don't know where
    Plane &p = planes[count++];
    const char *name = a["flight"] | "";
    if (!name[0] || name[0] == ' ' || name[0] == '@') name = a["r"] | "?";
    strlcpy(p.name, name, sizeof p.name);
    for (int i = strlen(p.name) - 1; i >= 0 && p.name[i] == ' '; i--) p.name[i] = 0;
    strlcpy(p.type, a["t"] | "", sizeof p.type);
    float far = a["dst"].as<float>() * MILES, way = radians(a["dir"] | 0.0f), speed = (a["gs"] | 0.0f) * MILES;
    p.heading = radians(a["track"] | 0.0f);
    p.x = far * sin(way);
    p.y = far * cos(way);
    p.vx = speed / 3600 * sin(p.heading);
    p.vy = speed / 3600 * cos(p.heading);
    p.feet = a["alt_baro"];
    p.mph = speed;
  }
  gotPlanes = millis();
  havePlanes = true;
}

const uint32_t GREEN = 0x35E07AU, DIM = 0x14522EU, GOLD = 0xFFC93CU;

// Where a plane should be by now, on the screen
void place(const Plane &p, float &sx, float &sy, float &far) {
  float s = (millis() - gotPlanes) / 1000.0;
  float x = p.x + p.vx * s, y = p.y + p.vy * s;
  far = sqrt(x * x + y * y);
  sx = 120 + x / RANGE_MILES * 116;
  sy = 120 - y / RANGE_MILES * 116;
}

void drawRadar() {
  char s[40];
  pic.fillScreen(BLACK);
  float sweep = (millis() % 6000) / 6000.0 * 2 * PI;                  // the turning line is just for looks
  for (int i = 0; i < 24; i++) {
    float a = sweep - i * 0.025;
    pic.drawLine(120, 120, 120 + sin(a) * 116, 120 - cos(a) * 116, (uint32_t)((95 - i * 4) << 8 | (47 - i * 2)));
  }
  for (int r = 1; r <= 3; r++) pic.drawCircle(120, 120, r * 116 / 3, DIM);
  pic.drawFastHLine(4, 120, 232, DIM);
  pic.drawFastVLine(120, 4, 232, DIM);
  words("N", 12, &fonts::FreeSansBold9pt7b, GREEN);
  pic.fillCircle(120, 120, 3, WHITE);

  int best = -1;
  float nearest = 1e9, sx, sy, far;
  for (int i = 0; i < count; i++) {                                   // show the one you picked, or the nearest
    place(planes[i], sx, sy, far);
    if (far > RANGE_MILES) continue;
    if (picked[0] && !strcmp(picked, planes[i].name)) { best = i; break; }
    if (far < nearest) { nearest = far; best = i; }
  }
  for (int i = 0; i < count; i++) {
    place(planes[i], sx, sy, far);
    if (far > RANGE_MILES) continue;
    float h = planes[i].heading, c = cos(h), n = sin(h);
    uint32_t col = i == best ? GOLD : GREEN;
    pic.fillTriangle(sx + n * 9, sy - c * 9, sx - n * 6 + c * 5, sy + c * 6 + n * 5, sx - n * 6 - c * 5, sy + c * 6 - n * 5, col);
  }
  if (best >= 0) {
    const Plane &p = planes[best];
    place(p, sx, sy, far);
    int top = sy > 140 ? 26 : 170;                                    // keep the box off the plane it's about
    pic.fillRoundRect(42, top, 156, 44, 8, BLACK);
    pic.drawRoundRect(42, top, 156, 44, 8, DIM);
    snprintf(s, sizeof s, "%s %s", p.name, p.type);
    words(s, top + 12, &fonts::FreeSansBold9pt7b, GOLD);
    snprintf(s, sizeof s, "%d ft  %.0f miles", p.feet, far);
    words(s, top + 31, &fonts::FreeSans9pt7b, WHITE);
  } else if (havePlanes && !trouble[0]) words("no planes nearby", 190, &fonts::FreeSans9pt7b, PALE);
  if (trouble[0]) words(trouble, 145, &fonts::FreeSans9pt7b, GOLD);
  pic.pushSprite(0, 0);
}

void pick(int x, int y) {           // choose the plane nearest your finger, or none
  float best = 30, sx, sy, far;
  picked[0] = 0;
  for (int i = 0; i < count; i++) {
    place(planes[i], sx, sy, far);
    float d = hypot(sx - x, sy - y);
    if (far <= RANGE_MILES && d < best) { best = d; strlcpy(picked, planes[i].name, sizeof picked); }
  }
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
  message("Looking for planes", "Data from adsb.lol", "ODbL licence");
}

void loop() {
  int x, y;
  if ((long)(millis() - nextTry) >= 0) getPlanes();
  if (tapped(x, y)) pick(x, y);
  if (havePlanes && millis() - gotPlanes > 900000UL) count = 0;       // 15 minutes old: too old to show
  if (havePlanes || trouble[0]) drawRadar();
  delay(30);
}
```

</details>

**It joins your Wi-Fi, then the planes appear.** You're the white dot in the middle, as you always suspected, and north is at the top. The nearest plane is gold, with its details in the box. **Tap another plane** to see that one instead.

**Just for fun.** Some planes don't appear, and positions can be wrong. Never use it for flying.

<details markdown="1">
<summary><strong>What the letters and numbers mean</strong></summary>

- **The first word is the call sign,** the plane's name on the radio. It may not match the flight number on a ticket.
- **The letters after it are the kind of plane.** A20N is an Airbus A320neo, and AT76 is an ATR 72.
- **The edge of the screen is 25 miles away.**
- Positions refresh about every 3 minutes. The board guesses the movement in between.

</details>

## 4. Give it a home

1. Cut a round hole **about 33 mm across** in the front of a small box, so the whole screen shows. Tape the board behind it by its edges.
2. **Cut a couple of small holes in the top** to let the heat out.
3. Cut a **big hole at the back** for the USB cable. It lets air in too. Make sure you can still reach the **PWR** button.
4. Draw some dials and buttons on it, like a control tower. Serious voice optional. Keep the board off metal.

The code and your Wi-Fi details stay on the board, so a USB phone charger can run it from now on. **If you unplug it, hold PWR for 3 seconds to start it again.**

## What next?

Want more? Try one of these:

- **Look closer.** In the code, change `RANGE_MILES = 25` to `10` for just the planes near you, then click the arrow again. Good for finding out who woke you up.
- **Give the board a new job.** The same board can be a [clock that tells you the weather](/guides/esp32-round-weather-clock/) or a [desk buddy that keeps you studying](/guides/esp32-round-desk-buddy/). Nothing to buy: you just put different code on. Want the radar back? Do step 3 again.
- **Want to add parts?** We don't have an add-on for this board yet.

## Get the parts

From us, on Amazon:

- [Round touch screen board, 1.28 inch](https://www.amazon.co.uk/dp/B0HTZKPYMM)
- [USB-C cable, 1 m](https://www.amazon.co.uk/dp/B0DH8D9N9F)

Already have a USB-C cable that carries data? That will do.

<details markdown="1">
<summary>Where the information comes from</summary>

- Planes: contains information from [adsb.lol](https://www.adsb.lol/), which is made available under the [Open Database Licence (ODbL)](https://opendatacommons.org/licenses/odbl/1-0/).
- Turning a postcode into a place: [postcodes.io](https://postcodes.io/). Contains OS data © Crown copyright and database right 2026, Royal Mail data © Royal Mail copyright and database right 2026, NRS data © Crown copyright and database right 2026, and National Statistics data © Crown copyright and database right 2026.
- The board: our own [set-up page](/setup/round-display/).

</details>

## If something isn't right

**The screen stays black.** Hold the **PWR** button for 3 seconds. Then check the three settings in step 2.

**No port to pick.** Hold **PWR** first. Then try another cable, because some only charge.

**The upload fails.** Find the two tiny buttons on the back: **RST** and **BOOT**, which may be marked **IO0**. Hold **BOOT**, press and let go of **RST**, then let go of **BOOT**. Upload again, and press **RST** when it's done.

**It's upside down.** In the code, change `FLIP = false` to `FLIP = true` and click the arrow again.

**It says "Can't join Wi-Fi".** Check the name and password in the code. Capital letters matter. It can't use 5 GHz Wi-Fi.

**It says "no planes nearby".** That may be true, especially at night. Try again in the day.

**It says "check postcode".** Type just the first half, like `SW1A`.

**It says "no plane data" or "feed is resting".** Wait. It tries again by itself. The planes come from a free service run by volunteers, and one day it may need a sign-up.
