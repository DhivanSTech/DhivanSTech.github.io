---
layout: post
title: "How to Wire a 2-Pin Rocker Switch (12V)"
description: "Wire a 2-pin rocker switch for a 12V light, fan or pump. Wiring picture, what size fuse to use, the hole to cut, and what to do with 3 pins."
date: 2026-12-28
permalink: /guides/rocker-switch-wiring/
guide_topic: "Wiring and tools"
categories: [guides]
tags: [rocker-switch, 12v, wiring]
products:
  - B0DRW4GLJM
  - B0HTZYL43W
  - B07WYQHCY5
---

A 2-pin switch goes in the **positive (+) wire**. Power goes in one pin and comes out of the other. It doesn't matter which way round.

**This guide is for 12 V only,** such as cars, vans, boats and battery projects. Don't use it for mains wiring.

<img src="/assets/images/rocker-switch-wiring.svg" alt="12 V battery plus, through a fuse, through the rocker switch, to a lamp, and back to battery minus" width="520" height="560" style="width:100%;max-width:440px;height:auto">

## Wire it

You need a switch, a fuse and holder, and whatever you want to turn on.

1. **Disconnect the battery.** In a car, take the negative (−) lead off first.
2. **Fuse:** connect battery **+** to the fuse. Put it as close to the battery as you can.
3. **Switch in:** connect the fuse to one switch wire.
4. **Switch out:** connect the other switch wire to the **+** of your light, fan or pump.
5. **Back to the battery:** connect its **−** to battery **−**, or to a good earth point on the car's metal body.
6. **Cover every joint** so no bare metal shows.
7. Reconnect the battery and try the switch. **I is on, O is off.**

Our [rocker switch](/shop/round-rocker-switch-spst-2-pin-12v-dc-10a-black-20mm-mini-toggle-with-terminal-w/) comes with a red and a black wire. **Both go in the + side.** The black one is not a negative wire, so don't connect it to battery −. That would short the battery when you switch it on.

## What size fuse?

Divide the watts by 12 to get the amps. Then pick the next fuse up.

| What you're running | Amps | Fuse |
|---|---|---|
| 12 W | 1 A | 2 A |
| 36 W | 3 A | 5 A |
| 60 W | 5 A | 7.5 A |
| 96 W | 8 A | 10 A |

- **10 A is the most** for our switch. For anything bigger, use the switch to control a relay.
- **The fuse protects the wire.** If your wire is only good for 5 A, don't fit a bigger fuse than 5 A.
- Pumps and motors take extra when they start. Leave some room.

## Cut the hole

Our switch clips into a **20 mm** round hole. It also needs a small notch at the top, about 2 mm wide, which stops it turning.

1. Drill a 20 mm hole.
2. File the notch, a little at a time.
3. Feed the wires through and push the switch in until it clicks.

## Test it with a multimeter

Do this before you fit it. Set the meter to continuity and touch one probe to each wire.

- **On (I):** it beeps.
- **Off (O):** it's silent.

New to this? See [how to use a multimeter](/guides/how-to-use-a-multimeter/).

## What if my switch has 3 pins?

That's very common. Most 3-pin switches choose between **two** things, instead of just turning one on and off.

<img src="/assets/images/switch-3-pin.svg" alt="A 3-pin switch joins the common pin to side A one way, and to side B the other way" width="520" height="470" loading="lazy" style="width:100%;max-width:440px;height:auto">

- **One pin is the common.** It's usually the middle one.
- **Flick it one way:** the common joins to one side pin.
- **Flick it the other way:** the common joins to the other side pin.

Some also have a middle position, where nothing is joined. That's off.

It's called **single pole, double throw**, or **SPDT**. A 2-pin switch like ours is single pole, single throw, or SPST.

**To use one as a simple on/off switch:**

1. Connect the fuse to the **common** pin.
2. Connect your light, fan or pump to **one side** pin.
3. Leave the third pin empty, and cover it.

**To find the common pin,** use a multimeter set to continuity. It's the pin that beeps with one side pin one way, and with the other side pin the other way.

**Does yours light up?** Then the third pin may be for the light, and goes to negative instead. Check its instructions before you wire it.

## Questions

**Can I put the switch in the negative wire?** It would work, but the wires stay live when it's off. Use the positive wire.

**Can I use it with an ESP32 and a battery?** Yes. See [how to run an ESP32 from a battery](/guides/esp32-battery/).

## If something isn't working

**Nothing happens.** Check the fuse, then check for 12 V at each side of the switch with a multimeter.

**The fuse blows straight away.** Something is joining + to −. Disconnect the battery and check that neither switch wire goes to −.

**The switch gets warm.** You're running too much through it, or a joint is loose. Turn it off and check.

## Where these facts come from

Our own switch's markings and its maker's drawing. Its rating and sizes are on [our listing](/shop/round-rocker-switch-spst-2-pin-12v-dc-10a-black-20mm-mini-toggle-with-terminal-w/).
