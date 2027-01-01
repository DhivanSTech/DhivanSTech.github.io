---
layout: post
title: "Is Your 3D Printer Bed Really 60 °C? Check It"
description: "Prints not sticking in the corners? Measure the real bed temperature with a multimeter and its temperature probe, then change one setting."
date: 2027-01-01
permalink: /guides/check-3d-printer-bed-temperature/
guide_topic: "Multimeters"
categories: [guides]
tags: [multimeter, 3d-printing]
products:
  - B07WYQHCY5
  - B0HTVPMTKF
---

Your printer says the bed is 60 °C. It measures that from underneath, so the top can be cooler. Corners are often the worst.

If your prints lift at the edges, this is worth five minutes.

**You need:** the [UNI-T UT89X](/shop/uni-t-ut89x-digital-multimeter-professional-tester-true-rms-ac-dc-1000v-20a/), which comes with a temperature probe, and some masking tape. The UT89XD doesn't measure temperature.

**Hot bed, hotter nozzle.** Move the nozzle up and well out of the way, and hold the probe by its wire.

## Set up the probe

1. Unplug the normal probes.
2. Turn the dial to **°C/°F**.
3. Plug in the temperature probe: **+** into the socket marked **V** and **Ω**, **−** into **COM**.
4. The number should be close to your room temperature. If it's in °F, press **SEL**.

## Measure the bed

1. Set the bed to **60 °C** and the nozzle to off.
2. When the printer says it's ready, **wait ten more minutes**. The top takes longer to warm up. Good time for a biscuit.
3. Tape the tip of the probe flat to the **middle** of the bed.
4. Wait for the number to stop moving, then write it down.
5. Do the same near each **corner**.

## What to do with the numbers

| What you find | Try this |
|---|---|
| Middle is close to 60 °C | Nothing. It's fine |
| Middle is a few degrees low | Add the difference. If it's 4 °C low, set 64 °C |
| Corners are much colder | Warm up for longer, print in the middle, and keep draughts away |

Don't go over the highest bed temperature your printer allows.

**Still not sticking?** Clean the plate next. And if it sticks too well, here's [how to get a print off the bed](/guides/remove-3d-print-from-bed/).

## If something isn't right

**It says OL.** The probe isn't plugged in properly.

**The number goes down as it warms up.** The two plugs are the wrong way round. Swap them.

**Can I check the nozzle too?** No. The probe in the box is only for up to 230 °C, and nozzles go hotter than that.

## Where these facts come from

- The meter: UNI-T's [manual for the UT89X and UT89XD](https://meters.uni-trend.com/product/ut89x-series/).
