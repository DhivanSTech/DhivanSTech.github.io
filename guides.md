---
layout: page
title: Guides
description: "Simple guides for ESP32, LEDs, batteries, sensors, 3D printers and multimeters. Wiring pictures, code and fixes."
permalink: /guides/
redirect_from:
  - /projects/
  - /projects/2026-03-30-bench-power-supply-build/
---

<p class="shop-intro">Simple guides with pictures, code and fixes.</p>

{% assign setup = site.pages | where_exp: "p", "p.guide_topic" %}
{% assign all_guides = site.posts | where_exp: "p", "p.guide_topic" | concat: setup %}
{% assign topics = "ESP32 and LEDs,ESP32 and screens,3D printing,Batteries,Sensors,Multimeters,Wiring and tools,Board setup" | split: "," %}
{% for topic in topics %}
{% assign guides = all_guides | where: "guide_topic", topic %}
{% if guides.size > 0 %}
<h2>{{ topic }}</h2>
<div class="guide-list">
  {% for guide in guides %}
  <a href="{{ guide.url | relative_url }}" class="guide-card">
    <h3>{{ guide.title }}</h3>
    <p>{{ guide.description }}</p>
  </a>
  {% endfor %}
</div>
{% endif %}
{% endfor %}
