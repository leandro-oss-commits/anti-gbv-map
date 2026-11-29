# NGO round 2 — global re-search with widened scope (2026-11-29)

Spec: `data/NGO-SPEC-R2.md` · Existing baseline: `data/r2-existing-ngos.txt` (288 NGOs) · Sub-agents: 9 regional + 1 global, run in parallel via `pi -p`.

## Result

- **228 new NGO / advocacy records** — all `Verified` (every cited page was opened this session).
- `data/platforms.json`: 882 → **1110 records**; NGOs & Advocacy 288 → **516**.
- Every record has a reachable contact route: 159 contact-page URLs, 74 public generic emails, 0 blanks.
- 121 carry an Instagram handle; 197 `Active` (dated 2025/26 activity on site), 31 `Unknown` (no dated content).

## Region split

| Region | New |
|---|---|
| MENA (incl. Palestine) | 32 |
| Sub-Saharan Africa | 30 |
| Europe | 30 |
| Latin America & Caribbean | 28 |
| North America | 24 |
| International & Global | 22 |
| South Asia | 21 |
| Southeast Asia | 17 |
| Oceania | 15 |
| East Asia | 7 |
| Central Asia | 2 |

## Scope change that fixed the round-1 gaps

Round 1 required GBV to be the organisation's sole mandate. Round 2 accepts GBV **or** women's protection/dignity/safety, feminist legal and policy advocacy, women's funds and networks — and for MENA it explicitly includes humanitarian, medical-aid and emergency-response organisations working in Palestine/Gaza.

## The 12 organisations from the Master Tracker — now covered

| Organisation | Status | Note |
|---|---|---|
| WCLAC | already in dataset | Palestine, legal aid |
| Filastiniyat | **added** | new, GBV/reproductive health |
| 7amleh | **added** | new, digital rights (Medium) |
| Women in Journalism (womeninjournalism.org) | **added** | domain now serves Coalition For Women In Journalism (CFWIJ), IG `womeninjournalism` |
| IWMF | already in dataset | Global |
| Global Fund for Women | already in dataset | Global funder |
| Medical Aid for Palestinians (MAP) | **added** | Humanitarian / Medical Aid (High) |
| CARE International | **added** | Humanitarian / Medical Aid |
| International Medical Corps | **added** | Humanitarian / Medical Aid, Gaza response |
| Instituto Maria da Penha | already in dataset | Brazil |
| CFEMEA | **added** | Brazil, feminist legal advocacy |
| Geledés | **added** | Brazil, Black women's institute |

12/12 covered.

## Per-region gaps reported by the researchers

- **MENA**: blocked or dead — `maan-ctr.org` (500), YWCA Palestine (500), Kayan, `b-z.org` (parked), Tamkeen (domain for sale), Nazra (522), HarassMap (500); PCHR and MARCH dropped (no women's-protection angle); El Nadeem, SOUL, PFPPA have no dated 2025/26 content → `Unknown`.
- **Europe**: Imkaan, Ashiana, LAWRS, BeFree dropped (no dated activity or no reachable contact); Greece yields no citable GBV org; several are form-only so the contact page is used instead of an email.
- **Latin America**: dead/parked domains forced drops — KOFAVIV, FANM (Haiti), Mumalá, Manuela Ramos, CEMUJER, CODEMUH, Xochiquetzal, Mujeres Creando (last post 2023), AMMI Guatemala; Jamaica yields one citable org.
- **East Asia / Central Asia**: thinnest regions (7 and 2) — site-first requirement plus few orgs with a public contact page; Uzbekistan, Turkmenistan, Mongolia produced nothing citable.
- **Oceania**: 15 — Pacific island layer is organisational and small; several orgs are Facebook-only and were excluded by the real-website rule.

## Files

- `data/r2-ngo-<region>.json` — per-researcher outputs (as delivered).
- `data/r2-merged.json` — deduped merge of the 228 records (domain + name dedupe against the 288 baseline and across regions; 6 duplicates dropped — Oxfam, CARE, Women for Women International, Fundasaun Alola, CIMAC, Women's News).
- `data/platforms.json` / `platforms.csv` — updated to 1110 records (baseline backed up as `data/platforms.v882.bak.json`).
- `site/index.html` — rebuilt locally from the 1110-record dataset.
