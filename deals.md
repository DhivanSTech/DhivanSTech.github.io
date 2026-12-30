---
layout: page
title: Deals
description: "Today's offers and price drops on DST electronics parts, tools and test equipment on Amazon UK, with 90-day low prices marked."
permalink: /deals/
---

{% assign drops = site.data.price_changes | where: "direction", "drop" %}

<p class="shop-intro">Offers running on Amazon now, plus price drops and 90-day lows. Amazon prices can change after our last check.</p>

{% assign today = site.time | date: "%Y-%m-%d" %}
{% capture offer_rows %}
  {% for offer in site.data.sync.offers %}
    {% if offer.ends >= today %}
      {% assign buy = "" | split: "" %}
      {% for asin in offer.buy %}{% assign p = site.data.catalog | where: "asin", asin | first %}{% if p.in_stock %}{% assign buy = buy | push: p %}{% endif %}{% endfor %}
      {% assign save_on = "" | split: "" %}
      {% for asin in offer.save_on %}{% assign p = site.data.catalog | where: "asin", asin | first %}{% if p.in_stock %}{% assign save_on = save_on | push: p %}{% endif %}{% endfor %}
      {% if buy.size > 0 and save_on.size > 0 %}
      {% assign first_buy = buy | first %}
      <article class="deal-row">
        <div>
          <strong>{% if offer.min_qty > 1 %}Buy any {{ offer.min_qty }}, save {{ offer.percent_off | round }}%{% else %}{{ offer.percent_off | round }}% off when bought together{% endif %}</strong>
          {% if offer.min_qty > 1 %}
          <span>{% for p in save_on %}<a href="{{ p.page_url | relative_url }}">{{ p.title }}</a>{% if p.variant != "" %} ({{ p.variant }}){% endif %}{% unless forloop.last %}<br>{% endunless %}{% endfor %}</span>
          {% else %}
          <span>Buy: {% for p in buy %}<a href="{{ p.page_url | relative_url }}">{{ p.title }}</a>{% if p.variant != "" %} ({{ p.variant }}){% endif %}{% unless forloop.last %} or {% endunless %}{% endfor %}<br>
          Get {{ offer.percent_off | round }}% off: {% for p in save_on %}<a href="{{ p.page_url | relative_url }}">{{ p.title }}</a>{% if p.variant != "" %} ({{ p.variant }}){% endif %}{% unless forloop.last %} or {% endunless %}{% endfor %}</span>
          {% endif %}
        </div>
        <div class="deal-prices"><span>Ends</span><strong>{{ offer.ends | date: "%-d %b" }}</strong></div>
        <a href="{{ first_buy.amazon_url }}" class="btn-buy-now" target="_blank" rel="noopener noreferrer">Amazon</a>
      </article>
      {% endif %}
    {% endif %}
  {% endfor %}
{% endcapture %}
{% if offer_rows contains "deal-row" %}
<h2>Offers On Now</h2>
<div class="deals-list">{{ offer_rows }}</div>
{% endif %}

{% if drops and drops.size > 0 %}
<h2>Price Drops</h2>
<div class="deals-list">
  {% for drop in drops %}
  {% assign product = nil %}
  {% for item in site.data.catalog %}
    {% if item.asin == drop.asin %}
      {% assign product = item %}
      {% break %}
    {% endif %}
  {% endfor %}
  {% if product and product.in_stock %}
  <article class="deal-row">
    <div>
      <a href="{{ product.page_url | relative_url }}">{{ product.title }}</a>
      {% if product.variant %}<span>{{ product.variant }}</span>{% endif %}
    </div>
    <div class="deal-prices">
      <span>{{ drop.currency }} {{ drop.old_price }}</span>
      <strong>{{ drop.currency }} {{ drop.new_price }}</strong>
    </div>
    <a href="{{ product.amazon_url }}" class="btn-buy-now" target="_blank" rel="noopener noreferrer">Amazon</a>
  </article>
  {% endif %}
  {% endfor %}
</div>
{% endif %}

<h2>Lowest Seen</h2>
<div class="deals-list">
  {% assign low_items = site.data.catalog | where: "in_stock", true | sort: "lowest_90d" %}
  {% for product in low_items limit: 24 %}
    {% if product.lowest_90d %}
    <article class="deal-row">
      <div>
        <a href="{{ product.page_url | relative_url }}">{{ product.title }}</a>
        {% if product.variant %}<span>{{ product.variant }}</span>{% endif %}
      </div>
      <div class="deal-prices">
        <span>Current {{ product.price }}</span>
        <strong>90-day low {{ product.currency }} {{ product.lowest_90d }}</strong>
      </div>
      <a href="{{ product.amazon_url }}" class="btn-buy-now" target="_blank" rel="noopener noreferrer">Amazon</a>
    </article>
    {% endif %}
  {% endfor %}
</div>
