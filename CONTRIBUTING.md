# Contributing

Thanks for helping keep Anti-GBV Map accurate. Every record must be verifiable, on-scope under our unified global standard, and tagged with the 18-tag controlled vocabulary.

## Adding a record

1. Read [`data/NGO-SPEC-R3.md`](data/NGO-SPEC-R3.md) — every record must have an explicit, dedicated focus on **anti-GBV, anti-sexual violence, or child sexual abuse & exploitation (CSAE) prevention**.
2. Dedupe against `data/platforms.json` by **normalized domain** and **organization/person name**. One entity, one record.
3. Open the official site yourself. `source_urls` must contain pages you actually opened and verified.
4. Use **only** the 18 exact tags in the controlled vocabulary (at least one Layer 1 core issue tag required; generic `Legal Aid` is banned — use `Survivor Legal Aid` only for GBV/SV/CSAE survivor-specific legal aid).
5. Use one of the 4 standard `category_tab` values: `NGOs & Advocacy`, `Activists & Advocates`, `Magazines & Media`, `Podcasts & Newsletters`.
6. Set `contact_channel` to an official generic email, a public contact page URL, or `Unknown`. Never include personal emails or phone numbers.
7. Run validation and rebuild:

```bash
python3 build/merge_r3.py
python3 build/build_site.py
```

## Reporting a problem

Open an issue if a record is:
- **dead** — domain parked, expired, or hijacked (note: HTTP `403`/`429`/Cloudflare anti-bot protection is not dead);
- **off-scope** — lacks a dedicated GBV / sexual violence / CSAE program (e.g., general legal aid, general humanitarian relief, lifestyle/general influencer);
- **duplicated** — same entity under another name or domain;
- **privacy issue** — contains a personal email or phone number.

## What we will not merge

- Records without verified `source_urls`.
- Records using tags outside the 18-tag controlled vocabulary or missing a Layer 1 core tag.
- Generic legal aid, broad human rights, broad humanitarian, or fashion/lifestyle/general feminist influencers without dedicated GBV/SV/CSAE work.
- Personal emails or personal phone numbers.
