"""Generate reproducible synthetic datasets and storefront-ready draft catalogues.

No real customer data is used. All records are explicitly labelled synthetic.
The output is a draft package; this module never publishes or contacts customers.
"""
from __future__ import annotations

import argparse
import csv
import json
import random
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

SEED = 20261225
CATEGORIES = ["Education", "Productivity", "Business", "E-commerce", "Data"]
DIGITAL_PRODUCTS = [
    ("UGA-DIG-001", "Small Business Cashflow Workbook", "Business", "XLSX, PDF", "Track income, expenses, cash runway and monthly targets with a practical workbook.", 9),
    ("UGA-DIG-002", "AI Prompt Engineering Starter Kit", "Education", "PDF, TXT", "A structured prompt library with evaluation checklists and reusable workflows.", 7),
    ("UGA-DIG-003", "Freelancer Client Onboarding Pack", "Business", "DOCX, PDF", "Editable intake forms, project briefs, delivery checklists and client handoff templates.", 12),
    ("UGA-DIG-004", "E-commerce Product Listing Toolkit", "E-commerce", "XLSX, DOCX", "A product data sheet, listing quality checklist and reusable description templates.", 11),
    ("UGA-DIG-005", "Python Data Cleaning Recipes", "Data", "IPYNB, PY, PDF", "Reproducible examples for cleaning, validating and profiling tabular data.", 10),
    ("UGA-DIG-006", "Job Application Tracker", "Productivity", "XLSX", "Track roles, applications, interview stages, follow-ups and outcomes.", 5),
    ("UGA-DIG-007", "Digital Skills Course Planner", "Education", "XLSX, PDF", "Plan learning outcomes, lessons, practice tasks and assessments.", 8),
    ("UGA-DIG-008", "Social Media Content Calendar", "Business", "XLSX, CSV", "Organise content themes, publishing dates, channels and performance metrics.", 6),
    ("UGA-DIG-009", "Beginner Cybersecurity Lab Workbook", "Education", "PDF, MD", "Defensive security learning plan with safe, isolated practice exercises.", 9),
    ("UGA-DIG-010", "Kaggle Project Reproducibility Kit", "Data", "MD, PY, YAML", "A project scaffold for data provenance, validation, experiment tracking and reports.", 13),
    ("UGA-DIG-011", "Customer Support SOP Pack", "E-commerce", "DOCX, PDF", "Editable support workflows, escalation rules and response quality checklists.", 8),
    ("UGA-DIG-012", "Personal Budget and Savings Planner", "Productivity", "XLSX, PDF", "A simple monthly budget, savings goals and spending review workbook.", 5),
]

def write_csv(path: Path, rows: list[dict]) -> None:
    if not rows:
        raise ValueError(f"No rows supplied for {path.name}")
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

def build(output: Path, order_count: int = 1200, seed: int = SEED) -> dict:
    if order_count < 10 or order_count > 100000:
        raise ValueError("order_count must be between 10 and 100000")
    rng = random.Random(seed)
    output.mkdir(parents=True, exist_ok=True)
    products = []
    for i in range(1, 61):
        category = CATEGORIES[(i - 1) % len(CATEGORIES)]
        cost = round(rng.uniform(1.5, 35), 2)
        price = round(cost * rng.uniform(1.35, 2.8), 2)
        products.append({"product_id": f"SKU-{i:04d}", "name": f"{category} Sample Product {i:02d}", "category": category, "unit_cost": cost, "unit_price": price, "currency": "USD", "record_type": "synthetic"})
    customers = [{"customer_id": f"CUST-{i:05d}", "segment": ["new", "returning", "business"][i % 3], "country": ["UG", "KE", "TZ", "RW"][i % 4], "record_type": "synthetic"} for i in range(1, 301)]
    start = datetime(2026, 1, 1, tzinfo=timezone.utc)
    orders = []
    performance = defaultdict(lambda: {"orders": 0, "units": 0, "revenue": 0.0, "cost": 0.0})
    for i in range(1, order_count + 1):
        product = rng.choice(products)
        customer = rng.choice(customers)
        quantity = rng.randint(1, 4)
        status = rng.choices(["paid", "refunded", "cancelled"], weights=[92, 5, 3])[0]
        revenue = round(product["unit_price"] * quantity, 2) if status == "paid" else 0.0
        cost = round(product["unit_cost"] * quantity, 2) if status == "paid" else 0.0
        occurred = start + timedelta(minutes=rng.randint(0, 330000))
        orders.append({"order_id": f"ORD-{i:07d}", "customer_id": customer["customer_id"], "product_id": product["product_id"], "quantity": quantity, "status": status, "revenue_usd": revenue, "event_timestamp": occurred.isoformat(), "record_type": "synthetic"})
        metric = performance[product["product_id"]]
        metric["orders"] += int(status == "paid")
        metric["units"] += quantity if status == "paid" else 0
        metric["revenue"] += revenue
        metric["cost"] += cost
    product_metrics = []
    for product in products:
        metric = performance[product["product_id"]]
        product_metrics.append({"product_id": product["product_id"], "category": product["category"], "paid_orders": metric["orders"], "units_sold": metric["units"], "revenue_usd": round(metric["revenue"], 2), "estimated_cost_usd": round(metric["cost"], 2), "gross_profit_usd": round(metric["revenue"] - metric["cost"], 2), "record_type": "synthetic_aggregate"})
    write_csv(output / "synthetic_products.csv", products)
    write_csv(output / "synthetic_customers.csv", customers)
    write_csv(output / "synthetic_orders.csv", orders)
    write_csv(output / "product_performance.csv", product_metrics)

    digital = [{"sku": sku, "title": title, "category": category, "file_formats": formats, "description": description, "suggested_price_usd": price, "listing_status": "DRAFT_NOT_PUBLISHED", "rights_check": "REQUIRED_BEFORE_SALE", "asset_status": "CONTENT_OUTLINE_ONLY"} for sku, title, category, formats, description, price in DIGITAL_PRODUCTS]
    ecommerce = [{"sku": p["product_id"], "title": p["name"], "category": p["category"], "description": f"Synthetic demo listing for {p['name']}. Replace with verified product specifications before sale.", "price_usd": p["unit_price"], "currency": "USD", "inventory_status": "DEMO_ONLY", "listing_status": "DRAFT_NOT_PUBLISHED", "image_status": "MISSING"} for p in products]
    write_csv(output / "digital_product_drafts.csv", digital)
    write_csv(output / "ecommerce_product_drafts.csv", ecommerce)
    manifest = {
        "schema_version": 1,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "seed": seed,
        "dataset_type": "synthetic_demo_data",
        "contains_real_customer_data": False,
        "record_counts": {"products": len(products), "customers": len(customers), "orders": len(orders), "product_metrics": len(product_metrics), "digital_product_drafts": len(digital), "ecommerce_product_drafts": len(ecommerce)},
        "outputs": ["synthetic_products.csv", "synthetic_customers.csv", "synthetic_orders.csv", "product_performance.csv", "digital_product_drafts.csv", "ecommerce_product_drafts.csv"],
        "commerce_safety": {"published": False, "payments_enabled": False, "customer_messages_sent": False, "real_inventory_claimed": False},
        "limitations": ["All transaction and catalogue records are synthetic.", "Digital product rows are content outlines, not finished downloadable products.", "E-commerce rows are demo listings, not verified inventory.", "Check intellectual-property rights, platform rules, taxes, payout eligibility and product quality before selling."]
    }
    (output / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    (output / "README.md").write_text("# BINBAWY generated data and product drafts\n\nThis package contains synthetic demo datasets and unpublised catalogue drafts. It does not contain real customer records or finished digital downloads. Review the manifest and replace demo content with verified, rights-cleared assets before commercial use.\n", encoding="utf-8")
    return manifest

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="artifacts/generated")
    parser.add_argument("--orders", type=int, default=1200)
    parser.add_argument("--seed", type=int, default=SEED)
    args = parser.parse_args()
    result = build(Path(args.output), args.orders, args.seed)
    print(json.dumps(result, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
