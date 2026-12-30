---
layout: post
title: "Which Battery for a TP4056? Your Questions Answered"
description: "What size battery for a TP4056 charger, why 2,000 mAh is a safe choice, what happens if it's too small, and how to charge a smaller one safely."
date: 2026-12-28
permalink: /guides/tp4056-battery/
guide_topic: "Batteries"
categories: [guides]
tags: [tp4056, battery, esp32]
products:
  - B0DFKNT4RG
---

**Short answer:** one 3.7 V lithium battery, 2,000 mAh or bigger, with its own protection circuit. An 18650 from a known brand is an easy choice.

Building something? See [how to run an ESP32 from a battery](/guides/esp32-battery/).

**Jump to:** [Size](#size) · [Smaller batteries](#smaller-batteries) · [Types of battery](#types-of-battery) · [Charging](#charging) · [Safety](#safety)

## Size

### What does mAh mean?

It's how much the battery holds, like the size of a fuel tank. A 2,000 mAh battery can give 1,000 mA for about 2 hours, or 100 mA for about 20 hours.

### Why 2,000 mAh or more?

Because of how fast the charger fills it. Most TP4056 modules charge at 1 A (1,000 mA), whatever battery you connect. The module can't tell how big your battery is.

Battery makers often use **half the battery's size** as the normal charging speed. Half of 2,000 mAh is 1,000 mA, which is exactly 1 A.

| Battery | OK at 1 A? | 1 A is |
|---|---|---|
| 500 | No | 2 × its size |
| 1,000 | Check first | 1 × its size |
| 2,000 | Yes, for most | ½ its size |
| 3,000 | Yes | ⅓ its size |

Sizes are in mAh. "Check first" means only if the maker allows it.

You may see this written as "C". Charging a 2,000 mAh battery at 1 A is **0.5C**.

### Is 2,000 mAh a strict rule?

No, it's a safe guess for when you don't know. The maker's number always wins. Look on the battery's datasheet for **maximum charge current**. If it says 1 A or more, the battery is fine, even if it's smaller.

### Is there a "too big"?

No. A bigger battery is gentler to charge. It just takes longer.

### Does a bigger battery run my project for longer?

Yes. Double the mAh gives you about double the time.

## Smaller batteries

### What goes wrong if the battery is too small?

The charge goes in faster than the battery can take it.

- It gets hot.
- Some of the lithium builds up as metal inside, instead of being stored. That damage is permanent.
- It holds less and wears out sooner.
- At worst it can swell or catch fire.

It may seem fine the first few times. The damage builds up.

### Won't the protection circuit stop that?

Not reliably. It's there for bigger faults, like overcharging, running too flat or a short circuit. It doesn't know what charging speed your battery is made for.

### Can I charge a small battery with a TP4056?

Yes, if you slow the charger down. One tiny resistor on the module sets the speed. On a 1 A module it's 1.2k, usually marked **122**. Swap it for a bigger value:

| Resistor | Speed | Battery size |
|---|---|---|
| 10k | 130 mA | 260 mAh+ |
| 5k | 250 mA | 500 mAh+ |
| 3k | 400 mA | 800 mAh+ |
| 2k | 580 mA | 1,200 mAh+ |
| 1.2k (as sold) | 1,000 mA | 2,000 mAh+ |

The battery sizes are the same half-its-size guess as above. It's a very small part to solder. If you haven't done that before, buy a bigger battery, or a charger made for small ones.

## Types of battery

### 18650 or flat LiPo?

Both work.

- **18650:** a metal tube, a bit bigger than an AA. Tough, easy to swap, and most hold 2,000 to 3,500 mAh. Needs a holder.
- **Flat LiPo:** thin and light, with wires already on. Easier to damage, so don't bend or pierce it. Many are under 2,000 mAh, so check the size.

### Which batteries can't I use?

- **AA or AAA,** rechargeable or not. The charger isn't made for them.
- **LiFePO4,** marked 3.2 V. The TP4056 charges to 4.2 V, which is too much for them.
- **Battery packs of 7.4 V or more.** Those are two or more batteries in a row.
- **Anything swollen, dented or leaking.**

### Can I use two batteries?

- **In a row (series), no.** The TP4056 charges one 3.7 V battery only.
- **Side by side (parallel), better not.** If one is fuller than the other, a large current rushes between them when you join them. One bigger battery is simpler and safer.

### Protected or unprotected?

Get a protected one. Many TP4056 modules have protection too: look for **OUT+** and **OUT−** pads. Having both does no harm. Protected 18650s are slightly longer, so check they fit your holder.

### Why is that 9,900 mAh battery so cheap?

Because it isn't 9,900 mAh. Good 18650s hold up to around 3,500 mAh. A number far above that is made up, so don't trust the rest of the label either.

## Charging

### How long does it take?

At 1 A, roughly 3 hours for 2,000 mAh and 4 to 5 hours for 3,500 mAh. The last part is slower, because the charger eases off as the battery fills.

### How do I know it's full?

The light on the module changes. On many it goes from red to blue or green. The battery will read about 4.2 V.

### Can I leave it plugged in?

The charger stops by itself when the battery is full. Still, don't leave it charging while you're out or asleep, and use a hard surface that won't burn.

### Can I use my project while it charges?

Better not. The charger stops when the current gets low. If your project is drawing power too, it may never see that.

### Which USB plug should I use?

A normal 5 V one that can give at least 1 A. Most phone chargers can.

### Why does the module get hot?

It turns spare voltage into heat, mostly at the start. That's normal. The **battery** getting hot isn't: unplug it.

### Can I charge it in the cold?

Not below 0°C. It looks like it's charging normally, but the battery is being damaged inside. Between 10°C and 30°C is best. Most modules don't check the battery's temperature, so that's up to you.

## Safety

### What if it gets hot, swells or smells?

Unplug the charger. If it's safe to, move the battery outside, away from anything that burns, and don't use it again. If it smokes or catches fire, get out and call 999.

### How do I store one?

About half full (around 3.8 V), somewhere cool and dry. Don't store it completely full or empty. Cover the ends so nothing metal can touch both.

### How do I throw one away?

Never in a household bin, as they can catch fire in bin lorries. Many supermarkets and shops that sell batteries take them back. If it's swollen or damaged, ask your council's recycling centre first.

## Where these facts come from

- Charging speeds and the 4.2 V limit: the TP4056 datasheet.
- Normal charging speed, storage and temperature: Battery University on [charging](https://batteryuniversity.com/article/bu-409-charging-lithium-ion), [cold and heat](https://batteryuniversity.com/article/bu-410-charging-at-high-and-low-temperatures) and [storage](https://batteryuniversity.com/article/bu-702-how-to-store-batteries).
- Throwing batteries away: [GOV.UK](https://www.gov.uk/guidance/consumer-products-recycling-batteries-and-electrical-waste).
