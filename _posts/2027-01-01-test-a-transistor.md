---
layout: post
title: "How to Test a Transistor With a Multimeter"
description: "Is that transistor any good? Push its three legs into the meter, read one number, and see green or yellow. With the 2N2222 as the example."
date: 2027-01-01
permalink: /guides/test-a-transistor/
guide_topic: "Multimeters"
categories: [guides]
tags: [multimeter, transistor]
products:
  - B07WYQHCY5
  - B08P55R959
  - B0DRW6P848
---

A transistor is a tiny switch with three legs. When it breaks it looks exactly the same as before, which is rude.

Your meter has a tester for them built in. It takes about ten seconds.

**You need:** a [UNI-T UT89X](/shop/uni-t-ut89x-digital-multimeter-professional-tester-true-rms-ac-dc-1000v-20a/) or [UT89XD](/shop/uni-t-ut89xd-digital-multimeter-professional-tester-true-rms-acdc-1000v-20a-volt/), and a small transistor with legs. We use a [2N2222](/shop/2n2222-npn-transistor-to-92-package-30v-800ma-linear-amplification-and-switching/).

## Test it

1. Take the transistor **out of its circuit**.
2. Unplug both probes from the meter.
3. Turn the dial to **hFE**.
4. Find the ring of small holes near the buttons. One half says **NPN**, the other **PNP**. A 2N2222 is **NPN**.
5. Push the three legs into the holes marked **E**, **B** and **C**.
6. Read the number.

## Which leg is which?

The middle leg of a 2N2222 is **B**. The outside two are **E** and **C**, but makers don't agree which is which. So:

1. Try it one way round and note the number.
2. Turn it round and try again.
3. **The bigger number is the right way.** Now you know which leg is E and which is C.

## What the number means

It's called the **gain**: how much the transistor boosts a small current.

| Light | Number | What it means |
|---|---|---|
| Green | Over 50 | Good |
| Yellow | 50 or less | Weak, or in the wrong holes |

A 2N2222 is often between 100 and 300. It doesn't need to match a friend's. Two from the same bag can be quite different.

## If something isn't right

**The number is zero or very low.** Turn it round, then try the other half of the ring. Still low both ways? It's probably broken.

**The legs won't stay in.** Straighten them, and push them in a little further.

**It's too big for the holes.** Large power transistors don't fit, and this test doesn't suit them.

**What about a MOSFET?** This test doesn't work on those, even though they look the same.

## Where these facts come from

- The meter: UNI-T's [manual for the UT89X and UT89XD](https://meters.uni-trend.com/product/ut89x-series/).
- 2N2222 gain and legs: [onsemi PN2222 data sheet](https://www.onsemi.com/pdf/datasheet/pn2222t-d.pdf) and [P2N2222A data sheet](https://www.onsemi.com/pdf/datasheet/p2n2222a-d.pdf), which has its legs the other way round.
