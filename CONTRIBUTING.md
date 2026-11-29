# Contributing

Thanks for helping keep this directory accurate. The value of the map is that every record can be re-checked, so the bar for a change is evidence, not enthusiasm.

## Adding an organisation

1. Read `data/NGO-SPEC-R2.md` — that is the inclusion rule (GBV, women's protection, feminist legal and policy advocacy, women's funds and networks; for MENA also humanitarian and medical organisations working on Palestine/Gaza).
2. Check `data/r2-existing-ngos.txt`-style dedupe: match on **domain**, then name. One organisation, one record.
3. Open the organisation's own site yourself. `source_urls` must be pages you actually fetched and that loaded.
4. Fill the record with every field in the schema, `verified_at` = the date you checked.
5. Open a pull request editing `data/platforms.json`, then run:

```bash
python3 build/build_site.py
```

and commit the regenerated `index.html` alongside the data change, so the live page and the data never drift.

## Reporting a problem

Open an issue if a record is:

- **dead** — domain parked, expired, hijacked;
- **wrong** — the organisation is not what the record says, or has no GBV / women's protection work;
- **unreachable** — no working contact route (say what you tried);
- **duplicated** — same organisation under another name or domain.

Please include the URL you checked and the date.

## What we will not merge

- Records without a `source_urls` page that was opened.
- Personal emails or personal phone numbers scraped from anywhere.
- Organisations added to pad a region.
- Removal of a record simply because an organisation stopped being active — set `activity_status` to `Unknown` and say why instead.

## Regions

1 Europe · 2 North America · 3 South Asia · 4 Southeast Asia · 5 East Asia · 6 Central Asia · 7 MENA (incl. Palestine) · 8 Sub-Saharan Africa · 9 Latin America & Caribbean · 10 Oceania · 11 International and Global Networks

Thinnest coverage today: **East Asia (7), Central Asia (2), Oceania (15)**. Contributions there are the most useful.
