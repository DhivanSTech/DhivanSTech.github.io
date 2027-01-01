---
layout: post
title: "How a Breadboard Works (with a Quiz and First Circuit)"
description: "Which breadboard holes are joined, in one picture. Build a first LED circuit, fit an ESP32, and try a quick quiz. Free to use in class."
date: 2026-12-29
permalink: /guides/how-a-breadboard-works/
guide_topic: "Wiring and tools"
categories: [guides]
tags: [breadboard, beginner, teaching]
products:
  - B0HTZZWSPG
  - B0DLYTCS3J
  - B0DLYXPZ17
  - B0HT72Q4WM
videos: []
---

A breadboard joins parts together without soldering. You push the legs into the holes, and metal strips hidden inside connect them.

**The one rule:** five holes with the **same number**, on the **same side of the gap**, are joined.

**Teaching this?** Go to [the lesson plan](#for-teachers). **Using an ESP32?** See [how to fit one](#fit-an-esp32).

## Which holes are joined?

<img src="/assets/images/breadboard-joined.svg" alt="Holes 5a to 5e are joined. Holes 5f to 5j are joined. Each plus or minus rail is joined along its length" width="520" height="640" style="width:100%;max-width:460px;height:auto">

| Holes | Joined? |
|---|---|
| 5a and 5e | **Yes**, same number, same side |
| 5e and 5f | **No**, the gap is between them |
| 5a and 6a | **No**, different numbers |
| Two holes on the same rail | **Yes** |
| + rail and − rail | **No** |

- **Strips** are for your parts. To join two legs, put them in the same strip.
- **Rails** are the long lines marked **+** and **−**. They carry power to the whole board.
- **The gap** is there for chips. A chip sits across it, so its left and right legs don't touch.

**Look for a break in the coloured lines.** On a full-size board like ours, the lines stop and start again in the middle. Treat each half as its own rail, and join the two with a short wire.

**The top and bottom rails aren't joined either.** To use both, link + to + and − to −.

## Build your first circuit

You need a breadboard, a red LED, a **330 ohm** resistor (orange, orange, brown), two wires and a 3 V battery pack (two AA batteries).

<img src="/assets/images/breadboard-first-circuit.svg" alt="Red wire from the plus rail to 4a, resistor from 4c to 8c, LED long leg in 8d and short leg in 9d, black wire from 9a to the minus rail" width="520" height="640" style="width:100%;max-width:460px;height:auto">

1. Leave the battery off for now.
2. Red wire: **+ rail** to **4a**.
3. Resistor: **4c** to **8c**. Either way round is fine.
4. LED: **long leg** in **8d**, **short leg** in **9d**.
5. Black wire: **9a** to the **− rail**.
6. Connect the battery: red to **+**, black to **−**. The LED lights up.

**Follow the path with your finger:** + rail, strip 4, resistor, strip 8, LED, strip 9, − rail. Electricity needs the whole loop. Take out any one part and the light goes off.

**Never leave out the resistor.** Without it, too much current can flow and burn out the LED.

## The most common mistake

<img src="/assets/images/breadboard-led-right-wrong.svg" alt="Wrong: both LED legs in strip 3, so the LED is skipped. Right: the legs are in two different strips" width="520" height="330" style="width:100%;max-width:460px;height:auto">

If both legs of a part are in the same strip, the strip joins them. The electricity skips the part, so it does nothing.

**Each leg of a part goes in a different strip.**

## Quick quiz

<img src="/assets/images/breadboard-quiz.svg" alt="Breadboard with points marked: A at 3b, B at 3d, C at 3g, D at 8c, E at 9c, F and G on the top plus rail, H on the bottom plus rail" width="520" height="500" style="width:100%;max-width:460px;height:auto">

Are these joined inside the board?

1. A and B
2. B and C
3. D and E
4. F and G
5. G and H
6. An LED has its legs in 12a and 12d. Will it light?

<details markdown="1">
<summary><strong>Show the answers</strong></summary>

1. **Yes.** Both are in strip 3, on the same side.
2. **No.** The gap is between them.
3. **No.** 8 and 9 are different strips.
4. **Yes.** They're on the same rail.
5. **No.** The top and bottom rails are separate.
6. **No.** Both legs are in the same strip, so the LED is skipped.

</details>

## Fit an ESP32

<img src="/assets/images/breadboard-esp32.svg" alt="An ESP32 across the gap with its pins in rows b and i, leaving rows a and j free" width="520" height="585" style="width:100%;max-width:460px;height:auto">

1. Unplug the USB cable.
2. Put the board **across the gap**, with one row of pins on each side.
3. Line up **all** the pins, then press down gently and evenly.
4. Plug your wires into the free holes next to the pins.

Our [38-pin ESP32](/shop/dst-esp32-wroom-32e-development-board-38-pin-usb-c-cp2102/) leaves **one free row on each side**. Some ESP32 boards are wider and only leave holes on one side.

**Starting from scratch?** Our [ESP32 Starter Bundle](/shop/dst-esp32-starter-bundle-esp32-wroom-32-development-board-with-full-size-830/) has the 30-pin board and a full-size breadboard.

**No holes left?** Put two breadboards side by side and let the ESP32 bridge them.

**Power the rails:** wire **3V3** to **+** and **GND** to **−**. Now every part on the board can reach power.

## What not to use it for

- **Never mains electricity.**
- **Not motors or long LED strips.** They need more current than the small metal clips can take.
- **Thick wire.** It bends the clips, and thin legs then fit loosely. Single-core 22 AWG wire (about 0.6 mm) fits well.

## If something isn't working

**The LED doesn't light.** Turn it round, as it only works one way. The long leg goes towards **+**.

**Still nothing.** Check that each wire is in the strip you meant. Being one hole out is very easy to do.

**It flickers.** A leg is loose. Push it in, or move it to another hole in the same strip.

**Only half the board works.** Your rail has a break in the middle. Join the two halves with a wire.

**Not sure two holes are joined?** Test them with a multimeter that beeps. Here's [how to do it](/guides/how-to-use-a-multimeter/).

## For teachers

You're welcome to use this page and its pictures in class. This plan takes about 30 minutes.

**Each pair needs:** a breadboard, a red LED, a 330 ohm resistor, two wires and a 3 V battery pack. A multimeter to share is useful.

| Time | What to do |
|---|---|
| 5 min | Show the first picture and the one rule |
| 5 min | Do the quiz in pairs, then go through it |
| 5 min | Draw the LED circuit on a blank breadboard |
| 10 min | Build it and trace the loop with a finger |
| 5 min | Swap boards: one breaks it, the other finds the fault |

**Good faults to set:** turn the LED round, move one leg along by one hole, or put both legs in the same strip.

**To stretch them:** add a second LED with its own resistor. Can they light both from the same rails?

**Print this:** [blank breadboard to draw on](/assets/images/breadboard-blank.svg).

## Where these facts come from

- How the holes are joined, the gap and split rails: [SparkFun's breadboard guide](https://learn.sparkfun.com/tutorials/how-to-use-a-breadboard/all).
- Wire size and limits: [Wikipedia: Breadboard](https://en.wikipedia.org/wiki/Breadboard).
- Sizes, spacing and the lines on the rails: our own boards.
