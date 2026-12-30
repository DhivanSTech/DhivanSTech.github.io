---
layout: default
title: DhivanSTech
description: "Electronics parts, tools and test equipment for makers: ESP32 boards, sensors, LED strips, 3D printer tools and multimeters. Sold by DST on Amazon UK."
---

<div class="home-page">
  <section class="home-hero">
    <div class="home-hero-copy">
      <a class="home-brand-mark" href="/" aria-label="DhivanSTech home">
        <span class="home-brand-mark__full">DhivanSTech</span>
      </a>
      <h1>Maker components. No mystery parts.</h1>
      <p>
        Curated electronics parts, tools, and test equipment with practical notes,
        clear specs, and Amazon availability for serious DIY builds.
      </p>
      <div class="home-actions">
        <a class="home-btn home-btn--primary" href="/shop/">Browse Shop</a>
        <a class="home-btn home-btn--secondary" href="/compare/">Compare Products</a>
      </div>
    </div>
    <div class="home-hero-panel" aria-label="Site focus">
      <div>
        <span>Catalogue</span>
        <strong>{{ site.data.catalog | size }}</strong>
      </div>
      <div>
        <span>Focus</span>
        <strong>Components</strong>
      </div>
      <div>
        <span>Fulfilment</span>
        <strong>Amazon</strong>
      </div>
    </div>
  </section>

  <section class="home-value-strip" aria-label="Why use DhivanSTech">
    <div>
      <strong>Clear About Testing</strong>
      <span>A tick next to a spec means we tested it ourselves.</span>
    </div>
    <div>
      <strong>Stock-Aware Picks</strong>
      <span>Prices and availability surfaced where they matter.</span>
    </div>
    <div>
      <strong>Picked for Builds</strong>
      <span>Parts chosen for real projects, not filler listings.</span>
    </div>
  </section>

  <section class="home-section">
    <div class="home-section-heading">
      <h2>Featured Products</h2>
      <a href="/shop/">View all</a>
    </div>
    <div class="home-featured-grid">
      {% assign featured_count = 0 %}
      {% assign featured_seen = "|" %}
      {% for asin in site.data.sync.best_sellers %}
        {% assign product = site.data.catalog | where: "asin", asin | first %}
        {% assign featured_key = "|" | append: product.slug | append: "|" %}
        {% if product.in_stock and featured_count < 4 %}{% unless featured_seen contains featured_key %}
          {% assign featured_seen = featured_seen | append: product.slug | append: "|" %}
          {% assign featured_count = featured_count | plus: 1 %}
          <article class="home-product-card">
            <a href="{{ product.page_url | relative_url }}" class="home-product-image">
              <img src="{{ product.image }}" alt="" loading="lazy" onerror="this.src='/assets/images/products/placeholder.svg'">
            </a>
            <div class="home-product-body">
              {% if product.category %}
                <a class="home-product-category" href="/shop/?category={{ product.category }}">{{ product.category | replace: '-', ' ' }}</a>
              {% endif %}
              <h3><a href="{{ product.page_url | relative_url }}">{{ product.title }}</a></h3>
              <div class="home-product-meta">
                <strong>{{ product.price | default: "Check price" }}</strong>
                <span class="home-stock home-stock--in">In stock</span>
              </div>
            </div>
          </article>
        {% endunless %}{% endif %}
      {% endfor %}
    </div>
  </section>

  <section class="home-section">
    <div class="home-section-heading">
      <h2>Shop by Category</h2>
    </div>
    <div class="home-category-grid">
      {% for category in site.data.categories %}
        <a class="home-category-card" href="/shop/?category={{ category.id }}">
          <span>{{ category.label }}</span>
          <small>Browse {{ category.label | downcase }}</small>
        </a>
      {% endfor %}
    </div>
  </section>

  <section class="home-section">
    <div class="home-section-heading">
      <h2>Latest Guides</h2>
      <a href="/guides/">All guides</a>
    </div>
    <div class="home-post-list">
      {% for post in site.posts limit:3 %}
        <article class="home-post-card">
          <time datetime="{{ post.date | date_to_xmlschema }}">{{ post.date | date: "%b %-d, %Y" }}</time>
          <h3><a href="{{ post.url | relative_url }}">{{ post.title }}</a></h3>
          {% if post.excerpt %}
            <p>{{ post.excerpt | strip_html | truncate: 150 }}</p>
          {% endif %}
        </article>
      {% endfor %}
    </div>
  </section>
</div>
