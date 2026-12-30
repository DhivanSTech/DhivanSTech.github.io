---
layout: post
title: "How to Remove Supports from a 3D Print Cleanly"
description: "Take supports off a 3D print without marks. Pull, trim with flush cutters, then smooth. Plus slicer settings that make supports come off easily."
date: 2026-12-28
permalink: /guides/remove-3d-print-supports/
guide_topic: "3D printing"
categories: [guides]
tags: [3d-printing, supports, flush-cutters]
products:
  - B0HTVLQMNG
  - B0HTVQNYYT
  - B0HTVL12K1
---

**Pull off what you can by hand, cut off what's left, then smooth the marks.** Don't cut everything in one go close to the print.

**They won't come off?** See [stuck supports](#stuck-supports). **Want it easier next time?** Change [these settings](#settings-that-make-it-easier).

<img src="/assets/images/remove-supports.svg" alt="First cut away from the print, then cut again with the flat side of the cutters against the print" width="520" height="640" style="width:100%;max-width:440px;height:auto">

## Before you start

- **Wear safety glasses.** Bits of support are sharp and fly off when you cut them.
- **Let the print cool down.**
- **Look at which bits are support.** Check the picture in your slicer so you don't cut the real part.

## Take them off

1. **Loosen them by hand.** Wiggle the biggest pieces gently. Lots of supports snap off in one piece.
2. **Cut up what's left.** Use flush cutters to split big supports into small pieces. Leave a few millimetres on the print.
3. **Pull the pieces off,** away from the print.
4. **Trim the last bits.** Put the **flat side** of the cutters against the print and cut. Take off a little at a time.
5. **Smooth the marks.** Use a [deburring tool](/guides/deburring-tool/) on edges, and sandpaper on flat areas.

## Using our flush cutters

Our [flush cutters](/shop/dst-flush-cutters-small-side-cutters-for-3d-printer-filament-supports-and-wire/) have one flat side, so they cut level and don't leave a stump.

| Side facing the print | What you get |
|---|---|
| Flat side | A level cut |
| Angled side | A small stump |

- They open by themselves after each cut.
- The jaws open 7 mm. Nibble at anything thicker.
- They're for plastic, and for soft copper wire up to 1 mm. **Don't cut steel wire,** it chips the blades.
- **Don't twist them** to break something off. Cut, or pull.

They're also good for cutting the end of your filament square, so it loads easily.

## Stuck supports

**In a small gap.** Use needle-nose pliers or tweezers. Grip the support, not the print.

**Inside a hole.** Break it up from the middle, then pull the pieces out.

**Joined solid to the print.** The gap in your slicer was too small. Trim it level, then sand it.

**The print starts to crack.** Stop pulling. Cut the support into smaller pieces first.

**White marks on the plastic.** It was bent or stressed there. Cut more and pull less next time.

## Settings that make it easier

| Setting in your slicer | Try |
|---|---|
| Support type | Tree or organic |
| Top gap (Z distance) | A bit bigger |
| Side gap (XY distance) | A bit bigger |
| Pattern spacing | Wider |

- **Top gap** matters most. Prusa suggests 50 to 75% of your layer height, so 0.1 to 0.15 mm for 0.2 mm layers.
- Too big a gap makes the surface above it droop. Change it a little at a time.
- **Turn the model round** before you print. Often you can avoid supports completely.

## Where these facts come from

Prusa's [support settings guide](https://help.prusa3d.com/article/support-material_1698), and the sizes on our own cutters' listing.
