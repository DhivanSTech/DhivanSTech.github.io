---
layout: post
title: "D2F-01 vs D2F-5L: Which Microswitch for Your 3D Printer Endstop?"
description: "D2F-01 or D2F-5L for a 3D printer endstop? One has gold contacts for tiny signals, the other silver for 5A loads. Which one to buy, and why."
date: 2026-09-03
guide_topic: "3D printing"
categories: [guides]
tags: [3d-printing, microswitch]
products:
  - B0DFKGHT16
  - B0DBGPD14M
---

**Use the D2F-01.** It's made for tiny signals, like the ones a 3D printer endstop or probe uses. The D2F-5L is made for much bigger currents.

**One catch:** our D2F-01 has a button and no lever. If your printer pushes the switch by its lever, you need a **D2F-01L**.

## The differences

| | [D2F-01](/shop/d2f-01-3d-printer-microswitch-for-klicky-probe-bed-levelling-limit-switches-fila/) | [D2F-5L](/shop/omron-japan-d2f-5l-3d-printer-microswitch-for-klicky-probe-bed-levelling-limit-s/) |
|---|---|---|
| Made for | Small signals | Bigger loads |
| Contacts | Gold | Silver |
| Smallest current | **1 mA** | **100 mA** |
| Most it can switch | 0.1 A at 30 V DC | 5 A at 250 V AC |
| Pressed by | Button | Lever |

They're the same size, with the same screw holes: M2, 6.5 mm apart.

## Why the smallest current matters

A printer board only sends a tiny current through the endstop, often less than 1 mA. The D2F-5L needs about 100 mA to work reliably. With less, it may work at first and then start to miss presses.

Gold contacts cope much better with small currents. That's why Omron makes the D2F-01, and says an ordinary switch may make a poor contact in this kind of circuit.

## Which one for which job?

| Job | Buy |
|---|---|
| Endstop on a printer board | D2F-01 |
| Klicky probe | D2F-01 |
| Filament sensor | D2F-01 |
| Button for an ESP32 or Arduino | D2F-01 |
| Switching 100 mA to 5 A directly | D2F-5L |

For a Klicky probe, check whether its parts list asks for a button or a lever.

## Questions

**My printer already has a D2F-5L. Should I change it?** Not if it works. If it starts missing presses, use a gold-contact switch when you replace it.

**What do the letters mean?** `-01` means gold contacts for small signals. `-5` means up to 5 A. `L` means it has a lever.

**How do I fit it?** See [how to replace a 3D printer endstop switch](/guides/3d-printer-endstop/).

## Where these facts come from

Omron's [D2F datasheet](https://omronfs.omron.com/en_US/ecb/products/pdf/en-d2f.pdf). The part about small signals is under "Using Micro Loads".
