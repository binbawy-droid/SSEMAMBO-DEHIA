# Prompt Factory

A small, zero-dependency Python system that creates one prompt pack every day and prepares:

- local Markdown and text products
- Gumroad import CSV
- Notion import CSV
- a GitHub Pages catalog

## Run once

```bash
python3 generate.py
```

Generated files appear in `products/<date>/`, `exports/gumroad.csv`, `exports/notion.csv`, and `docs/index.html`.

## Daily schedule

The repository workflow at `.github/workflows/daily-prompt-factory.yml` runs daily at 09:00 UTC, tests the generator, and commits generated products. You can also start it from the repository's **Actions** tab with **Run workflow**.

The catalog is generated in `docs/index.html`. The CSV files are import/draft aids; publishing products or collecting payments still requires setting up marketplace accounts and listing each product there.


## Test

```bash
python3 -m unittest discover -s tests
```
