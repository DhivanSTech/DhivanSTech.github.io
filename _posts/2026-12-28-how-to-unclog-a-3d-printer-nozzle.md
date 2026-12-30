---
layout: post
title: "How to Unclog a 3D Printer Nozzle"
description: "Clear a blocked 3D printer nozzle with a needle, then a cold pull. Temperatures for PLA and PETG, and how to stop it clogging again."
date: 2026-12-28
permalink: /guides/unclog-3d-printer-nozzle/
guide_topic: "3D printing"
categories: [guides]
tags: [3d-printing, nozzle]
products:
  - B0HTVQMC8R
  - B0HTVQNYYT
---

Most clogs clear with a thin needle and a bit of heat. If that doesn't do it, a **cold pull** usually will. You rarely need to take anything apart.

**Some filament still coming out?** Go to [the cold pull](#2-cold-pull). **Nothing coming out?** Start with [the needle](#1-needle).

## Is it really clogged?

Heat the nozzle and push some filament through.

| What you see | What it means |
|---|---|
| Straight, steady strand | Not clogged |
| Thin, or curls to one side | Partly clogged |
| Nothing comes out | Fully clogged |
| Extruder clicks | It's pushing against something |

**If the filament is worn away where the gears grip it,** cut that bit off and load it again before you blame the nozzle.

## Before you start

- **It's hot.** The nozzle will burn you. Wear heat-proof gloves and keep your face away.
- **Hot plastic can spit out** when a clog lets go. Wear safety glasses.
- **Check your printer's highest safe temperature.** If the white tube inside goes all the way down to the nozzle, stay at 240°C or below.
- **Look at your printer's own guide first.** Some have their own steps for this.

<img src="/assets/images/unclog-nozzle.svg" alt="A needle pushed up into the nozzle from below, and a cold pull lifting the clog out of the top" width="520" height="560" style="width:100%;max-width:440px;height:auto">

## 1. Needle

Pick a needle **one size smaller than your nozzle**. It should slide in without force.

| Nozzle | Needle |
|---|---|
| 0.2 mm | Too tight for most, go to the cold pull |
| 0.25 mm | 0.2 mm |
| 0.3 mm | 0.25 mm |
| 0.4 mm | 0.35 mm |

Our [nozzle needles](/shop/dst-3d-printer-nozzle-cleaning-needles-10-stainless-steel-needles-in-5-sizes-0/) come in 0.2 to 0.4 mm.

1. **Raise the nozzle** so you can get underneath.
2. **Heat it** a little above your normal printing temperature: about 220 to 240°C for PLA, or 250 to 260°C for PETG.
3. **Wait two minutes** so the clog softens.
4. **Push the needle up from below,** about 1 to 2 cm. Move it gently up and down.
5. **Take the needle out.** Never load filament while it's in there.
6. **Push filament through** until it comes out straight and clean.

Never force it. A bent needle can snap off inside, and scraping can widen the hole.

## 2. Cold pull

The needle breaks up a clog, but bits can stay inside. A cold pull takes them out. It works best with **PLA**, even if you were printing something else.

**Coated nozzle?** Check with its maker first, as a cold pull can take the coating off some.

1. **Heat the nozzle** to about 220 to 250°C, but not above your printer's limit.
2. **Push PLA in by hand** until it flows out of the nozzle.
3. **Turn the heat off** and keep pushing gently until nothing more comes out.
4. **Let it cool** right down.
5. **Heat it to about 85°C.**
6. **Pull the filament out of the top,** slowly and steadily.
7. **Look at the tip.** It should be the shape of the inside of the nozzle.

**Dark bits on the tip?** That's the clog. Cut the end off and do it again until it comes out clean.

**Snaps?** It was too cold: try 5 to 10°C warmer. **Stretches and leaves a string?** It was too warm: try 5 to 10°C cooler.

## Still blocked?

- **The clog may be higher up,** in the tube above the nozzle. A new nozzle won't fix that. Follow your printer's guide to take the hot end apart.
- **The nozzle may be worn out.** Brass ones are cheap, so swap it. Filled filaments, like carbon fibre and glow in the dark, wear brass quickly.
- **Changed the nozzle?** Set your first layer height again.

## Clean the outside

Do this while the plastic is soft. A blob on the outside can drag across your print.

- **With a brass brush:** heat the nozzle, then **turn the printer off at the wall** before you brush. Brass carries electricity, and touching the heater or sensor wires can damage the printer.
- **With a silicone brush:** silicone doesn't carry electricity, so it can't short the wires. There's one on our [scraper](/shop/dst-3d-printer-scraper-with-nozzle-brush-sk5-steel-blade-build-plate-scraper/).

Either way, brush gently and stay away from the wires.

## How to stop it happening again

- **Keep filament dry.** Damp filament bubbles and pops in the nozzle.
- **Keep it clean.** Dust on the filament ends up in the nozzle.
- **Changing to a cooler filament?** Push it through at the hotter one's temperature first, so nothing is left behind.
- **Printing PLA in a closed printer?** Open the door or lid. If it gets too warm, the filament softens too early and jams. This is called **heat creep**.
- **Check the small fan on the hot end** is spinning. It stops heat creep too.
- **Use a 0.6 mm nozzle** for filled filaments. The bits block small holes.

## Where these facts come from

- Needle and cold pull steps: Prusa's guides to [clogged nozzles](https://help.prusa3d.com/article/clogged-nozzle-hotend-mk3s-mk2-5s_2008) and [cold pulls](https://help.prusa3d.com/article/cold-pull-mk3s-mk2-5s_2075).
- Temperatures and causes: Bambu Lab on [cold pulls](https://wiki.bambulab.com/en/x1/maintenance/what-is-cold-pull-and-how-to-perform-it) and [heat creep](https://wiki.bambulab.com/en/filament-acc/filament/heat-creep).
