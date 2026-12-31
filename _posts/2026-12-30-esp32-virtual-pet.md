---
layout: post
title: "Make a Desk Pet That Keeps You Company (ESP32)"
description: "A tiny pet to keep on your desk. It gets hungry, bored and sleepy, and you look after it with one knob. Push-on wires and code to copy and paste."
date: 2026-12-30
permalink: /guides/esp32-virtual-pet/
project:          # its card on /go/youtube/; words are what people might search for
  name: "Virtual pet"
  line: "A tiny cat called Pip to feed and play with."
  picture: /assets/images/esp32-virtual-pet.gif
  words: "pip, cat, kitten, tamagotchi, animal, game, toy, feed, digital pet"
guide_topic: "ESP32 and screens"
categories: [guides]
tags: [esp32, oled, rotary-encoder, virtual-pet]
videos: []        # its YouTube videos, once public (see esp32-desk-buddy)
products:
  - B0DJPZHZ1X
  - B0DJPYB5N8
  - B0F2ZGGHVG
  - B0DH8D9N9F
---

A tiny pet called Pip who **keeps you company at your desk**. Pip gets hungry, bored and sleepy, and **you look after it with one knob**. Ignore it and it sulks. It never dies. We're not monsters.

<img src="/assets/images/esp32-virtual-pet.gif" alt="A small cat face on a blue screen, being fed, playing and sleeping" width="528" height="272" style="width:100%;max-width:528px;height:auto">

*Shown much bigger than real life: the real screen is about as wide as a £1 coin. This is what the code draws, run on a computer.*

**Want one with no wires?** The [round desk buddy](/guides/esp32-round-desk-buddy/) is easier{% include live-price.html asins="B0HTZKPYMM" before=", about " after="" %}. He times your study instead of needing feeding.{% include live-price.html asins="B0DJPZHZ1X,B0F2ZGGHVG,B0DJPYB5N8" before=" Pip is about " after=", plus wires and a cable." %}

*Prices come from Amazon and they change. The one at the checkout is the real one, and delivery may be extra.*

## What you need

| | How many | What it is |
|---|---|---|
| [ESP32 board, 30-pin, USB-C](/shop/esp32-development-boards/) | 1 | The small computer that runs it |
| [Knob (KY-040)](/shop/ky-040-360-degree-rotary-encoder-module-with-knob-cap-5v/) | 1 | Turns and clicks |
| [Small screen, 0.96 inch, blue](/shop/oled-display-module-096-inch-128x64-lcd-ssd1306-i2c-iic-spi-serial-interface-yel/) | 1 | 128 x 64 dots that light up blue |
| [Jumper wires, female to female](https://www.amazon.co.uk/s?k=female+to+female+jumper+wires+20cm+40) | 9 | Wires with a push-on socket at both ends, no tools. 20 cm long is right, and one pack of 40 is plenty |
| [USB-C cable, 1 m](/shop/usb-c-cable-android-charging-fast-charger-durable/) | 1 | To plug it into your computer. The other end is the ordinary USB plug |

You also need a **computer**, a small cardboard box, tape and scissors. No soldering, no Wi-Fi, and about an hour.

[Get the parts](#get-the-parts)

{% include build-video.html %}

## 1. Push the wires on

**Keep the USB cable unplugged for now.**

The letters on each part are just names for its pins. **Match the names in the picture** and you're done. On the board, the letters are printed on the side with the chips, and the pins stick out the other side. **Hold it with the letters facing you and the USB socket at the bottom, like the picture,** and push each wire on from behind.

<img src="/assets/images/esp32-virtual-pet-30.svg" alt="Knob: CLK to D25, DT to D26, SW to D27, + to D13, GND to GND. Screen: SCL to D22, SDA to D21, GND to GND, VCC to 3V3" width="520" height="520" style="width:100%;max-width:460px;height:auto">

The pins on your screen may be in a different order from the picture. **Match the letters, not the position.**


The pins come already fitted to all three. Use female to female jumper wires, the ones with a socket on both ends. One end goes on the part, the other on the board.

**The board has two GND pins.** The screen uses the one next to 3V3. The knob uses the one next to VIN.

**Check these before you plug in:**

- **The screen's VCC goes to 3V3, never VIN.**
- **The screen's GND and VCC are the right way round.** Swapped, they can damage it.

If a wire comes out later, unplug the USB cable straight away.

<details markdown="1">
<summary><strong>Which wire goes where</strong></summary>

| Knob | ESP32 board |
|---|---|
| CLK | **D25** |
| DT | **D26** |
| SW | **D27** |
| + | **D13** |
| GND | **GND** (the one next to VIN) |

&nbsp;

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
#include <Preferences.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

enum Doing { WAITING, EATING, PLAYING, SLEEPING };

const char *NAME = "Pip";    // up to 5 letters: your pet's name
const int MINUTES_TO_HUNGRY = 60;   // a full tummy lasts about this long
const bool FLIP = false;     // true = turn the picture upside down
const bool KNOB_BACKWARDS = false;   // true = swap which way the knob turns

const int SDA_PIN = 21;
const int SCL_PIN = 22;
const int CLK_PIN = 25;
const int DT_PIN = 26;
const int SW_PIN = 27;
const int POWER_PIN = 13;      // this pin powers the knob
const int STEPS_PER_CLICK = 4;   // try 2 if the knob feels slow

Adafruit_SSD1306 screen(128, 64, &Wire, -1);
Preferences saved;

// Reads the knob. Runs by itself each time the knob moves
DRAM_ATTR const int8_t MOVES[16] = {0, -1, 1, 0, 1, 0, 0, -1, -1, 0, 0, 1, 0, 1, -1, 0};
volatile int steps = 0;
volatile uint8_t last = 3;

void IRAM_ATTR knobMoved() {
  uint8_t now = (digitalRead(CLK_PIN) << 1) | digitalRead(DT_PIN);
  steps = steps + MOVES[(last << 2) | now];
  last = now;
}

int readKnob() {          // clicks turned since we last asked
  noInterrupts();
  int clicks = steps / STEPS_PER_CLICK;
  steps = steps - clicks * STEPS_PER_CLICK;
  interrupts();
  return KNOB_BACKWARDS ? -clicks : clicks;
}

bool knobPressed() {      // true once each time the knob is pressed
  static bool wasDown = false;
  static unsigned long lastChange = 0;
  bool down = digitalRead(SW_PIN) == LOW;
  if (down == wasDown || millis() - lastChange < 50) return false;
  wasDown = down;
  lastChange = millis();
  return down;
}

float food = 20, fun = 80, energy = 80;     // 0 = empty, 100 = full
Doing doing = WAITING;
unsigned long doingSince = 0, nextBlink = 2000;
int choice = 0;
const char *CHOICES[] = {"FEED", "PLAY", "NAP"};

void keep(float &x) { x = constrain(x, 0.0f, 100.0f); }

void save() {
  saved.putFloat("food", food);
  saved.putFloat("fun", fun);
  saved.putFloat("energy", energy);
}

void start(Doing what) {
  doing = what;
  doingSince = millis();
}

// The needs go down as time passes, and up with what your pet is doing
void passTime(float seconds) {
  float drop = seconds * 75.0 / (MINUTES_TO_HUNGRY * 60.0);
  if (doing == SLEEPING) {
    energy += seconds * 2;
    drop /= 3;
  } else energy -= drop * 0.7;
  food -= drop;
  fun -= drop;
  if (doing == EATING) food += seconds * 10;
  if (doing == PLAYING) fun += seconds * 8;
  keep(food); keep(fun); keep(energy);
  if ((doing == EATING || doing == PLAYING) && millis() - doingSince > 3500) { start(WAITING); save(); }
  if (doing == SLEEPING && energy >= 100) { start(WAITING); save(); }
}

const char *says() {       // short words only, so they fit in big letters
  if (doing == EATING) return "YUM!";
  if (doing == PLAYING) return "WHEE";
  if (doing == SLEEPING) return "ZZZ";
  if (food < 25) return "FOOD?";
  if (energy < 25) return "NAP?";
  if (fun < 25) return "PLAY?";
  return NAME;
}

void drawPet() {
  unsigned long t = millis();
  bool sad = doing == WAITING && (food < 25 || fun < 25 || energy < 25);
  bool blink = (long)(t - nextBlink) > 0;
  if ((long)(t - nextBlink) > 150) nextBlink = t + random(1500, 5000);

  int x = 31, y = 40, squash = 2 * sin(t / 350.0);              // breathes
  if (doing == PLAYING) y -= 9 * fabs(sin(t / 180.0));          // jumps about
  int w = 27 + squash, h = 20 - squash;
  screen.fillRoundRect(x - w, y - h + 2, w * 2, h * 2, 16, SSD1306_WHITE);
  screen.fillTriangle(x - w + 3, y - h + 14, x - 6, y - h + 3, x - w + 4, y - h - 10, SSD1306_WHITE);   // ears
  screen.fillTriangle(x + w - 4, y - h + 14, x + 5, y - h + 3, x + w - 5, y - h - 10, SSD1306_WHITE);

  for (int side = -1; side <= 1; side += 2) {
    int ex = x + side * 11;
    if (blink || doing == SLEEPING) screen.fillRect(ex - 5, y - 2, 11, 3, SSD1306_BLACK);
    else screen.fillCircle(ex, y - 2, 4, SSD1306_BLACK);
  }
  bool chew = doing == EATING && (t / 200) % 2;
  if (chew || doing == PLAYING) screen.fillCircle(x, y + 10, 5, SSD1306_BLACK);
  else for (int i = -7; i <= 7; i++) screen.fillRect(x + i, y + 10 + (sad ? 1 : -1) * i * i / 9 + (sad ? 0 : 3), 2, 3, SSD1306_BLACK);

  if (doing == EATING) {                                         // a biscuit that gets smaller
    int r = 11 - (int)(t - doingSince) / 350;
    if (r > 0) {
      screen.fillCircle(x + 20, y + 11, r + 2, SSD1306_BLACK);
      screen.fillCircle(x + 20, y + 11, r, SSD1306_WHITE);
    }
  }
}

bool startScreen() {      // most screens answer at 0x3C, a few at 0x3D
  for (int address : {0x3C, 0x3D}) {
    Wire.beginTransmission(address);
    if (Wire.endTransmission() == 0) return screen.begin(SSD1306_SWITCHCAPVCC, address, true, false);
  }
  return false;
}

void setup() {
  Serial.begin(115200);
  pinMode(POWER_PIN, OUTPUT);
  digitalWrite(POWER_PIN, HIGH);
  pinMode(CLK_PIN, INPUT_PULLUP);
  pinMode(DT_PIN, INPUT_PULLUP);
  pinMode(SW_PIN, INPUT_PULLUP);
  attachInterrupt(digitalPinToInterrupt(CLK_PIN), knobMoved, CHANGE);
  attachInterrupt(digitalPinToInterrupt(DT_PIN), knobMoved, CHANGE);

  Wire.begin(SDA_PIN, SCL_PIN, 400000);
  while (!startScreen()) {
    Serial.println("Screen not found. Check its wires.");
    delay(1000);
  }
  screen.setRotation(FLIP ? 2 : 0);
  screen.setTextSize(2);        // big letters, because the screen is tiny
  screen.setTextWrap(false);

  saved.begin("pet", false);
  food = saved.getFloat("food", 20);
  fun = saved.getFloat("fun", 80);
  energy = saved.getFloat("energy", 80);
}

void loop() {
  static unsigned long before = millis(), lastSave = 0;
  unsigned long t = millis();
  passTime((t - before) / 1000.0);
  before = t;
  if (t - lastSave > 600000) { save(); lastSave = t; }          // every 10 minutes

  choice = ((choice + readKnob()) % 3 + 3) % 3;
  if (knobPressed()) {
    if (doing == SLEEPING) { start(WAITING); save(); }          // wakes up
    else if (doing == WAITING) start((Doing)(choice + 1));
  }

  screen.clearDisplay();
  drawPet();
  screen.setTextColor(SSD1306_WHITE);
  screen.setCursor(68, 1);
  screen.print(says());
  float full = choice == 0 ? food : choice == 1 ? fun : energy;  // the bar is for whatever you've picked
  screen.drawRoundRect(68, 21, 58, 15, 3, SSD1306_WHITE);
  screen.fillRect(71, 24, full * 52 / 100, 9, SSD1306_WHITE);
  screen.fillRoundRect(68, 42, 58, 22, 4, SSD1306_WHITE);        // the button
  screen.setTextColor(SSD1306_BLACK);
  screen.setCursor(97 - (int)strlen(CHOICES[choice]) * 6, 46);
  screen.print(CHOICES[choice]);
  screen.display();
  delay(15);
}
```

</details>

**Say hello to Pip. It's hungry!** FEED is already picked, so **click the knob**. Do it two or three times to fill Pip up.

- **Turn** the knob to swap between FEED, PLAY and NAP. The bar shows how full that one is.
- **Click** the knob to do it. Click again to wake Pip from a nap.

A full tummy lasts about an hour. When Pip needs something, it looks sad and asks: FOOD?, PLAY? or NAP? Fair enough, really.

## 3. Give Pip a home

1. Cut a hole **23 mm wide and 12 mm tall** in the front of your box. Tape the screen behind it.
2. Make a round hole below it, big enough for the knob.
3. **Cut a couple of small holes in the top** to let the heat out.
4. Cut a **big hole at the back** for the USB cable. It lets air in too.
5. Sit the board inside and draw Pip a body. Keep the board off metal.

The code stays on the board, so a USB phone charger can run it from now on. **Unplug it and Pip waits for you.** It remembers how it felt, give or take 10 minutes.

## What next?

Pip is happy as it is. When you want more:

- **Change the name.** In the code, change `Pip` to a name of up to 5 letters, then click the arrow again.
- **Make it less needy.** Change `MINUTES_TO_HUNGRY = 60` to `240`, and a full tummy lasts about four hours. If only everyone came with this setting.
- **Turn it into a study buddy.** The [small desk buddy](/guides/esp32-desk-buddy/) uses these same three parts, with the knob as his done button. Unplug the USB cable, then follow his page for the wires and the code.
- **Want to add parts?** We don't have an add-on for Pip yet.

## Get the parts

From us, on Amazon:

- [ESP32 board, 30-pin, USB-C](https://www.amazon.co.uk/dp/B0DJPZHZ1X)
- [Knob (KY-040)](https://www.amazon.co.uk/dp/B0DJPYB5N8)
- [Small screen, 0.96 inch, blue](https://www.amazon.co.uk/dp/B0F2ZGGHVG)
- [USB-C cable, 1 m](https://www.amazon.co.uk/dp/B0DH8D9N9F)

You'll also need [female to female jumper wires](https://www.amazon.co.uk/s?k=female+to+female+jumper+wires+20cm+40). Any USB-C cable that carries data will do.

<details markdown="1">
<summary>Where these facts come from</summary>

- The board: Espressif's [ESP32 datasheet](https://documentation.espressif.com/esp32_datasheet_en.pdf).
- The screen: our own product photos and [Adafruit's OLED guide](https://learn.adafruit.com/monochrome-oled-breakouts/arduino-library-and-examples).

</details>

## If something isn't right

**Unplug the USB cable before you touch any wires.**

**The screen stays black.** Check the code finished uploading. Then push the screen's four wires fully on and check each name: VCC to 3V3, GND to GND, SCL to D22, SDA to D21.

**Pip is upside down.** In the code, change `FLIP = false` to `FLIP = true` and click the arrow again.

**The knob does nothing.** Check its wires: + to D13, GND to GND, CLK to D25, DT to D26, SW to D27.

**The knob works backwards.** In the code, change `KNOB_BACKWARDS = false` to `KNOB_BACKWARDS = true`.

**One click moves two places, or it takes two clicks to move one.** In the code, find `STEPS_PER_CLICK = 4`. Try `2` if it's slow, or `8` if it's too quick.
