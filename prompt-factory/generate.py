#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import json
import shutil
from datetime import date
from pathlib import Path


PACKS = [
    {
        "name": "Small Business",
        "slug": "small-business",
        "audience": "small business owners",
        "prompts": [
            "Create a 7-day social media campaign for a {audience} offering {offer}. Include captions, call to actions, and posting times.",
            "Turn this rough customer inquiry into a friendly, professional sales response: {input}",
            "Write a 300-word homepage section for a {audience} that explains {offer} in simple language.",
            "Design a low-cost customer retention plan for a {audience} with three 30-day experiments.",
            "Create a weekly operations checklist for a {audience} that reduces missed tasks.",
        ],
    },
    {
        "name": "Content Creators",
        "slug": "content-creators",
        "audience": "content creators",
        "prompts": [
            "Turn this topic into 10 short-form video ideas for {audience}: {input}",
            "Write a month of engaging newsletter subject lines for content about {offer}.",
            "Create a repeatable post template for {audience} that includes a hook, proof, and call to action.",
            "Generate a 30-day content calendar around {offer}, grouped by awareness, trust, and conversion.",
            "Rewrite this post for {audience} with a stronger opening and clearer benefit: {input}",
        ],
    },
    {
        "name": "Freelancers",
        "slug": "freelancers",
        "audience": "freelancers",
        "prompts": [
            "Create a discovery-call script for a freelancer selling {offer}. Include questions, objections, and a close.",
            "Write a project proposal for a {audience} offering {offer}. Keep it concise and outcome-focused.",
            "Turn this resume bullet into a client-winning achievement statement: {input}",
            "Build a weekly pipeline routine for a {audience} with time blocks and success metrics.",
            "Write five messages for following up with warm leads without sounding pushy.",
        ],
    },
]


def title_for(pack: dict, run_date: date) -> str:
    return f"{pack['name']} AI Prompt Pack - {run_date.isoformat()}"


def generate(run_date: date, root: Path) -> dict:
    index = (run_date.toordinal() - date(2026, 1, 1).toordinal()) % len(PACKS)
    pack = PACKS[index]
    title = title_for(pack, run_date)
    folder = root / "products" / run_date.isoformat()
    folder.mkdir(parents=True, exist_ok=True)

    examples = {
        "offer": "a practical done-for-you service",
        "input": "Paste your original text here",
    }
    prompts = [template.format(audience=pack["audience"], **examples) for template in pack["prompts"]]

    markdown = "\n\n".join(f"## Prompt {n}\n\n{prompt}" for n, prompt in enumerate(prompts, 1))
    document = f"# {title}\n\nA ready-to-use prompt collection for {pack['audience']}.\n\n{markdown}\n"
    (folder / "prompt-pack.md").write_text(document, encoding="utf-8")
    (folder / "prompt-pack.txt").write_text(
        title + "\n\n" + "\n\n".join(f"{n}. {prompt}" for n, prompt in enumerate(prompts, 1)) + "\n",
        encoding="utf-8",
    )

    listing = {
        "name": title,
        "description": f"{len(prompts)} practical, editable AI prompts for {pack['audience']}.",
        "price_usd": 5,
        "category": "Prompt Packs",
        "files": ["prompt-pack.md", "prompt-pack.txt"],
        "date": run_date.isoformat(),
    }
    (folder / "listing.json").write_text(json.dumps(listing, indent=2) + "\n", encoding="utf-8")

    write_exports(root)
    update_pages(root)
    return {"title": title, "folder": str(folder), "prompts": len(prompts)}


def write_exports(root: Path) -> None:
    listings = [
        json.loads(path.read_text(encoding="utf-8"))
        for path in sorted((root / "products").glob("*/listing.json"))
    ]
    gumroad_rows = []
    notion_rows = []
    for listing in listings:
        folder = Path("products") / listing["date"]
        gumroad_rows.append(
            {
                "Name": listing["name"],
                "Description": listing["description"],
                "Price": listing["price_usd"],
                "Published": "FALSE",
                "File": (folder / "prompt-pack.txt").as_posix(),
            }
        )
        notion_rows.append(
            {
                "Name": listing["name"],
                "Category": listing["category"],
                "Status": "Draft",
                "Date": listing["date"],
                "Description": listing["description"],
                "Product URL": "",
            }
        )

    exports = root / "exports"
    exports.mkdir(parents=True, exist_ok=True)
    write_csv(exports / "gumroad.csv", gumroad_rows)
    write_csv(exports / "notion.csv", notion_rows)


def write_csv(path: Path, rows: list[dict]) -> None:
    fieldnames = list(rows[0]) if rows else []
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def update_pages(root: Path) -> None:
    docs = root / "docs"
    docs.mkdir(parents=True, exist_ok=True)
    products = sorted((root / "products").glob("*/listing.json"), reverse=True)

    cards = []
    for listing_path in products[:30]:
        listing = json.loads(listing_path.read_text(encoding="utf-8"))
        run_date = listing_path.parent.name
        page_folder = docs / "products" / run_date
        page_folder.mkdir(parents=True, exist_ok=True)
        for filename in ("prompt-pack.md", "prompt-pack.txt", "listing.json"):
            source = listing_path.parent / filename
            if source.exists():
                shutil.copy2(source, page_folder / filename)
        cards.append(
            '<article><h2><a href="products/{}/prompt-pack.md">{}</a></h2>'
            '<p>{}</p><strong>${}</strong></article>'.format(
                run_date, listing["name"], listing["description"], listing["price_usd"]
            )
        )

    html = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Daily Prompt Factory</title>
  <style>
    body {{ max-width: 860px; margin: 40px auto; padding: 0 20px; font-family: system-ui, sans-serif; }}
    article {{ border: 1px solid #ddd; border-radius: 10px; padding: 18px; margin: 14px 0; }}
    a {{ color: #0969da; }}
  </style>
</head>
<body>
  <h1>Daily Prompt Factory</h1>
  <p>Fresh prompt packs generated every day.</p>
  {}
</body>
</html>
""".format("\n".join(cards))
    (docs / "index.html").write_text(html, encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate a daily AI prompt pack.")
    parser.add_argument("--date", help="Date in YYYY-MM-DD format (default: today)")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    run_date = date.today() if not args.date else date.fromisoformat(args.date)
    result = generate(run_date, args.root.resolve())
    print(json.dumps(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
