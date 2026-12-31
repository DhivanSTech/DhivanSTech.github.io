---
layout: post
title: "Make a Round Desk Buddy That Keeps You Studying"
description: "A little round desk buddy that times your study, cheers you on and nags you to have a drink. Tap his face when you've had it. No wires, no soldering."
date: 2026-12-30
permalink: /guides/esp32-round-desk-buddy/
project:          # its card on /go/youtube/; words are what people might search for
  name: "Round desk buddy"
  line: "The desk buddy on a round touch screen."
  picture: /assets/images/esp32-round-desk-buddy.gif
  words: "robot, face, eyes, yellow eyes, friend, companion, pomodoro, timer, homework, revision, exam, school, water, reminder, touch"
guide_topic: "ESP32 and screens"
categories: [guides]
tags: [esp32, round-display, study, desk]
videos: []        # its YouTube videos, once public (see esp32-desk-buddy)
products:
  - B0HTZKPYMM
  - B0DH8D9N9F
---

A little yellow-eyed buddy who **sits on your desk while you study**. He keeps you company for 25 minutes, cheers you on halfway, then nags you to **have a drink and take a break**. Tap his face when you've had it. Gently. It's his face.

<img src="/assets/images/esp32-round-desk-buddy.gif" alt="Two big yellow eyes on a round screen. They look around, say keep going, turn blue to say drink up, then green for a break" width="400" height="400" style="width:100%;max-width:400px;height:auto">

*This is what the code draws, run on a computer.*

**Like wiring things up?** There's a [small one with 4 push-on wires](/guides/esp32-desk-buddy/){% include live-price.html asins="B0DJPZHZ1X,B0F2ZGGHVG" before=", about " after=", plus wires and a cable" %}. This one is easier{% include live-price.html asins="B0HTZKPYMM" before=", and about " after=", plus a cable if you need one" %}.

*Prices come from Amazon and they change. The one at the checkout is the real one, and delivery may be extra.*

## What you need

| | How many | What it is |
|---|---|---|
| [Round touch screen board, 1.28 inch](/shop/dst-esp32-s3-round-touch-display-board-1-28-inch-240x240-ips-lcd-gc9a01-n16r8/) | 1 | A small computer with a round colour touch screen built in |
| [USB-C cable, 1 m](/shop/usb-c-cable-android-charging-fast-charger-durable/) | 1 | To plug it into your computer. The other end is the ordinary USB plug |

You also need a **computer**, a small cardboard box, tape and scissors. No soldering, no Wi-Fi, and about 45 minutes.

[Get the parts](#get-the-parts)

{% include build-video.html %}

## 1. Switch the board on

1. Plug it into your computer with the USB cable.
2. **Hold the middle button on the edge for 3 seconds.** It's marked **PWR** in this picture. Turn it over: this is the back.

<img src="/assets/images/esp32-round-desk-buddy-start.jpg" alt="The back of the board, with an arrow to the PWR button in the middle of the left edge" width="1000" height="1000" style="width:100%;max-width:440px;height:auto">

**The screen turns on, and your computer finds the board.** Whatever is on the screen, your buddy replaces it in step 3. Only a flashing red light? It's still off, so hold **PWR** a bit longer.

## 2. Set up your computer

**Open this page on your computer,** so you can copy the code later.

1. **Install the free [Arduino IDE](https://www.arduino.cc/en/software)** on your computer and open it. It's the app that sends code to the board.
2. **Add the board:** open **Tools > Board > Boards Manager**, search for **esp32**, and install the one by **Espressif**. It's a big download, so give it a few minutes.
3. **Add one helper:** open **Tools > Manage Libraries**. Search for **LovyanGFX** and install it.
4. **Pick your board:** under **Tools > Board > esp32**, choose **ESP32S3 Dev Module**.
5. **Pick the port:** under **Tools > Port**, choose the one that appeared when you switched the board on.
6. **Change three lines in the Tools menu.** Leave everything else alone.

<img src="/assets/images/esp32-round-desk-buddy-menu.svg" alt="Drawing of the Tools menu. USB CDC On Boot is Enabled, Flash Size is 16MB and PSRAM is OPI PSRAM" width="520" height="330" style="width:100%;max-width:480px;height:auto">

*Our drawing of the menu, not a screenshot. Yours has more lines.*

## 3. Put the code on

1. **Delete what's in the window** and paste in the code below.
2. Click the **arrow** at the top left. Wait for **Done uploading**. Red error text means the code isn't on the board yet.

<details markdown="1">
<summary><strong>Show the code to copy</strong></summary>

```cpp
#include <Arduino.h>
#define LGFX_USE_V1
#include <LovyanGFX.hpp>

// ---- Change these if you like ----
const int FOCUS_MINUTES = 25, BREAK_MINUTES = 5;
const uint32_t EYE_COLOUR = 0xFFC93CU;   // try 0xFF8AD8U for pink or 0xFFFFFFU for white
const bool FLIP = false;                 // true = turn the picture upside down
// ----------------------------------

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

const uint32_t BLACK = 0x000000U, WHITE = 0xFFFFFFU, FAINT = 0x26303AU, WATER = 0x3D9BFFU, REST = 0x6BE675U, CROSS = 0xFF5A4AU;

RoundDisplay lcd;
LGFX_Sprite pic(&lcd);              // we draw here first, then show it all at once, so nothing flickers

// How the eyes look. Each number slides smoothly to its new value
struct Look { float x, y, open, happy, angry; };
const Look AHEAD = {0, 0, 1, 0, 0}, HAPPY = {0, 0, 1, 1, 0}, WIDE = {0, 0, 1.15, 0, 0}, GRUMPY = {0, 3, 0.9, 0, 1};
const Look WORKING[] = {AHEAD, {-20, 0, 1, 0, 0}, {20, 0, 1, 0, 0}, {-14, -12, 1, 0, 0}, {14, -12, 1, 0, 0}};
const Look RESTING[] = {HAPPY, {0, 4, 0.4, 0, 0}, {-16, 0, 0.7, 0, 0}, {16, 0, 0.7, 0, 0}};
Look now = {0, 0, 0, 0, 0}, want = AHEAD;
float line = 120;                   // how far down the eyes sit
unsigned long nextLook = 0, nextBlink = 3000;

bool working = true, halfway = false, thirsty = false;
unsigned long phaseStart = 0, sayUntil = 0;
const char *say1 = "", *say2 = "";

void say(const char *a, const char *b, Look look, int seconds) {
  say1 = a;
  say2 = b;
  want = look;
  sayUntil = millis() + seconds * 1000UL;
  nextLook = sayUntil;
}

bool tapped() {                     // true once for each tap, anywhere on the screen
  static bool wasDown = false;
  static unsigned long lastTap = 0;
  int32_t x, y;
  bool down = lcd.getTouch(&x, &y);
  bool isNew = down && !wasDown && millis() - lastTap > 300;
  wasDown = down;
  if (isNew) lastTap = millis();
  return isNew;
}

float slide(float from, float to) { return from + (to - from) * 0.3; }

// side is -1 for the left eye and 1 for the right eye
void drawEye(int side, uint32_t colour) {
  const int wide = 54, tall = 72;
  int h = max(5, (int)(tall * now.open)), middle = 120 + side * 38 + now.x;
  int x = middle - wide / 2, y = line + now.y - h / 2;
  pic.fillRoundRect(x, y, wide, h, min(wide, h) / 3, colour);
  int cheek = wide * 0.75;                 // a black circle from below makes a smiling eye
  if (now.happy > 0.05) pic.fillCircle(middle, y + h * (1 - now.happy * 0.55) + cheek, cheek, BLACK);
  int lid = tall * 0.45 * now.angry;      // slopes down towards the nose
  if (lid > 0) pic.fillTriangle(x - 1, y - 1, x + wide, y - 1, side < 0 ? x + wide : x - 1, y + lid, BLACK);
}

void words(const char *text, int y, uint32_t colour) {
  pic.setFont(&fonts::FreeSansBold18pt7b);
  pic.setTextColor(colour);
  pic.setTextDatum(middle_center);
  pic.drawString(text, 120, y);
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
  lcd.setBrightness(160);
  pic.setPsram(true);
  pic.setColorDepth(16);
  pic.createSprite(240, 240);
  lcd.setRotation(FLIP ? 2 : 0);
  randomSeed(esp_random());
  phaseStart = millis();
  say("LET'S", "GO!", HAPPY, 5);
}

void loop() {
  unsigned long t = millis();
  unsigned long length = (working ? FOCUS_MINUTES : BREAK_MINUTES) * 60000UL, gone = t - phaseStart;

  if (gone >= length) {             // swap between working and a break
    working = !working;
    phaseStart = t;
    gone = 0;
    length = (working ? FOCUS_MINUTES : BREAK_MINUTES) * 60000UL;
    halfway = false;
    if (working && thirsty) say("SO", "THIRSTY", GRUMPY, 8);        // you never had that drink
    else if (working) say("BACK", "TO IT", AHEAD, 8);
    thirsty = !working;
  }
  if (working && !halfway && gone >= length / 2) {
    halfway = true;
    say("KEEP", "GOING", HAPPY, 8);
  }
  if (tapped()) {
    if (thirsty) say("NICE", "ONE!", HAPPY, 6);
    else say("HI", "THERE", HAPPY, 2);
    thirsty = false;
  }

  bool talking = (long)(t - sayUntil) < 0;
  char clock[8] = "";
  const char *a = "", *b = "";
  uint32_t colour = working ? EYE_COLOUR : REST;
  if (talking) {
    a = say1;
    b = say2;
    if (want.angry > 0) colour = CROSS;
  } else if (thirsty) {
    a = "DRINK";
    b = "UP!";
    want = WIDE;
    colour = WATER;
  } else if (!working) {
    int secs = (length - gone) / 1000;
    snprintf(clock, sizeof clock, "%d:%02d", secs / 60, secs % 60);
    a = "BREAK";
    b = clock;
  }
  if (!talking && !thirsty && (long)(t - nextLook) >= 0) {
    want = working ? WORKING[random(5)] : RESTING[random(4)];
    nextLook = t + random(1500, 4000);
  }
  bool blinking = (long)(t - nextBlink) > 0;
  if ((long)(t - nextBlink) > 150) nextBlink = t + random(2000, 6000);

  now.x = slide(now.x, want.x);
  now.y = slide(now.y, want.y);
  now.open = slide(now.open, blinking ? 0 : want.open);
  now.happy = slide(now.happy, want.happy);
  now.angry = slide(now.angry, want.angry);
  line = slide(line, a[0] ? 86 : 120);

  pic.fillScreen(BLACK);
  drawEye(-1, colour);
  drawEye(1, colour);
  pic.fillArc(120, 120, 118, 111, 0, 360, FAINT);                  // the ring shows how much time is left
  float left = 360.0 * (length - gone) / length;
  if (left > 1) pic.fillArc(120, 120, 118, 111, 270 - left, 270, colour);
  if (a[0]) {
    words(a, 152, WHITE);
    words(b, 186, WHITE);
  }
  pic.pushSprite(0, 0);
  delay(10);
}
```

</details>

**He says LET'S GO! and your study time starts.** The ring round his face shrinks as the time runs out. After 25 minutes his yellow eyes turn blue and he says DRINK UP!

**Tap his face when you've had your drink.** His eyes turn green and he counts down the rest of your 5 minute break, then calls you back. Ignore him for the whole break and he sulks. Yes, he has feelings now.

**Want different times?** They're on the first line of settings, near the top of the code. Set both to `1` to see him go through it all in two minutes.

## 4. Give him a body

1. Cut a round hole **about 33 mm across** in the front of your box, so the whole screen shows. Tape the board behind it by its edges.
2. **Cut a couple of small holes in the top** to let the heat out.
3. Cut a **big hole at the back** for the USB cable. It lets air in too. Make sure you can still reach the **PWR** button.
4. Draw him a mouth. Moustache optional. Keep the board off metal.

The code stays on the board, so a USB phone charger can run him from now on. **Plug him in and hold PWR for 3 seconds to start studying. Unplug him when you're done.**

## What next?

You can stop there. When you want more:

- **Change his eyes.** In the code, `EYE_COLOUR` has a pink and a white to try.
- **Change what he says.** It's all in the code, inside "speech marks". Change `"NICE", "ONE!"` to whatever would make you laugh. Keep each word to 7 letters.
- **Want to add parts?** We don't have an add-on for this board yet. The [small one](/guides/esp32-desk-buddy/) can have a button and a second screen.

## Get the parts

From us, on Amazon:

- [Round touch screen board, 1.28 inch](https://www.amazon.co.uk/dp/B0HTZKPYMM)
- [USB-C cable, 1 m](https://www.amazon.co.uk/dp/B0DH8D9N9F)

Already have a USB-C cable that carries data? That will do.

<details markdown="1">
<summary>Where these facts come from</summary>

- The board: our own [set-up page](/setup/round-display/).

</details>

## If something isn't right

**The screen stays black.** Hold the **PWR** button for 3 seconds. Then check the three settings in step 2.

**No port to pick.** Hold **PWR** first. Then try another cable, because some only charge.

**The upload fails.** Find the two tiny buttons on the back: **RST** and **BOOT**, which may be marked **IO0**. Hold **BOOT**, press and let go of **RST**, then let go of **BOOT**. Upload again, and press **RST** when it's done.

**He's upside down.** In the code, change `FLIP = false` to `FLIP = true` and click the arrow again.

**He doesn't notice a tap.** Check nothing is covering the screen, then unplug him and start him again.
