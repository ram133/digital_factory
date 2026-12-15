#!/usr/bin/env python3
"""
Digital Factory — Autonomous Product Innovator (Free Only)

Generates new digital products and categories daily.
Payment method is STRICTLY limited to listing PayPal email + phone number.
No payment buttons, no payment links, no third-party processors.
"""

import json
import random
import os
from datetime import datetime

PRODUCTS_DIR = "products"
os.makedirs(PRODUCTS_DIR, exist_ok=True)

# Expanded, steadily growing category set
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

# Broader topic pool so products keep varying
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

# STRICT payment policy — only list these. Never use payment buttons or other processors.
PAYPAL_EMAIL = "crh2123@icloud.com"
PHONE_NUMBERS = "+1 (671) 685-9138 · +1 (671) 456-6963"

def generate_dynamic_products(num_products: int = 3):
    today = datetime.now().strftime("%Y%m%d")
    # Prefer unused topics when possible
    selected_topics = random.sample(NICHE_TOPICS, min(num_products, len(NICHE_TOPICS)))

    catalog = []
    for idx, topic in enumerate(selected_topics):
        category = CATEGORIES[idx % len(CATEGORIES)]
        # Occasionally introduce a new category flavor by combining
        if random.random() < 0.25:
            category = random.choice(CATEGORIES)

        title = f"{category}: {topic}"
        price = f"{random.choice([9, 15, 19, 27, 29, 39])}.00"
        filename = f"asset_{idx+1}_{today}.html"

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
        a {{ color: #38bdf8; }}
    </style>
</head>
<body>
    <div class="card">
        <h1>{title}</h1>
        <p>Digital asset produced by Digital Factory. Free infrastructure only.</p>
        <div class="price">${price}</div>

        <div class="pay-box">
            <strong>Payment (PayPal or contact only)</strong>
            <div>PayPal: {PAYPAL_EMAIL}</div>
            <div>Phone / Signal: {PHONE_NUMBERS}</div>
        </div>

        <p class="note">
            No other payment processors. Send payment via PayPal to the email above
            or contact by phone/Signal. Include the product title in the note.
        </p>
        <p class="note"><a href="../index.html">← Back to catalog</a></p>
    </div>
</body>
</html>"""

        with open(f"{PRODUCTS_DIR}/{filename}", "w", encoding="utf-8") as f:
            f.write(html_content)

        catalog.append({
            "title": title,
            "category": category,
            "topic": topic,
            "price": f"${price}",
            "file": f"products/{filename}",
            "payment": {
                "method": "PayPal email + phone only",
                "paypal": PAYPAL_EMAIL,
                "phone": PHONE_NUMBERS,
            },
        })

    # Live catalog page
    items_html = "".join(
        f'<li><a style="color:#38bdf8" href="{p["file"]}">{p["title"]}</a> — {p["price"]}</li>'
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
    }
    with open("daily_report.json", "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)

    # Lightweight persistent catalog snapshot
    with open("catalog.json", "w", encoding="utf-8") as f:
        json.dump({
            "last_updated": datetime.now().isoformat(),
            "payment": {"paypal": PAYPAL_EMAIL, "phone": PHONE_NUMBERS},
            "categories": CATEGORIES,
            "latest_products": catalog,
        }, f, indent=2)

    print("Autonomous product innovation cycle complete (PayPal email + phone only).")

if __name__ == "__main__":
    generate_dynamic_products(3)
