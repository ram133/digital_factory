#!/usr/bin/env python3
"""
Digital Factory — Autonomous Product Innovator (Free Only)

Generates new digital products and categories daily.
Each product now includes:
  1. Sales page  (HTML)  — payment instructions
  2. Real deliverable (Markdown) — the actual product content

Payment method is STRICTLY limited to listing PayPal email + phone number.
No payment buttons, no payment links, no third-party processors.
No paid APIs or paid services of any kind.
"""

import json
import random
import os
from datetime import datetime

PRODUCTS_DIR = "products"
os.makedirs(PRODUCTS_DIR, exist_ok=True)

CATEGORIES = [
    "PWA Tool",
    "Guam Resource",
    "AI Workflow",
    "Prompt Pack",
    "Automation Kit",
    "Digital Template",
    "Micro SaaS Starter",
    "Content System",
    "Agent Toolkit",
    "Local Business Asset",
]

NICHE_TOPICS = [
    "Local Service Directory",
    "Audio Binaural Generator",
    "Task Automation Engine",
    "Quantum Mind Map",
    "SaaS Payment Interface",
    "Daily AI Signal Digest",
    "Referral Growth Dashboard",
    "One-Click Content Calendar",
    "Personal AI Agent Starter",
    "Guam Tourism Mini Guide",
    "Prompt Library for Builders",
    "Cross-Post Automation Pack",
    "Lead Magnet Generator",
    "Simple CRM Spreadsheet System",
    "Habit Tracker PWA",
    "Niche Landing Page Kit",
    "Telegram Bot Starter",
    "Free-to-Paid Funnel Template",
    "SEO Content Brief Generator",
    "Affiliate Deal Tracker",
]

PAYPAL_EMAIL = "crh2509@icloud.com"
PHONE_NUMBERS = "+1 (671) 456-6963"


def build_product_content(category: str, topic: str, title: str) -> str:
    """Create a real, usable Markdown deliverable from free templates only."""
    today = datetime.now().strftime("%Y-%m-%d")

    # Category-specific structure
    if category in ("Prompt Pack", "AI Workflow", "Agent Toolkit"):
        body = f"""## Ready-to-use prompts & workflow

### Core prompt
```
You are an expert assistant focused on {topic}.
Goal: produce clear, actionable output that a non-expert can use immediately.
Constraints: stay practical, avoid fluff, give concrete next steps.
```

### Step-by-step workflow
1. Clarify the exact outcome you need from {topic}.
2. Paste the core prompt above into your AI tool of choice (Grok, Claude, local model, etc.).
3. Add your specific context or data after the prompt.
4. Ask for 3 variations, then pick the strongest.
5. Refine once with: "Make this more specific and ready to implement today."

### Bonus variations
- **Short version** — one-paragraph output only.
- **Checklist version** — turn the result into a 7-item action list.
- **Email version** — rewrite as a ready-to-send message.

### How to customize
Replace any placeholder in brackets with your own details. Keep the structure; change the examples.
"""

    elif category in ("Digital Template", "Content System", "Automation Kit"):
        body = f"""## Template structure for {topic}

### 1. Overview
One-sentence purpose: This template helps you create and ship a {topic} quickly using only free tools.

### 2. Sections to fill
| Section | What to write | Example |
|---------|---------------|---------|
| Goal | Desired end result | "Publish a working {topic} this week" |
| Audience | Who it is for | Local businesses / creators / agents |
| Inputs needed | Data or assets required | List, copy, links |
| Output format | Final deliverable | Markdown, HTML, checklist, sheet |
| Success metric | How you know it worked | 1 published item, 3 shares, etc. |

### 3. Ready outline
1. **Hook / Title**
2. **Problem statement** (1–2 sentences)
3. **Solution overview**
4. **Step-by-step instructions** (5–9 steps)
5. **Checklist** (copy-paste ready)
6. **Next actions** (3 concrete items)

### 4. Implementation checklist
- [ ] Copy this template into a new file
- [ ] Fill every section with your specifics
- [ ] Test the flow once end-to-end
- [ ] Package as Markdown or simple HTML
- [ ] Deliver or publish
"""

    elif category in ("Guam Resource", "Local Business Asset"):
        body = f"""## {topic} — Practical guide (Guam / local focus)

### Purpose
A ready-to-use resource for anyone building or promoting a {topic} with free tools only.

### Key sections
1. **Quick start** (under 15 minutes)
2. **Local considerations** (time zone ChST, payment norms, community channels)
3. **Free tool stack** (GitHub, Telegram, Google free tier, open-source)
4. **Distribution ideas** (where to share without paid ads)
5. **Simple monetization path** (optional paid layer on top of free core)

### Quick-start checklist
- [ ] Define the single main outcome of this {topic}
- [ ] List the 3 free tools you will use
- [ ] Write the first draft or outline today
- [ ] Share in one free channel (Telegram, X, local group, GitHub)
- [ ] Collect one piece of feedback and improve

### Suggested free channels (Guam & beyond)
- Telegram groups and bots
- GitHub README + Discussions
- Local Facebook/community boards (follow rules)
- Cross-post via free automation scripts
"""

    else:  # PWA Tool, Micro SaaS Starter, etc.
        body = f"""## {topic} — Starter blueprint

### Goal
Ship a working version of a {topic} using only free infrastructure (GitHub, free Actions, free hosting tiers).

### Architecture (free only)
- Frontend: plain HTML/CSS/JS or static site
- Logic: GitHub Actions + simple scripts
- Data: JSON files or free SQLite / Sheets
- Distribution: GitHub Pages + Telegram

### Build steps
1. Create a new repo (or folder) for the project.
2. Add a minimal `index.html` that shows the core value.
3. Add a `README.md` that explains how to use it.
4. Wire one free automation (daily update, notification, or data refresh).
5. Publish to GitHub Pages.
6. Share the live link.

### Minimum viable feature list
- [ ] Clear value proposition on first screen
- [ ] One useful action the user can take immediately
- [ ] Mobile-friendly layout
- [ ] Link back to your main catalog or contact

### Next upgrades (still free)
- Add a simple form that writes to a JSON file or free sheet
- Daily GitHub Action that refreshes content
- Telegram notification on new activity
"""

    full = f"""# {title}

**Digital Factory deliverable**  
Generated: {today}  
Category: {category}  
License: Free to use and adapt. Attribution appreciated but not required.

---

{body}

---

## Delivery notes
This file is the complete product.  
After payment is confirmed, send this Markdown file (or a rendered PDF/HTML version) to the buyer.

**Payment received via:** PayPal `{PAYPAL_EMAIL}` or Signal `{PHONE_NUMBERS}`  
Include product title in the payment note for fast matching.

Built with free infrastructure only · Digital Factory
"""
    return full


def generate_dynamic_products(num_products: int = 3):
    today = datetime.now().strftime("%Y%m%d")
    selected_topics = random.sample(NICHE_TOPICS, min(num_products, len(NICHE_TOPICS)))

    catalog = []
    for idx, topic in enumerate(selected_topics):
        category = CATEGORIES[idx % len(CATEGORIES)]
        if random.random() < 0.25:
            category = random.choice(CATEGORIES)

        title = f"{category}: {topic}"
        price = f"{random.choice([9, 15, 19, 27, 29, 39])}.00"
        base = f"asset_{idx+1}_{today}"
        sales_file = f"{base}.html"
        product_file = f"{base}.md"          # the actual deliverable

        # --- 1. Real product content (Markdown) ---
        md_content = build_product_content(category, topic, title)
        with open(f"{PRODUCTS_DIR}/{product_file}", "w", encoding="utf-8") as f:
            f.write(md_content)

        # --- 2. Sales page (HTML) ---
        html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        body {{ font-family: system-ui, -apple-system, sans-serif; background: #0f172a; color: #f8fafc; padding: 2rem; display: flex; justify-content: center; margin: 0; }}
        .card {{ background: #1e293b; padding: 2rem; border-radius: 12px; max-width: 520px; border: 1px solid #334155; text-align: center; }}
        h1 {{ font-size: 1.4rem; margin-bottom: 0.5rem; }}
        .price {{ font-size: 1.8rem; font-weight: 700; color: #38bdf8; margin: 1rem 0; }}
        .pay-box {{ background: #0f172a; border: 1px dashed #475569; border-radius: 8px; padding: 1rem; margin-top: 1.25rem; text-align: left; }}
        .pay-box strong {{ color: #94a3b8; display: block; margin-bottom: 0.35rem; font-size: 0.85rem; text-transform: uppercase; letter-spacing: 0.04em; }}
        .pay-box div {{ margin: 0.25rem 0; word-break: break-all; }}
        .note {{ font-size: 0.85rem; color: #94a3b8; margin-top: 1rem; }}
        .ready {{ background: #064e3b; color: #6ee7b7; padding: 0.5rem 0.75rem; border-radius: 6px; font-size: 0.85rem; margin: 1rem 0; }}
        a {{ color: #38bdf8; }}
    </style>
</head>
<body>
    <div class="card">
        <h1>{title}</h1>
        <p>Digital asset produced by Digital Factory. Free infrastructure only.</p>
        <div class="ready">✓ Product pre-generated and ready for immediate delivery</div>
        <div class="price">${price}</div>

        <div class="pay-box">
            <strong>Payment (PayPal or contact only)</strong>
            <div>PayPal: {PAYPAL_EMAIL}</div>
            <div>Phone / Signal: {PHONE_NUMBERS}</div>
        </div>

        <p class="note">
            After payment, the complete product file is sent to you directly.
            Include the product title in the PayPal note or Signal message.
        </p>
        <p class="note"><a href="../index.html">← Back to catalog</a></p>
    </div>
</body>
</html>"""

        with open(f"{PRODUCTS_DIR}/{sales_file}", "w", encoding="utf-8") as f:
            f.write(html_content)

        catalog.append({
            "title": title,
            "category": category,
            "topic": topic,
            "price": f"${price}",
            "sales_page": f"products/{sales_file}",
            "product_file": f"products/{product_file}",   # actual deliverable
            "payment": {
                "method": "PayPal email + phone only",
                "paypal": PAYPAL_EMAIL,
                "phone": PHONE_NUMBERS,
            },
        })

    # Live catalog page
    items_html = "".join(
        f'<li><a style="color:#38bdf8" href="{p["sales_page"]}">{p["title"]}</a> — {p["price"]}</li>'
        for p in catalog
    )

    index_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Digital Factory Live Catalog</title>
    <style>
        body {{ font-family: system-ui, sans-serif; background: #0f172a; color: #f8fafc; padding: 1.5rem; max-width: 720px; margin: 0 auto; }}
        a {{ color: #38bdf8; }}
        .pay {{ background: #1e293b; border: 1px solid #334155; border-radius: 8px; padding: 1rem; margin: 1.5rem 0; }}
        ul {{ line-height: 1.7; }}
        .meta {{ color: #94a3b8; font-size: 0.9rem; }}
        .ready {{ color: #6ee7b7; }}
    </style>
</head>
<body>
    <h1>Digital Factory Autonomous Catalog</h1>
    <p class="meta">Updated {today} · Free infrastructure only</p>

    <div class="pay">
        <strong>How to pay (only method)</strong><br>
        PayPal: {PAYPAL_EMAIL}<br>
        Phone / Signal: {PHONE_NUMBERS}<br>
        <span class="meta">Include the product title in the PayPal note or message.</span>
    </div>

    <h2>Today&rsquo;s products</h2>
    <p class="meta ready">All products below are pre-generated and ready for immediate delivery after payment.</p>
    <ul>
        {items_html}
    </ul>

    <p class="meta">
        New products and categories are added steadily by free GitHub Actions.
        Payment is never processed by any other method than the PayPal email and phone listed above.
    </p>
</body>
</html>"""

    with open("index.html", "w", encoding="utf-8") as f:
        f.write(index_html)

    report = {
        "timestamp": datetime.now().isoformat(),
        "payment_policy": "PayPal email + phone number only. No other processors.",
        "paypal": PAYPAL_EMAIL,
        "phone": PHONE_NUMBERS,
        "categories_available": CATEGORIES,
        "products": catalog,
        "note": "Each product has a sales page (.html) and a real deliverable (.md). After payment, send the .md file.",
    }
    with open("daily_report.json", "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)

    with open("catalog.json", "w", encoding="utf-8") as f:
        json.dump({
            "last_updated": datetime.now().isoformat(),
            "payment": {"paypal": PAYPAL_EMAIL, "phone": PHONE_NUMBERS},
            "categories": CATEGORIES,
            "latest_products": catalog,
        }, f, indent=2)

    print("Autonomous product innovation cycle complete.")
    print(f"Generated {len(catalog)} products with real Markdown deliverables.")


if __name__ == "__main__":
    generate_dynamic_products(3)
