# Inkwell — Responsive Blog UI

> **DecodeLabs Full Stack Internship · Project 1**  
> Built with pure HTML5, CSS3, and Vanilla JavaScript — no frameworks.

---

## Overview

Inkwell is a responsive blog/news interface built as part of the DecodeLabs Full Stack Internship Program (Batch 2026). The project demonstrates mastery of responsive frontend fundamentals: semantic HTML5, CSS Grid + Flexbox layouts, mobile-first design, and basic JavaScript state management — all without any external frameworks or libraries.

---

## Project Structure

```
inkwell/
├── index.html   — Semantic HTML structure & content
├── style.css    — Design system, layout, components, responsive rules
├── app.js       — Interactivity, state management, event handling
└── README.md    — This file
```

---

## Features

| Feature | Details |
|---|---|
| Responsive layout | Mobile (< 480px), Tablet (< 768px), Desktop (≥ 1024px) |
| Sticky header | Scroll-aware shadow via JS, backdrop blur via CSS |
| Hamburger menu | Animated open/close, keyboard accessible |
| Search | Animated expand/collapse, filters cards by title + excerpt |
| Category filter | Pill-based tabs, combined with live search |
| Featured card | Spans full grid width, collapses to single column on mobile |
| Sidebar | Sticky on desktop, responsive grid on tablet |
| Subscribe modal | Email validation, focus trap, closes on backdrop/Escape |
| Newsletter widget | Inline email validation in sidebar |
| Toast notifications | Animated, auto-dismiss after 2.8s |
| Keyboard navigation | Escape closes overlays, Enter activates cards |
| Entrance animations | Staggered `fadeUp` on cards, shimmer on hero skeleton |

---

## Design System

### Color Palette
*(Per DecodeLabs 2025 UI/UX spec)*

| Token | Hex | Usage |
|---|---|---|
| `--mocha` | `#A5856E` | Primary brand, buttons, accents |
| `--mocha-dark` | `#6b4f38` | Hover states, headings |
| `--mocha-light` | `#f5ede6` | Backgrounds, tags |
| `--blue` | `#A0D4E0` | Card gradients, highlights |
| `--blue-dark` | `#2d7d8f` | Blue avatar, links |
| `--grey` | `#F2F0EA` | Page background |
| `--border` | `#e8e4dd` | All borders |
| `--text` | `#1a1714` | Body text, footer bg |
| `--text-muted` | `#7a7570` | Secondary text |

### Typography

| Role | Font | Weights |
|---|---|---|
| Display / Headings | Playfair Display | 400, 700 (+ italic) |
| Body / UI | DM Sans | 300, 400, 500 |

Fluid heading size via `clamp()`:
```css
font-size: clamp(1.75rem, 2.8vw, 2.6rem);
```

### Breakpoints

```css
/* Mobile-first — base styles target mobile */
@media (max-width: 1024px) { /* Tablet  — stack sidebar */ }
@media (max-width: 768px)  { /* Mobile  — hide nav links, show hamburger */ }
@media (max-width: 480px)  { /* Small   — tighten padding, single column */ }
```

---

## Layout Architecture

```
CSS Grid  →  macro (page-level)
Flexbox   →  micro (components: nav, cards, meta rows)
```

**Desktop:**
```
[ Header — sticky nav ]
[ Hero — 2-col grid ]
[ Category pills ]
[ Main: articles (1fr) | Sidebar (320px) ]
[ Footer — 4-col grid ]
```

**Mobile:**
```
[ Header — logo + hamburger ]
[ Slide-down mobile menu ]
[ Hero — stacked ]
[ Category pills — horizontal scroll ]
[ Articles — auto-fit grid ]
[ Sidebar — single column ]
[ Footer — single column ]
```

---

## Semantic HTML5 Landmarks

```html
<header>   — site header, sticky nav
<nav>      — primary navigation
<section>  — hero section
<main>     — primary content area
<section>  — articles section
<article>  — individual blog cards
<aside>    — sidebar widgets
<footer>   — site footer
```

Proper heading hierarchy: `h1` (hero) → `h2` (section titles) → `h3` (card titles, widget titles).

---

## JavaScript Modules (app.js)

All vanilla JS, `'use strict'` mode, no dependencies.

```
Sticky header      — scroll event → toggle .scrolled class
Hamburger          — toggle mobile menu, aria-expanded state
Search (desktop)   — animated expand, input → filterArticles()
Search (mobile)    — synced with desktop input state
Category filter    — click → set activeCat → filterArticles()
filterArticles()   — combines activeCat + activeSearch, toggles display
Card interactions  — click/keyboard → toast notification
Trending items     — click → toast
Tags               — click → active state + toast
Subscribe modal    — open/close, email validation, Escape key
Newsletter widget  — email validation, Enter key support
Toast              — show/auto-dismiss with CSS transition
```

---

## How to Run

No build step. No server required.

```bash
# Option 1 — just open the file
open inkwell/index.html

# Option 2 — local dev server (recommended to avoid font CORS issues)
npx serve inkwell
# or
python -m http.server 8080 --directory inkwell
```

Then visit `http://localhost:8080` in your browser.

---

## Accessibility

- Semantic HTML5 landmarks for screen readers
- `aria-label` on icon buttons
- `aria-expanded` on hamburger
- `aria-hidden` on decorative elements
- `aria-selected` on category tabs (`role="tablist"`)
- `role="dialog"` + `aria-modal` on subscribe modal
- `role="alert"` + `aria-live` on toast
- `:focus-visible` ring on cards
- Escape key closes all overlays
- Keyboard navigation on cards (Enter / Space)

---

## Pillars Met (per DecodeLabs spec)

| Pillar | Status |
|---|---|
| Strategy & Blueprint | ✅ Mobile-first, hierarchy-driven layout |
| Visual Design & 2025 Aesthetics | ✅ Mocha palette, Playfair + DM Sans, warm grounded feel |
| Semantic HTML5 foundation | ✅ All landmark elements used correctly |
| CSS Grid + Flexbox framework | ✅ Grid for macro, Flexbox for micro |
| JavaScript state & interactivity | ✅ Filter, search, modal, toast |
| Audit — accessibility | ✅ ARIA roles, keyboard nav, focus management |

---

## Author

**Shiv** — IIIT Manipur, B.Tech CSE (2027 Batch)  
DecodeLabs Full Stack Internship Program · Batch 2026
