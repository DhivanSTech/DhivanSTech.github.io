---
layout: post
title: "How to Replace a 3D Printer Endstop Switch"
description: "Replace a 3D printer endstop with a D2F-01 microswitch. Which legs to use, a wiring picture, and how to test it safely in Marlin or Klipper."
date: 2026-12-28
permalink: /guides/3d-printer-endstop/
redirect_from: /projects/2026-06-20-3d-printer-endstop-swap/
guide_topic: "3D printing"
categories: [guides]
tags: [3d-printing, microswitch, multimeter]
products:
  - B0DFKGHT16
  - B07WYQHCY5
---

An endstop is the small switch that tells your printer it has reached the end of an axis. If homing has become unreliable, a worn switch is one possible cause.

**Know what you need?** Go to [the wiring](#wire-it). **Already fitted?** [Test it before you home](#test-it-before-you-home).

## Check the switch will fit

Our [D2F-01](/shop/d2f-01-3d-printer-microswitch-for-klicky-probe-bed-levelling-limit-switches-fila/) has a **button on top and no lever**. Look at your old switch first:

| Your old switch | Use a D2F-01? |
|---|---|
| Same size, button on top | Yes |
| Same size, metal lever | No, get a D2F-01**L** |
| Larger, or different holes | No, it won't line up |

The holes are 6.5 mm apart and take M2 screws.

Not sure which type to buy? See [D2F-01 vs D2F-5L]({% post_url 2026-09-03-d2f-01-vs-d2f-5l-which-microswitch-for-your-3d-printer-endstop %}).

## The three legs

| Leg | Marked | What it does |
|---|---|---|
| Common | C | Always used |
| Normally open | NO | Joins C when **pressed** |
| Normally closed | NC | Joins C when **not pressed** |

NO is the middle leg.

**Check with a multimeter:** set it to continuity (the beep). Touch C and NC. It should beep, and stop when you press the button.

## Wire it

<img src="/assets/images/endstop-wiring.svg" alt="Endstop switch wiring: C to GND and NC to the signal pin on the printer board. NO is not used" width="520" height="560" style="width:100%;max-width:440px;height:auto">

| Switch | Printer board |
|---|---|
| C | GND |
| NC | Signal (S) |
| NO | Not used |

1. Turn the printer off and unplug it.
2. Take a photo of the old wiring.
3. Check which contact the old switch used, **NC or NO**, and use the same one. Then you won't need to change any settings.
4. Solder the two wires on. Keep the iron at 300 °C or less and take no more than 3 seconds for each leg.
5. Cover each joint so they can't touch.
6. Screw the switch in gently. Omron says 0.1 N·m at most, which is barely more than finger tight.
7. Leave a little slack in the wire and tie it down, so the moving parts don't pull on the joints.

**Some plugs have a third pin, V or VCC.** Leave it empty. Joining it to GND can damage the board.

**Why NC is safer:** if a wire breaks, the printer thinks the switch is pressed and stops. With NO, the printer can't tell that the wire is broken, and it can crash into the end.

## Test it before you home

Do this with the axis away from the switch. Send the command from your printer's console:

| Firmware | Command |
|---|---|
| Marlin | `M119` |
| Klipper | `QUERY_ENDSTOPS` |

1. Send it without touching the switch. It should say **open**.
2. Hold the switch down and send it again. It should say **TRIGGERED**.
3. Only home the printer once both are right. Keep your hand near the power switch the first time.

## If something isn't working

**It's the wrong way round (TRIGGERED when not pressed).** You've used the other contact. Move the wire from NO to NC, or the other way. You can also change the setting:

- **Klipper:** add `!` in front of the pin in `endstop_pin`, or take it away if it's there.
- **Marlin:** change that axis's `ENDSTOP_HIT_STATE` setting, for example `X_MIN_ENDSTOP_HIT_STATE`.

**It never changes.** Check the plug is in the right socket, then check the switch with a multimeter. In Klipper, the pin may also need `^` in front of it.

**It changes at random.** Check for a loose joint or a damaged wire. Wiggle the wire while you send the command.

**The axis stops in a different place.** The new switch may press slightly earlier or later. On the Z axis, set your bed level and nozzle height again before printing.

## Where these facts come from

- Legs, soldering, screws and sizes: Omron's [D2F datasheet](https://omronfs.omron.com/en_US/ecb/products/pdf/en-d2f.pdf).
- Marlin: [M119](https://marlinfw.org/docs/gcode/M119.html) and [endstop settings](https://marlinfw.org/docs/settings/endstops.html).
- Klipper: [configuration checks](https://www.klipper3d.org/Config_checks.html).
