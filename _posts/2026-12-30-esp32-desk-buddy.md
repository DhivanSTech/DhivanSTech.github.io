---
layout: post
title: "Make a Desk Buddy That Keeps You Studying (ESP32)"
description: "A little desk buddy that times your study, cheers you on and tells you when to stop and have a drink. 4 push-on wires and code to copy and paste."
date: 2026-12-30
permalink: /guides/esp32-desk-buddy/
project:          # its card on /go/youtube/; words are what people might search for
  name: "Desk buddy"
  line: "Times your study and tells you to take a break."
  picture: /assets/images/esp32-desk-buddy.gif
  words: "robot, face, eyes, blue eyes, friend, companion, pomodoro, timer, homework, revision, exam, school, water, reminder"
guide_topic: "ESP32 and screens"
categories: [guides]
tags: [esp32, oled, study, desk]
videos:           # public ones only; picture and seconds from scripts/video_poster.py
  - id: KUHUGsXYZn0
    title: "ESP32 Desk Buddy Wiring: Which Wire Goes Where"
    description: "The whole desk buddy build in order: four wires, the code, then the box. An animation with a computer-made voice."
    published: "2026-12-30T17:09:30+00:00"
    seconds: 76
products:
  - B0DJPZHZ1X
  - B0F2ZGGHVG
  - B0DH8D9N9F
---

A little buddy who **sits on your desk while you study**. He keeps you company for 25 minutes, cheers you on halfway, then tells you to **have a drink and take a break**. He won't do the revision for you. We asked.

<img src="/assets/images/esp32-desk-buddy.gif" alt="Two glowing blue eyes that look around, then say keep going, drink up and break" width="528" height="272" style="width:100%;max-width:528px;height:auto">

*Shown much bigger than real life. This is what the code draws, run on a computer.*

**Want it easier?** There's a [round one in colour](/guides/esp32-round-desk-buddy/) with no wires{% include live-price.html asins="B0HTZKPYMM" before=", about " after="" %}.{% include live-price.html asins="B0DJPZHZ1X,B0F2ZGGHVG" before=" This one is about " after=", plus wires and a cable." %}

*Prices come from Amazon and they change. The one at the checkout is the real one, and delivery may be extra.*

## What you need

| | How many | What it is |
|---|---|---|
| [ESP32 board, 30-pin, USB-C](/shop/esp32-development-boards/) | 1 | The small computer that runs it |
| [Small screen, 0.96 inch, blue](/shop/oled-display-module-096-inch-128x64-lcd-ssd1306-i2c-iic-spi-serial-interface-yel/) | 1 | 128 x 64 dots that light up blue |
| [Jumper wires, female to female](https://www.amazon.co.uk/s?k=female+to+female+jumper+wires+20cm+40) | 4 | Wires with a push-on socket at both ends, no tools. 20 cm long is right, and one pack of 40 is plenty |
| [USB-C cable, 1 m](/shop/usb-c-cable-android-charging-fast-charger-durable/) | 1 | To plug it into your computer. The other end is the ordinary USB plug |

You also need a **computer**, a small cardboard box, tape and scissors. No soldering, no Wi-Fi, and about an hour.

[Get the parts](#get-the-parts)

{% include build-video.html %}

## 1. Push the wires on

**Keep the USB cable unplugged for now.**

The letters on each part are just names for its pins. **Match the names in the picture** and you're done. The board's pins point down, so turning it over swaps left and right. Go by the letters printed beside them.

<img src="/assets/images/esp32-desk-buddy-30.svg" alt="Screen: SCL to D22, SDA to D21, GND to GND, VCC to 3V3" width="520" height="520" style="width:100%;max-width:460px;height:auto">

The pins on your screen may be in a different order from the picture. **Match the letters, not the position.**


The pins come already fitted to both. Use female to female jumper wires, the ones with a socket on both ends.

**The board has two GND pins.** Use the one next to 3V3.

**Check these before you plug in:**

- **The screen's VCC goes to 3V3, never VIN.**
- **The screen's GND and VCC are the right way round.** Swapped, they can damage it.

If a wire comes out later, unplug the USB cable straight away.

<details markdown="1">
<summary><strong>Which wire goes where</strong></summary>

| Screen | ESP32 board |
|---|---|
| SCL | **D22** |
| SDA | **D21** |
| GND | **GND** (the one next to 3V3) |
| VCC | **3V3** |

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
#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

// ---- Change these if you like ----
const int FOCUS_MINUTES = 25, BREAK_MINUTES = 5;
const bool FLIP = false;      // true = turn the picture upside down
const int DONE_BUTTON = 0;    // change to 1 once you've added the done button
const int SCREENS = 1;        // change to 2 for one big eye on each screen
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

</details>

**He says LET'S GO! and your study time starts.** The line under his eyes shrinks as the time runs out. After 25 minutes he says DRINK UP!, counts down a 5 minute break, then calls you back.

**Want different times?** They're on the first line of settings, near the top of the code. Set both to `1` to see him go through it all in two minutes.

## 3. Give him a face

1. Cut a hole **23 mm wide and 12 mm tall** in the front of your box. Tape the screen behind it.
2. **Cut a couple of small holes in the top** to let the heat out.
3. Cut a **big hole at the back** for the USB cable. It lets air in too.
4. Sit the board inside and draw him a mouth. Smiling or disappointed, your call. Keep the board off metal.

The code stays on the board, so a USB phone charger can run him from now on. **Plug him in to start studying, and unplug him when you're done.**

## What next?

You can stop there. When you want more, pick one:

### Add a done button

**He keeps asking until you press it.** Ignore him for the whole break and he sulks. That's on you.

It's our clicky knob. You only use its click, so it takes three more wires and no soldering.{% include live-price.html asins="B0DJPYB5N8" before=" The knob is about " after="." %}

| | How many | What it is |
|---|---|---|
| [Knob (KY-040)](/shop/ky-040-360-degree-rotary-encoder-module-with-knob-cap-5v/) | 1 | Turns and clicks |
| [Jumper wires, female to female](https://www.amazon.co.uk/s?k=female+to+female+jumper+wires+20cm+40) | 3 | Wires with a push-on socket at both ends, no tools. 20 cm long is right, and one pack of 40 is plenty |

1. **Unplug the USB cable.**
2. Leave the screen where it is, and add the button. Leave its other two pins empty.

<img src="/assets/images/esp32-desk-buddy-more-30.svg" alt="Screen: SCL to D22, SDA to D21, GND to GND, VCC to 3V3. Button: SW to D14, + to D13, GND to GND" width="520" height="520" style="width:100%;max-width:460px;height:auto">

The pins on your screen may be in a different order from the picture. **Match the letters, not the position.**


<details markdown="1">
<summary><strong>Which wire goes where</strong></summary>

| Screen | ESP32 board |
|---|---|
| SCL | **D22** |
| SDA | **D21** |
| GND | **GND** (the one next to 3V3) |
| VCC | **3V3** |

&nbsp;

| Button | ESP32 board |
|---|---|
| SW | **D14** |
| + | **D13** |
| GND | **GND** (the one next to VIN) |

</details>

**Then plug the cable back in.** In the code, change `DONE_BUTTON = 0` to `DONE_BUTTON = 1` and click the arrow again. Had your drink? Push the knob in until it clicks.

### Go bigger

- **One big eye on each screen:** [add a second screen](/guides/esp32-two-screen-desk-buddy/){% include live-price.html asins="B0F2ZGGHVG,B0DLYTCS3J" before=", about " after=" more, plus wires" %}.
- **A bigger face, in colour, that you tap:** [make the round one](/guides/esp32-round-desk-buddy/){% include live-price.html asins="B0HTZKPYMM" before=", about " after="" %}.

### Make him yours

Everything he says is in the code, inside "speech marks". Change `"NICE", "ONE!"` to whatever would make you laugh. Keep it to 9 letters in all.

## Get the parts

From us, on Amazon:

- [ESP32 board, 30-pin, USB-C](https://www.amazon.co.uk/dp/B0DJPZHZ1X)
- [Small screen, 0.96 inch, blue](https://www.amazon.co.uk/dp/B0F2ZGGHVG)
- [USB-C cable, 1 m](https://www.amazon.co.uk/dp/B0DH8D9N9F)

You'll also need [female to female jumper wires](https://www.amazon.co.uk/s?k=female+to+female+jumper+wires+20cm+40). Any USB-C cable that carries data will do.

**For the done button, add:**

- [Knob (KY-040)](https://www.amazon.co.uk/dp/B0DJPYB5N8)

<details markdown="1">
<summary>Where these facts come from</summary>

- The board: Espressif's [ESP32 datasheet](https://documentation.espressif.com/esp32_datasheet_en.pdf).
- The screen: our own product photos and [Adafruit's OLED guide](https://learn.adafruit.com/monochrome-oled-breakouts/arduino-library-and-examples).

</details>

## If something isn't right

**Unplug the USB cable before you touch any wires.**

**The screen stays black.** Check the code finished uploading. Then push the screen's four wires fully on and check each name: VCC to 3V3, GND to GND, SCL to D22, SDA to D21.

**He's upside down.** In the code, change `FLIP = false` to `FLIP = true` and click the arrow again.

**The done button does nothing.** Check the code says `DONE_BUTTON = 1`. Then check its wires: SW to D14, + to D13, GND to GND.
