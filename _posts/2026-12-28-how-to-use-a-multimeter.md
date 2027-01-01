---
layout: post
title: "How to Use a Multimeter: Battery, Fuse and Wire Tests"
description: "A beginner's guide to a multimeter. Test an AA or car battery, check a fuse, and find a broken wire, step by step. With the voltages to look for."
date: 2026-12-28
permalink: /guides/how-to-use-a-multimeter/
guide_topic: "Multimeters"
categories: [guides]
tags: [multimeter]
products:
  - B07WYQHCY5
  - B08P55R959
  - B0HT78BS2X
---

Three tests cover most jobs at home: [test a battery](#test-a-battery), [test a fuse](#test-a-fuse) and [find a broken wire](#find-a-broken-wire).

This guide uses the [UNI-T UT89X](/shop/uni-t-ut89x-digital-multimeter-professional-tester-true-rms-ac-dc-1000v-20a/) and UT89XD, but most meters work the same way.

**Don't test mains sockets or wiring** unless you're trained to. These tests are for batteries, and things that are unplugged.

## Plug in the probes

<img src="/assets/images/multimeter-leads.svg" alt="Black probe in COM at the bottom right. Red probe in the V and ohm socket above it. The two sockets on the left stay empty" width="520" height="470" style="width:100%;max-width:440px;height:auto">

- **Black** goes in **COM**.
- **Red** goes in the one marked **V** and **Ω**.

Leave them there for every test on this page. **Never test a battery with the red probe in the A or mA socket.** That shorts the battery.

## What the symbols mean

| Symbol | What it tests |
|---|---|
| V with a straight line | Batteries (DC) |
| V with a wavy line | Mains (AC) |
| Sound waves | Continuity: is it joined? |
| Ω | Resistance |
| A | Current |

## Test a battery

1. Turn the dial to **V with a straight line** (V⎓). Pick **6** for an AA, AAA or 18650, or **60** for a car battery.
2. Touch **red to +** and **black to −**.
3. Read the number.

**A minus sign** just means the probes are the wrong way round. It does no harm.

### What should it say?

| Battery | Full | Flat |
|---|---|---|
| AA or AAA alkaline | About 1.6 V | Under about 1.2 V |
| Car battery (12 V) | About 12.6 V | Under about 12 V |
| 18650 or LiPo | About 4.2 V | About 3 V |

- **AA:** a tired one can still read well with nothing connected. If you can, test it while it's running something.
- **Car:** turn the engine off and wait a few hours, or the reading is too high. About 12.2 V is half full.

## Test a fuse

1. **Take the fuse out.** Don't test it in place.
2. Turn the dial to the **sound waves** symbol.
3. Touch the two probes together. It should beep.
4. Touch one probe to each end of the fuse.

- **It beeps:** the fuse is good.
- **No beep, and the screen says OL:** it's blown. Fit a new one with the **same amps**.

For a car blade fuse, use the two small metal spots on top, or the two legs.

## Find a broken wire

This is called a **continuity** test.

1. **Turn off the power and unplug it.** On anything with a battery, take the battery out.
2. Turn the dial to the **sound waves** symbol.
3. Touch one probe to each end of the same wire.

- **It beeps:** the wire is good.
- **No beep:** it's broken, or a joint is loose. Wiggle the wire. If it beeps now and then, that's where it's broken.

You can test a [switch](/guides/rocker-switch-wiring/) the same way. It should beep when it's on and stay silent when it's off.

The UT89X and UT89XD beep at 30 Ω or less, and a green light comes on too.

## If something isn't working

**It never beeps.** Touch the probes together. If it still doesn't beep, check they're pushed in, and that you haven't switched to the diode test. On ours, the **SEL** button swaps between the two.

**It says OL.** In a voltage test, it's more than that setting can measure. In a wire or fuse test, there's no connection.

**The number jumps around.** The probes aren't touching properly, or aren't touching anything.

**A battery sign shows on the screen.** Change the meter's own batteries. Low ones give wrong readings.

**It turned itself off.** Ours do after 15 minutes. Press a button to wake it.

**Which one should I buy?** See [UT89X vs UT89XD](/guides/ut89x-vs-ut89xd/).

## Where these facts come from

- The meter: UNI-T's [manual for the UT89X and UT89XD](https://meters.uni-trend.com/product/ut89x-series/).
- Car battery voltages: [Battery University](https://batteryuniversity.com/article/bu-903-how-to-measure-state-of-charge).
- AA voltages: [Texas Instruments](https://www.ti.com/lit/pdf/slva194) and battery makers' data sheets.
- Fuse test: [Fluke](https://www.fluke.com/en-gb/learn/blog/digital-multimeters/how-to-test-for-continuity).
