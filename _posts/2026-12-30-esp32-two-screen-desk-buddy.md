---
layout: post
title: "Upgrade Your Desk Buddy So You Don't Miss a Break (ESP32)"
description: "Give your desk buddy a bigger face, so he's harder to ignore when it's break time. Push-on wires, a breadboard and code to copy and paste."
date: 2026-12-30
permalink: /guides/esp32-two-screen-desk-buddy/
project:          # its card on /go/youtube/; words are what people might search for
  name: "Two-screen desk buddy"
  line: "A bigger face, with a screen for each eye."
  picture: /assets/images/esp32-two-screen-desk-buddy.gif
  words: "robot, face, eyes, blue eyes, friend, companion, pomodoro, timer, homework, revision, exam, school, water, reminder, dual"
guide_topic: "ESP32 and screens"
categories: [guides]
tags: [esp32, oled, study, desk]
videos: []        # its YouTube videos, once public (see esp32-desk-buddy)
products:
  - B0F2ZGGHVG
  - B0DLYTCS3J
---

A bigger face for your [desk buddy](/guides/esp32-desk-buddy/), so he's **harder to ignore when it's time for a break and a drink**. Each eye gets its own screen and is twice as wide. Good luck ignoring that.

<img src="/assets/images/esp32-two-screen-desk-buddy.gif" alt="Two screens side by side, one big blue eye on each, saying keep going and drink up" width="1076" height="272" style="width:100%;max-width:640px;height:auto">

*Shown much bigger than real life. This is what the code draws, run on a computer.*

## What you need

Your finished [desk buddy](/guides/esp32-desk-buddy/), plus these.{% include live-price.html asins="B0F2ZGGHVG,B0DLYTCS3J" before=" Ours come to about " after=", plus wires." %} Prices come from Amazon and they change. The one at the checkout is the real one, and delivery may be extra.

| | How many | What it is |
|---|---|---|
| [Small screen, 0.96 inch, blue](/shop/oled-display-module-096-inch-128x64-lcd-ssd1306-i2c-iic-spi-serial-interface-yel/) | 1 | 128 x 64 dots that light up blue |
| [Breadboard, half size](/shop/breadboard-solderless-circuit-board-large-and-small-sizes-for-electronics-projec/) | 1 | A board of holes that joins wires together |
| [Jumper wires, male to female](https://www.amazon.co.uk/s?k=male+to+female+jumper+wires) | 6, or 7 with the done button | Wires with a pin at one end and a socket at the other, no tools |

[Get the parts](#get-the-parts)

{% include build-video.html %}

## 1. Move the wires

The board has only one 3V3 pin, and two screens need it. The breadboard shares it out. Every hole along its **+** row is joined together, and so is every hole along its **−** row. You only use those two rows, along one edge.

1. **Unplug the USB cable.**
2. The screen you already have is **Screen 1**. Take its VCC and GND wires off, at both ends. Leave SCL and SDA where they are. The two loose wires become Screen 2's SCL and SDA.
3. Match this picture. Use male to female wires for the breadboard: the pin end goes in the breadboard. The orange wires go in the **+** row. The grey ones go past it, into the **−** row.

<img src="/assets/images/esp32-two-screen-desk-buddy-30.svg" alt="Screen 1: SCL to D22, SDA to D21, GND to the breadboard − row, VCC to the breadboard + row. Screen 2: SDA to D26, SCL to D27, GND to the breadboard − row, VCC to the breadboard + row. Breadboard (edge rows): + row to 3V3, − row to GND" width="520" height="638" style="width:100%;max-width:460px;height:auto">



**Check these before you plug in:**

- **Each VCC goes to the + row, and each GND to the − row.** Swapped, they can damage a screen.
- **The + row goes to 3V3, never VIN.**

**Got the done button?** Leave its SW and + wires. Move its GND to the **−** row with a male to female wire.

<details markdown="1">
<summary><strong>Which wire goes where</strong></summary>

| Screen 1 | Goes to |
|---|---|
| SCL | **D22** |
| SDA | **D21** |
| GND | breadboard − row |
| VCC | breadboard + row |

&nbsp;

| Screen 2 | Goes to |
|---|---|
| SDA | **D26** |
| SCL | **D27** |
| GND | breadboard − row |
| VCC | breadboard + row |

&nbsp;

| Breadboard (edge rows) | Goes to |
|---|---|
| + row | **3V3** |
| − row | **GND** |

</details>

## 2. Change one number in the code

Plug the cable back in and open the code you put on before. Change `SCREENS = 1` to `SCREENS = 2` and click the **arrow**.

<details markdown="1">
<summary><strong>Lost it? Show the code to copy</strong></summary>

```cpp
#include <Arduino.h>
#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

// ---- Change these if you like ----
const int FOCUS_MINUTES = 25, BREAK_MINUTES = 5;
const bool FLIP = false;      // true = turn the picture upside down
const int DONE_BUTTON = 0;    // change to 1 once you've added the done button
const int SCREENS = 2;        // change to 2 for one big eye on each screen
const bool SWAP = false;      // true = swap the two eyes over, with 2 screens
// ----------------------------------

const int SDA_PIN = 21;
const int SCL_PIN = 22;
const int SDA2_PIN = 26;         // only used with 2 screens
const int SCL2_PIN = 27;
const int DONE_PIN = 14;         // only used with the done button
const int POWER_PIN = 13;        // this pin powers the button

Adafruit_SSD1306 first(128, 64, &Wire, -1);
Adafruit_SSD1306 second(128, 64, &Wire1, -1);

// How the eyes look. Each number slides smoothly to its new value
struct Look { float x, y, open, happy, angry; };
const Look AHEAD = {0, 0, 1, 0, 0}, HAPPY = {0, 0, 1, 1, 0}, WIDE = {0, 0, 1.2, 0, 0}, GRUMPY = {0, 2, 0.9, 0, 1};
const Look WORKING[] = {AHEAD, {-16, 0, 1, 0, 0}, {16, 0, 1, 0, 0}, {-10, -6, 1, 0, 0}, {10, -6, 1, 0, 0}};
const Look RESTING[] = {HAPPY, {0, 2, 0.4, 0, 0}, {-12, 0, 0.7, 0, 0}, {12, 0, 0.7, 0, 0}};
Look now = {0, 0, 0, 0, 0}, want = AHEAD;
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

bool donePressed() {                       // any change counts, so a flick switch works too
  static int was = -1;
  static unsigned long changed = 0;
  if (!DONE_BUTTON) return false;
  int is = digitalRead(DONE_PIN);
  if (was < 0) was = is;
  if (is == was || millis() - changed < 50) return false;
  was = is;
  changed = millis();
  return true;
}

float slide(float from, float to) { return from + (to - from) * 0.3; }

// side is -1 for the left eye and 1 for the right eye
void drawEye(Adafruit_SSD1306 &s, int middle, int wide, int tall, int line, int side) {
  int h = max(3, (int)(tall * now.open));
  int x = middle + now.x - wide / 2;
  int y = line + now.y - h / 2;
  s.fillRoundRect(x, y, wide, h, min(wide, h) / 4, SSD1306_WHITE);
  int cheek = wide * 0.75;                 // a black circle from below makes a smiling eye
  if (now.happy > 0.05) s.fillCircle(middle + now.x, y + h * (1 - now.happy * 0.55) + cheek, cheek, SSD1306_BLACK);
  int lid = tall * 0.45 * now.angry;       // slopes down towards the nose
  if (lid > 0) s.fillTriangle(x - 1, y - 1, x + wide, y - 1, side < 0 ? x + wide : x - 1, y + lid, SSD1306_BLACK);
}

void words(Adafruit_SSD1306 &s, const char *text) {
  s.fillRect(0, 48, 128, 16, SSD1306_BLACK);
  s.setTextSize(2);
  s.setTextColor(SSD1306_WHITE);
  s.setCursor(65 - (int)strlen(text) * 6, 49);
  s.print(text);
}

void start(Adafruit_SSD1306 &s, TwoWire &wires, const char *name) {
  while (true) {
    for (int address : {0x3C, 0x3D}) {     // most screens answer at 0x3C, a few at 0x3D
      wires.beginTransmission(address);
      if (wires.endTransmission() == 0 && s.begin(SSD1306_SWITCHCAPVCC, address, true, false)) {
        s.setRotation(FLIP ? 2 : 0);
        return;
      }
    }
    Serial.printf("%s screen not found. Check its wires.\n", name);
    delay(1000);
  }
}

void setup() {
  Serial.begin(115200);
  if (DONE_BUTTON) {
    pinMode(POWER_PIN, OUTPUT);
    digitalWrite(POWER_PIN, HIGH);
    pinMode(DONE_PIN, INPUT_PULLUP);
  }
  Wire.begin(SDA_PIN, SCL_PIN, 400000);
  start(first, Wire, "First");
  if (SCREENS == 2) {
    Wire1.begin(SDA2_PIN, SCL2_PIN, 400000);
    start(second, Wire1, "Second");
  }
  randomSeed(esp_random());
  phaseStart = millis();
  say("LET'S", "GO!", HAPPY, 5);
}

void loop() {
  unsigned long t = millis();
  unsigned long length = (working ? FOCUS_MINUTES : BREAK_MINUTES) * 60000UL, gone = t - phaseStart;

  if (gone >= length) {                    // swap between working and a break
    working = !working;
    phaseStart = t;
    gone = 0;
    length = (working ? FOCUS_MINUTES : BREAK_MINUTES) * 60000UL;
    halfway = false;
    if (working && thirsty) say("SO", "THIRSTY", GRUMPY, 8);       // you never had that drink
    else if (working) say("BACK", "TO IT", AHEAD, 8);
    thirsty = !working;
  }
  if (working && !halfway && gone >= length / 2) {
    halfway = true;
    say("KEEP", "GOING", HAPPY, 8);
  }
  if (donePressed()) {
    if (thirsty) say("NICE", "ONE!", HAPPY, 6);
    else say("HI", "THERE", HAPPY, 2);
    thirsty = false;
  }
  if (thirsty && !DONE_BUTTON && gone > 30000) thirsty = false;    // no button, so just ask for 30 seconds

  bool talking = (long)(t - sayUntil) < 0;
  char clock[8] = "";
  const char *a = "", *b = "";
  if (talking) { a = say1; b = say2; }
  else if (thirsty) { a = "DRINK"; b = "UP!"; want = WIDE; }
  else if (!working) {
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
  if ((long)(t - nextBlink) > (SCREENS == 2 ? 300 : 150)) nextBlink = t + random(2000, 6000);

  now.x = slide(now.x, want.x);
  now.y = slide(now.y, want.y);
  now.open = slide(now.open, blinking ? 0 : want.open);
  now.happy = slide(now.happy, want.happy);
  now.angry = slide(now.angry, want.angry);

  bool text = a[0];
  int line = text ? 23 : 30, tall = text ? 36 : 44;
  int bar = working ? 128 - 128.0 * gone / length : 0;             // shrinks as your study time runs out
  first.clearDisplay();
  if (SCREENS == 2) {
    second.clearDisplay();
    Adafruit_SSD1306 &left = SWAP ? first : second, &right = SWAP ? second : first;   // Screen 1 is the eye on the right
    drawEye(left, 64, 76, tall, line, -1);
    drawEye(right, 64, 76, tall, line, 1);
    if (text) { words(left, a); words(right, b); }
    else { first.fillRect(0, 62, bar, 2, SSD1306_WHITE); second.fillRect(0, 62, bar, 2, SSD1306_WHITE); }
    second.display();
  } else {
    drawEye(first, 36, 38, tall, line, -1);
    drawEye(first, 92, 38, tall, line, 1);
    char both[20];
    snprintf(both, sizeof both, "%s %s", a, b);
    if (text) words(first, both);
    else first.fillRect(0, 62, bar, 2, SSD1306_WHITE);
  }
  first.display();
  delay(10);
}
```

Got the done button? Change `DONE_BUTTON = 0` to `DONE_BUTTON = 1` too.

</details>

**Screen 1 is the eye on the right** as you look at him, the same as in the picture.

## 3. Give him a bigger head

Cut two holes in a bigger box, each **23 mm wide and 12 mm tall**. Tape a screen behind each. Cut a couple of small holes in the top to let the heat out, and a big one at the back for the cable. Keep the board off metal.

## What next?

- **Make him nag you.** [Add a done button](/guides/esp32-desk-buddy/#add-a-done-button){% include live-price.html asins="B0DJPYB5N8" before=", about " after="," %} and he keeps asking until you press it.
- **Change what he says.** It's all in the code, inside "speech marks". One word goes on each screen.
- **Give him a body.** Ears, arms, a hat: it's your box. He won't complain. Well, he might.

## Get the parts

From us, on Amazon:

- [Small screen, 0.96 inch, blue](https://www.amazon.co.uk/dp/B0F2ZGGHVG)
- [Breadboard, half size](https://www.amazon.co.uk/dp/B0DLYTCS3J)

You'll also need [male to female jumper wires](https://www.amazon.co.uk/s?k=male+to+female+jumper+wires).

<details markdown="1">
<summary>Where these facts come from</summary>

- The board: Espressif's [ESP32 datasheet](https://documentation.espressif.com/esp32_datasheet_en.pdf).
- The screen: our own product photos and [Adafruit's OLED guide](https://learn.adafruit.com/monochrome-oled-breakouts/arduino-library-and-examples).

</details>

## If something isn't right

**Unplug the USB cable before you touch any wires.**

**Both screens stay black.** Check both breadboard rows: + to 3V3, − to GND.

**Only one screen works.** Check the other one's four wires, and that the code says `SCREENS = 2`.

**The eyes are the wrong way round.** In the code, change `SWAP = false` to `SWAP = true` and click the arrow again.

**He's upside down.** In the code, change `FLIP = false` to `FLIP = true` and click the arrow again.
