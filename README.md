# Anti-GBV Map

An open, verifiable directory of the organisations and creators who can amplify work against gender-based violence.

**Live site:** https://antigbv-map.vercel.app/

The map holds **1,675 verified records** across 11 regional divisions — 1,071 NGOs and advocacy organisations, 489 creators, 96 magazines and media outlets, 19 podcasts and newsletters. Every record cites the pages that were opened on the snapshot date, so anyone can re-check it.

It started as an outreach map for the 2026 *16 Days of Activism* campaign and is published here as a general-purpose anti-GBV resource: who to approach, through which channel, and why they are relevant. The same data answers the same question in any campaign, in any country.

## Why this exists

Most NGO lists are unverifiable. They are copied between spreadsheets, and by the time someone tries to send a message, half the domains are parked and a third of the addresses bounce. This one takes the opposite approach:

- **Every profile is opened.** `verification_label: "Verified"` means the organisation's own page was fetched on the snapshot date and matched the description. Where the official site was unreachable, the record is labelled `"Reported"` and names the page that was used instead.
- **No invented contacts.** A contact is a public contact page or a generic email printed on that page. Never a guessed address, never a scraped personal one.
- **No silent gaps.** Organisations that were checked and dropped — dead domains, login walls, no contact route — are listed with the reason in [`data/R2-REPORT.md`](data/R2-REPORT.md).
- **No padding.** Regions that yield fewer citable organisations deliver fewer records.

## Repository layout

```
index.html                 the whole directory, one static file (data embedded)
assets/avatars/            cached creator avatars
assets/icons/              brand icon set
data/platforms.json        canonical dataset (1,675 records)
data/platforms.csv         same records, flat columns
data/NGO-SPEC.md           inclusion rules + evidence rules, round 1
data/NGO-SPEC-R2.md        widened rules, round 2 (adds humanitarian/medical)
data/R2-REPORT.md          round 2 results and every gap hit
build/build_site.py        regenerates index.html from data/platforms.json
build/merge_ngo.py         merge + dedupe NGO research output
docs/data-dictionary.md    field-by-field schema
```

## Deploy

The repository is a static site, so any host works. On Vercel:

```bash
vercel link --project antigbv-map
vercel deploy --prod          # → https://antigbv-map.vercel.app
```

## Run it locally

No build step is needed to view the map — `index.html` is self-contained:

```bash
python3 -m http.server 8000
# open http://localhost:8000
```

To rebuild it after editing `data/platforms.json`:

```bash
python3 build/build_site.py      # rewrites index.html from data/platforms.json
```

## Data model

See [`docs/data-dictionary.md`](docs/data-dictionary.md). The short version:

| field | meaning |
|---|---|
| `category_tab` | `NGOs & Advocacy`, `KOL & Creators`, `Magazines & Media`, `Podcasts & Newsletters` |
| `platform_type` | NGO / Women's Rights Organisation, Shelter / Service Provider, Legal Aid / Human Rights NGO, Network / Coalition, Women's Fund / Funder, Research / Advocacy Institute, Humanitarian / Medical Aid Organisation, UN / Institutional Partner |
| `relevance_score` | `High` — GBV or women's protection is the core mandate or a named programme; `Medium` — adjacent mandate, strong audience |
| `verification_label` | `Verified` — own site opened and matched; `Reported` — own site unreachable, work confirmed elsewhere |
| `source_urls` | the pages actually fetched for that record |
| `thematic_tags` | free tags, `GBV`, `Palestine`, `Shelter`, `Legal Aid`, `FGM`, `CRSV`, … |

## Contributing

Corrections and additions are welcome — especially: dead or hijacked domains, organisations that have changed their contact route, and regions that are thin (East Asia, Central Asia, the Pacific). Please read [`data/NGO-SPEC-R2.md`](data/NGO-SPEC-R2.md) first: it is the bar a new record has to clear. Then open a pull request that adds the record to `data/platforms.json`, or an issue with the page you checked.

Rules for a pull request:

1. Open the page yourself and say which page in `source_urls`.
2. Fill `contact_channel` only from that page.
3. Do not remove a record because an organisation stopped being convenient — mark `activity_status` instead.
4. One organisation, one record. Dedupe on domain.

## Licence

- **Code** (`build/`, the page template): MIT, see [LICENSE](LICENSE).
- **Data** (`data/`, the embedded records): CC BY 4.0 — reuse it, mirror it, build on it, credit it.
- Brand icons: SVG Logos by Gil Barbara (CC0). Organisation names, marks and profile photos belong to their owners.

## Credits

Built by Team 3 (digital platform mapping) for the 2026 *16 Days of Activism* campaign, Palestine. Research was run as parallel regional passes with a fixed schema and an evidence rule; the merge, dedupe and site build are in `build/`.
