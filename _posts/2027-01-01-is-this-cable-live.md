---
layout: post
title: "Is This Cable Live? Check Without Touching the Wires"
description: "Use the NCV setting on a multimeter to see if a mains cable is live. No probes and no bare wires. What the lights, beeps and dashes mean."
date: 2027-01-01
permalink: /guides/is-this-cable-live/
guide_topic: "Multimeters"
categories: [guides]
tags: [multimeter]
products:
  - B07WYQHCY5
  - B08P55R959
  - B0HT78BS2X
---

Got a tangle of leads and no idea which one is on? Your multimeter can tell you from the **outside** of the cable. The setting is called **NCV**.

**You need:** a [UNI-T UT89X](/shop/uni-t-ut89x-digital-multimeter-professional-tester-true-rms-ac-dc-1000v-20a/) or [UT89XD](/shop/uni-t-ut89xd-digital-multimeter-professional-tester-true-rms-acdc-1000v-20a-volt/), or any meter with NCV on the dial. That's it. You don't even need the probes.

**It can miss a live cable. Never use it to decide that something is safe to touch, cut or drill.**

## Check a cable

1. Unplug both probes from the meter.
2. Turn the dial to **NCV**. The screen says **EFHI**.
3. Hold the meter in your hand. It doesn't work properly lying on a table.
4. **Try it on something you know is on first**, like the lead of a lamp that's lit. It should beep.
5. Now hold the **top left corner** of the meter against the cable you're not sure about.

<img src="/assets/images/ncv-check.svg" alt="The top left corner of the meter held against a mains cable. The meter beeps and its light flashes" width="520" height="360" style="width:100%;max-width:440px;height:auto">

## What it tells you

| What you get | What it means |
|---|---|
| Red light and beeps | It's live at full UK mains voltage |
| Yellow flashes and beeps | It's live, but the signal is weaker |
| More dashes, faster beeps | Stronger, or you're closer |
| Nothing | It didn't find anything. **That doesn't mean it's off** |

The dashes aren't a voltage. Think of it as a game of hot and cold, but for electricity.

## Good uses

- Which lead in the tangle is switched on?
- Is this extension lead getting power?
- Is the lamp dead, or just the bulb?

## If something isn't right

**It finds nothing on a cable you know is on.** Turn the cable over, or slide along it a little. The live wire may be on the far side.

**It beeps at everything.** Other live cables are close by. Move the one you're testing away from them.

**It's a low-voltage cable, like some doorbells.** Press **SEL** once. The screen changes to **EFLo** and the light flashes green.

**It doesn't find a battery or USB cable.** It can't. NCV only finds AC. To check a battery, see [how to use a multimeter](/guides/how-to-use-a-multimeter/#test-a-battery).

## Where these facts come from

- The meter: UNI-T's [manual for the UT89X and UT89XD](https://meters.uni-trend.com/product/ut89x-series/).
