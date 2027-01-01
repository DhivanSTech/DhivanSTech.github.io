---
layout: post
title: "How to Solder Tiny SMD Parts by Hand"
description: "Solder small surface-mount parts with tweezers and an ordinary iron. Two-ended parts first, then little chips, with what to do when it goes wrong."
date: 2027-01-01
permalink: /guides/solder-smd-parts/
guide_topic: "Wiring and tools"
categories: [guides]
tags: [tweezers, soldering, smd, tools]
products:
  - B0DMV1DTR3
videos: []
---

**SMD** parts are the tiny ones that sit flat on a circuit board, with no wires through holes. You can solder them by hand. You need tweezers, good light, and not to sneeze.

## What you need

- **Fine-tipped tweezers.** Our [2 piece set](/shop/anti-static-precision-pointy-tweezers-set-stainless-steel-esd-tweezers-2-pieces/) has a straight pair and a curved pair. Curved keeps your hand out of the way.
- **A soldering iron with a small tip.** One with a temperature setting makes this much easier.
- **Thin solder with flux inside.** 0.5 mm is a good size.
- **Solder wick,** a copper braid that soaks up extra solder.
- **A magnifying glass** to check your work. Zooming in with your phone camera works too.
- **Something to practise on,** like the board from a dead gadget that ran on batteries.

## How tiny is tiny?

<img src="/assets/images/smd-sizes.svg" alt="Four SMD parts drawn to scale next to the edge of a 1 pound coin: 1206, 0805, 0603 and 0402" width="520" height="330" style="width:100%;max-width:480px;height:auto">

| Size code | Real size | First go? |
|---|---|---|
| **1206** | 3.2 x 1.6 mm | Start here |
| **0805** | 2.0 x 1.25 mm | Good second |
| **0603** | 1.6 x 0.8 mm | Once you're steady |
| **0402** | 1.0 x 0.5 mm | Looks like a crumb. Sometimes is one |

An 0805 part is 2 mm long, smaller than a grain of rice.

## Before you start

- **Unplug the board** and take out any battery.
- **Open a window,** and keep your face out of the smoke. Fumes from rosin flux can cause asthma.
- **Set the iron.** About **360 °C** for lead-free solder, or **270 °C** for leaded. Irons vary, so treat that as a starting point.
- **Wash your hands** afterwards.

## Solder a part with two ends

Most resistors and capacitors are like this.

<img src="/assets/images/tweezers-solder-steps.svg" alt="Three steps: melt solder on one pad, slide the part into the melted solder with tweezers, then solder the other end" width="520" height="640" style="width:100%;max-width:460px;height:auto">

1. **Melt a little solder on one pad only.** Leave the other pad flat.
2. **Pick up the part with the tweezers.** Hold it by its sides, not its metal ends.
3. **Melt that solder again** and slide the part into it, flat on the board.
4. **Take the iron away, and keep holding** until the solder sets. It takes a second or two.
5. **Check it's straight.** If not, melt the solder and nudge it.
6. **Solder the other end.** Touch the iron to the pad and the part together, then feed in the solder.
7. **Go back to the first end** and add a touch of fresh solder.

## Solder a small chip

The same idea, with more legs.

<img src="/assets/images/smd-chip-steps.svg" alt="Four steps: solder one corner leg, check every leg sits on its pad, solder the opposite corner, then do the rest" width="520" height="560" style="width:100%;max-width:460px;height:auto">

1. **Find leg 1.** A dot or a notch on the chip marks that end. Match it to the mark on the board.
2. **Put a little solder on one corner pad.**
3. **Melt it and slide that leg in.** Hold the chip with the tweezers.
4. **Look at every leg.** Each one should sit in the middle of its pad. This is your last easy chance to move it.
5. **Solder the opposite corner.** Now it can't wander off.
6. **Solder the rest,** one leg at a time.
7. **Redo the first leg** with a touch of fresh solder.

## Which way round?

| Part | Which way |
|---|---|
| Resistor | Either way |
| Small beige or brown capacitor | Either way |
| Diode | The band goes to the band on the board |
| LED | Check its data sheet. Makers mark them differently. You can also [test it with a multimeter](/guides/test-a-diode/) |
| Chip | The dot or notch matches the mark on the board |

## Check your work

1. **Look closely with a magnifying glass,** or zoom in with your phone. Each joint should be smooth and touch both the pad and the part.
2. **Look between the legs** for solder joining two that shouldn't be.
3. **Test it before you power it.** Use the beep setting on a multimeter. Two legs next to each other shouldn't beep, unless the board joins them on purpose. New to that? See [how to use a multimeter](/guides/how-to-use-a-multimeter/).

## What next?

Not sure which tweezers to pick up? See [straight or curved tweezers](/guides/straight-or-curved-tweezers/).

## If something isn't right

**Two legs are joined.** There's too much solder. Lay solder wick on top, press the iron on the wick, then lift both away together. Don't drag the wick sideways: it can pull a pad off.

**The part is standing on one end.** Hold it with the tweezers, melt the joint, and press it flat.

**The part sticks to the iron.** Clean the tip, and hold the part with the tweezers the whole time.

**The joint is a dull lump.** Heat it again with a touch of fresh solder.

**The solder won't stick to the pad.** Heat the pad first, not just the leg. If it still won't, the pad may be dirty.

## Where these facts come from

- Two-ended parts: [Joseph Eoff, soldering SMD passives](https://josepheoff.github.io/posts/howtosolder-11soldersmdpassive).
- Chips: [Joseph Eoff, soldering SMD chips](https://josepheoff.github.io/posts/howtosolder-13soldersmdic).
- Iron temperatures, measured at the tip: [Joseph Eoff, regular or lead-free](https://josepheoff.github.io/posts/howtosolder-15-regular-or-unleaded).
- Joined legs, and heating the pad first: [Adafruit, common problems](https://learn.adafruit.com/adafruit-guide-excellent-soldering/common-problems).
- Flux fumes and asthma: [Health and Safety Executive](https://www.hse.gov.uk/asthma/solderers.htm).
- Part sizes: [list of electronic packages](https://en.wikipedia.org/wiki/List_of_electronic_component_packaging_types).
