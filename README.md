# Anti-GBV Map

An open, verifiable global reference directory for practitioners working against **gender-based violence (GBV), sexual violence, and child sexual abuse & exploitation (CSAE)**.

**Live site:** https://antigbv-map.vercel.app/ *(local R3 Phase 1 build not yet deployed)*

The directory holds **2,211 verified records** across 11 regions — **1,887 NGOs & Advocacy** organisations, **203 Activists & Advocates**, **66 Magazines & Media**, and **55 Podcasts & Newsletters**. Every record uses a strict **18-tag controlled vocabulary**, cites the pages opened and checked, and lists only public institutional contact channels.

## Inclusion Principles

- **Unified global standard:** No campaign-specific framing and no region-specific exceptions. Every organisation, activist, publication, and podcast meets the same threshold: explicit, dedicated work on anti-GBV, anti-sexual violence, or CSAE prevention.
- **Controlled vocabulary (18 tags only):** 10 Layer 1 core issue tags (at least 1 required per record) and 8 Layer 2 service/work mode modifiers. See [`data/NGO-SPEC-R3.md`](data/NGO-SPEC-R3.md) and [`docs/data-dictionary.md`](docs/data-dictionary.md).
- **No silent deletions:** Every pruned record from Round 3 is archived in [`data/r3-pruned.json`](data/r3-pruned.json) with its `pruned_reason` (`non_core_kol`, `out_of_scope_general_org`, `out_of_scope_general_media`, `dead_domain`, `duplicate`, `other`).
- **No invented or personal contacts:** Only official generic emails, public contact page URLs, or `Unknown`. Never scraped personal emails or phone numbers.

## Repository layout

```
index.html                 self-contained static directory (data embedded)
assets/avatars/            cached avatars
assets/icons/              brand icon set
data/platforms.json        canonical R3 dataset (2,211 records)
data/platforms.csv         flat CSV export
data/platforms.v1675.bak.json  pre-R3 backup (1,675 records)
data/NGO-SPEC-R3.md        active R3 specification & 18-tag controlled vocabulary
data/R3-REPORT.md          R3 Phase 1 audit, expansion, QA-40 & gap report
CHANGELOG.md               versioned release history (Keep a Changelog)
data/r3-pruned.json        archived pruned records with reasons (787 entries)
data/r3-qa-40.json         independent 40-record QA sample results
build/build_site.py        regenerates index.html from data/platforms.json
build/merge_r3.py          R3 merge, dedupe & controlled-vocabulary validator
build/probe_urls.py        HTTP liveness probe classifying 200/3xx/403/404/DNS
docs/data-dictionary.md    field-by-field schema & controlled vocabulary
```

## Run it locally

```bash
python3 -m http.server 8000
# open http://localhost:8000
```

To rebuild `index.html` after editing `data/platforms.json`:

```bash
python3 build/build_site.py
```

To validate and re-merge R3 batch files:

```bash
python3 build/merge_r3.py
```

## Categories & Controlled Tags

| `category_tab` | Count | Scope |
|---|---:|---|
| `NGOs & Advocacy` | 1,887 | Dedicated anti-GBV, rape crisis, CSAE, shelter, helpline, coalition, and survivor legal aid orgs |
| `Activists & Advocates` | 203 | Frontline activists, survivor advocates, specialized lawyers/scholars, investigative journalists, and founders |
| `Magazines & Media` | 66 | Specialist publications, investigative desks, peer-reviewed journals, and femicide observatories |
| `Podcasts & Newsletters` | 55 | Specialist podcasts and newsletters focused on GBV, sexual violence, or CSAE prevention |

Full 18-tag vocabulary: [`docs/data-dictionary.md`](docs/data-dictionary.md).

## Contributing

Read [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`data/NGO-SPEC-R3.md`](data/NGO-SPEC-R3.md) before opening a pull request.

## Licence

- **Code** (`build/`, page template): MIT — see [LICENSE](LICENSE).
- **Data** (`data/`): CC BY 4.0 — reuse, mirror, and build on it with attribution.
- Brand icons: SVG Logos by Gil Barbara (CC0). Organisation names, marks, and profile photos belong to their owners.
