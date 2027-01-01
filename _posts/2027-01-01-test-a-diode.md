---
layout: post
title: "How to Test a Diode, and Which Way Round It Goes"
description: "Check a diode with a multimeter in under a minute. What the stripe means, what number to expect, and how to spot a broken one."
date: 2027-01-01
permalink: /guides/test-a-diode/
guide_topic: "Multimeters"
categories: [guides]
tags: [multimeter, diode]
products:
  - B07WYQHCY5
  - B08P55R959
  - B0DRW6JJSY
---

A diode is a one-way street for electricity. Fit it backwards and nothing works, or something does that shouldn't.

**You need:** a multimeter, like the [UNI-T UT89X](/shop/uni-t-ut89x-digital-multimeter-professional-tester-true-rms-ac-dc-1000v-20a/), and a diode. We use a [1N4007](/shop/1n4007-rectifier-diode-1000v-1a-high-voltage-electronic-component/).

## Which way round?

Look for the **stripe** at one end. That's the **−** end, called the cathode. Current flows **towards** the stripe.

## Test it

<img src="/assets/images/multimeter-leads.svg" alt="Black probe in COM at the bottom right. Red probe in the V and ohm socket above it. The two sockets on the left stay empty" width="520" height="470" style="width:100%;max-width:420px;height:auto">

1. Take the diode **out of its circuit**.
2. Black probe in **COM**. Red probe in the socket marked **V** and **Ω**.
3. Turn the dial to the **sound waves** symbol, which has a small diode next to it.
4. Press **SEL** once. The diode symbol shows on the screen.
5. Touch **black to the stripe end** and **red to the other end**.
6. Swap the probes over and try again.

## What it should say

| | Red on plain end | Red on stripe end |
|---|---|---|
| **Good diode** | About 0.5 to 0.8 V, green light | OL |
| **Broken, always on** | Close to 0, red light, long beep | The same |
| **Broken, always off** | OL | OL |

One number and one OL means it's good. OL both ways means it's retired.

## If something isn't right

**It says about 0.2 to 0.4 V.** It may be a Schottky diode. Those read lower, and that's normal.

**It gives a number both ways.** Check it isn't still joined to a circuit.

**Can I test an LED like this?** Often, yes. Red on the long leg, and a red LED may glow. Blue and white ones need more voltage: the [UT89XD](/shop/uni-t-ut89xd-digital-multimeter-professional-tester-true-rms-acdc-1000v-20a-volt/) has an LED setting for those.

## Where these facts come from

- The meter: UNI-T's [manual for the UT89X and UT89XD](https://meters.uni-trend.com/product/ut89x-series/).
