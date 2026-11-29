# Team 3 — Global Digital Platform Mapping (dataset notes)

Snapshot: 2026-11-25 · Campaign: 2026 16 Days of Activism against GBV, Palestine — «وبعدين؟ – And Then What?»
**882 records** · 4 category tabs · 487 KOL & Creator entries · **288 NGOs & Advocacy entries** · 11 regional divisions

## Files
- `platforms.json` — master dataset (882 records).
- `platforms.csv` — same records, flat columns (lists joined with `;`).
- `NGO-SPEC.md` — schema and evidence rules for the NGO expansion round.
- `ngo-*.json` — per-region NGO research outputs, as delivered.
- `kol-*.json` — per-continent KOL research outputs, as delivered by the regional researchers.
- `region-1.json` … `region-11.json` — first-phase platform research per Team 3 division.
- `../site/index.html` + `../site/assets/` — the deployed English directory; KOL avatars are cached locally in `site/assets/avatars/`.
- `../build/` — `merge_kol.py` (merge + dedupe + CSV), `cache_avatars.py` (download avatars locally), `probe.py` (YouTube/Substack/Telegram probe), `qa_kol.py` (random re-verification), `build_site.py` (site build).

## Category tabs
| Tab | Records |
|---|---|
| KOL & Creators | 487 |
| NGOs & Advocacy | 288 |
| Magazines & Media | 89 |
| Podcasts & Newsletters | 18 |

## NGO expansion round (2026-11-25)
Eight regional researchers added **204 new NGOs / advocacy organisations** (84 → 288), screened so that the organisation's own site shows violence-against-women / GBV work — shelters, hotlines, legal aid, rape-crisis centres, GBV coordination bodies, women's funds. 285 Verified / 3 Reported; 282 carry a public contact page or a generic email.

| Region | NGOs | Region | NGOs |
|---|---|---|---|
| MENA (incl. Palestine) | 46 | Sub-Saharan Africa | 41 |
| Europe | 36 | Latin America & Caribbean | 34 |
| North America | 24 | South Asia | 22 |
| Southeast Asia | 20 | Global networks | 22 |
| Oceania | 17 | East Asia | 15 |
| Central Asia | 11 | | |

Method: `data/NGO-SPEC.md` (schema + rules), per-region inputs `data/ngo-*.json`, merge and dedupe by `build/merge_ngo.py`. Dedupe keys: normalised domain, then name. 14 sample records were re-fetched live after the merge (14/14 loaded, content matched). QA by hand: no duplicate domains, 3 non-Active sites are labelled Reported.

Known gaps this round: **Palestine** — 25 Palestinian women's/GBV organisations were checked but only 8 have a working site plus public contact; CWLRC is Cloudflare-blocked and LECORVAW (Lebanon) unreachable, so neither is listed. **Tajikistan, Turkmenistan, Libya** produced no citable NGO site. **Serbia, France's Solidarité Femmes, Turkey's Mor Çatı** were bot-blocked. Dead or hijacked domains excluded rather than cited (e.g. Project Alert, BNWLA, GABRIELA, Balay, FIDA Nigeria, SOFEPADI, AVEGA Agahozo).

## KOLs by continent
| Continent | KOLs | Target |
|---|---|---|
| Europe | 56 | 50 ✓ |
| North America | 60 | 50 ✓ |
| Asia (South/SE/East/Central) | 79 | 50 ✓ |
| MENA (incl. Palestine) | 72 | 50 ✓ |
| Sub-Saharan Africa | 59 | 50 ✓ |
| Latin America & Caribbean | 61 | 50 ✓ |
| Oceania | 50 | 50 ✓ |
| Global (cross-regional) | 4 | — |

430 of 441 KOLs carry an observed `followers_estimate`; 428 have an avatar (410 cached locally, 18 kept remote, 13 have none).

## How follower numbers were established
Only from a page that could actually be opened, per person:
- **YouTube** `/<handle>/about` → `subscriberCountText` + `yt3.googleusercontent.com` avatar.
- **X** `api.fxtwitter.com/<handle>` → `followers` + `pbs.twimg.com` avatar.
- **Instagram** (logged-out browser only) → the profile's own follower line + `og:image`.
- **Substack** `/about` → "N subscribers".
Secondary mentions (press/Wikipedia) would be labelled `Reported`; in the end no KOL entry needed that label — every one is `Verified`.

QA: two random samples (18 + 18 entries) were re-probed against their stated source; 33/33 comparable entries matched exactly, 0 mismatches.

## Known gaps
- **Oceania** reached exactly 50 only after adding five Australian/NZ public figures via X; the Pacific island layer is organisational, not individually followed — verified Pacific women's-rights leaders mostly sit under 10k (Fiji Women's Crisis Centre's Shamima Ali 384, Dame Carol Kidu 39, Anne Pakoa 34).
- **Central Asia**: only 11 KOLs (Kazakhstan 9, Kyrgyzstan 2). Uzbekistan, Tajikistan and Turkmenistan produced no individual above 10k that could be opened — their best-known activists sit at 133–5,332.
- **Korea, Mongolia, Vietnam, Cambodia, Singapore, Bhutan, Maldives, Timor-Leste**: no individual above 10k on a fetchable platform.
- **Instagram/Facebook login walls**: Facebook page counts are not readable; three Palestinian accounts (Plestia Alaqad's IG, Hind Khoudary, Yara Eid) return "profile isn't available" to a logged-out browser and were left without a number rather than guessed.
- **9 KOLs sit below 10k**: they are pre-existing records from the first phase (kept rather than deleted), e.g. Anam Abbas, Tunggal Pawestri, Hawon Jung, Shiori Ito, Dr. Lina AbiRafeh, The Cheeky Natives, Comadre Podcast, Feminismos del Sur, Sangeeta Pillai.
- **`ngo_affinity`** is filled for 164 KOLs from an observed affiliation only; it is blank elsewhere rather than inferred.
- **Contacts**: 177 KOLs have a public email or a verified contact page; the rest are `Unknown` because the platform hides business email behind a login.
