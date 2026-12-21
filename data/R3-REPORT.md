# Anti-GBV Map — Round 3 Phase 1 Report (`R3-REPORT.md`)

**Date:** 2026-12-21  
**Spec:** [`data/NGO-SPEC-R3.md`](NGO-SPEC-R3.md)  
**Baseline backup:** `data/platforms.v1675.bak.json` (1,675 records, commit `1fd1cb3`)  
**Pruned archive:** [`data/r3-pruned.json`](r3-pruned.json) (787 archived entries with `pruned_reason` and `pruned_note`)  
**Scope:** Local Phase 1 data foundation overhaul & expansion only. No Google Drive write and no Vercel deployment performed.

---

## 1. Summary

Round 3 retired the 2026 *16 Days of Activism* campaign framing, removed the Round 2 MENA-only relaxed exception, retired the legacy `KOL & Creators` category in favor of `Activists & Advocates`, and replaced 734 free-form tags with an **18-tag controlled vocabulary** (10 Layer 1 core issue tags + 8 Layer 2 service/work mode tags).

| Stage | Count | Notes |
|---|---:|---|
| Baseline (`platforms.v1675.bak.json`) | **1,675** | 1,071 NGOs, 489 KOL & Creators, 96 Media, 19 Podcasts |
| Wave 1 pruned (strict audit) | **−618** | 379 `non_core_kol`, 154 `out_of_scope_general_org`, 80 `out_of_scope_general_media`, 3 `duplicate`, 1 `dead_domain`, 1 `other` (`mena-16days-palestine`) |
| Wave 1 kept | **1,057** | 914 NGOs, 108 Activists & Advocates, 32 Media, 3 Podcasts |
| Wave 2A + 2B raw submitted | **+1,323** | 10 parallel specialist batches (CSAE, SV, TFGBV, thin regions, CRSV/Femicide/HP/Harassment, Trafficking, Media/Podcasts, Activists) |
| Cross-batch & Wave 1 deduplication | **−166** | Archived to `data/r3-pruned.json` as `duplicate` |
| Post-QA-40 pruning | **−3** | 1 `dead_domain`, 1 `out_of_scope_general_org`, 1 `non_core_kol` |
| **Final dataset (`data/platforms.json`)** | **2,211** | **2,029 `Active`, 182 `Unknown`** |

Total archived entries in [`data/r3-pruned.json`](r3-pruned.json): **787** (`non_core_kol`: 380, `duplicate`: 169, `out_of_scope_general_org`: 155, `out_of_scope_general_media`: 80, `dead_domain`: 2, `other`: 1).

---

## 2. Region × Category Matrix (2,211 records)

| Region | NGOs & Advocacy | Activists & Advocates | Magazines & Media | Podcasts & Newsletters | Total |
|---|---:|---:|---:|---:|---:|
| Europe | 417 | 26 | 9 | 12 | **464** |
| North America | 280 | 34 | 8 | 31 | **353** |
| Sub-Saharan Africa | 239 | 18 | 6 | 1 | **264** |
| Latin America and the Caribbean | 186 | 20 | 13 | 0 | **219** |
| International and Global Networks | 138 | 11 | 17 | 5 | **171** |
| South Asia | 131 | 20 | 5 | 1 | **157** |
| Oceania | 127 | 19 | 1 | 3 | **150** |
| Southeast Asia | 122 | 13 | 1 | 0 | **136** |
| Middle East and North Africa (MENA) | 111 | 17 | 2 | 1 | **131** |
| East Asia | 92 | 9 | 3 | 1 | **105** |
| Central Asia | 44 | 16 | 1 | 0 | **61** |
| **Total** | **1,887** | **203** | **66** | **55** | **2,211** |

Activity status: **2,029 `Active`** (91.8%) · **182 `Unknown`** (8.2%, primarily anti-bot/403 sites without publicly dated updates).

---

## 3. Controlled Vocabulary Distribution (18 tags, 0 out-of-vocab)

Every record carries at least one Layer 1 core issue tag. Generic `Legal Aid`, `Women's Rights`, `GBV`, and all other free-form tags were eliminated.

### Layer 1 — Core Issue Tags (≥ 1 required)

| Tag | Count | Wave 1 Baseline | Change |
|---|---:|---:|---:|
| `Sexual Violence & Rape Crisis` | **642** | 268 | +374 |
| `Domestic & Intimate Partner Violence` | **563** | 320 | +243 |
| `GBV (Cross-cutting)` | **544** | 514 | +30 |
| `Child Sexual Abuse & Exploitation (CSAE)` | **495** | 39 | +456 |
| `Trafficking & Sexual Exploitation` | **284** | 73 | +211 |
| `Tech-Facilitated GBV (TFGBV)` | **233** | 63 | +170 |
| `Harmful Practices (FGM & Child Marriage)` | **144** | 68 | +76 |
| `Sexual Harassment` | **111** | 39 | +72 |
| `Femicide` | **110** | 60 | +50 |
| `Conflict-Related Sexual Violence (CRSV)` | **103** | 36 | +67 |

### Layer 2 — Service & Work Mode Tags (modifiers only)

| Tag | Count |
|---|---:|
| `Prevention & Education` | **873** |
| `Policy & Legal Reform` | **856** |
| `Medical & Psychosocial (MHPSS)` | **667** |
| `Crisis Helpline` | **458** |
| `Research & Data` | **436** |
| `Survivor Legal Aid` | **394** |
| `Shelter & Safe House` | **356** |
| `Funding & Grants` | **66** |

---

## 4. Schema & Hygiene Verification

Automated validation in [`build/merge_r3.py`](../build/merge_r3.py) plus post-QA global sweep:

- **0** records missing a Layer 1 core tag
- **0** tags outside the 18-tag controlled vocabulary
- **0** legacy `KOL & Creators` records
- **0** generic `Legal Aid` tags
- **0** duplicate normalized domains or names
- **0** non-standard `region_name` or `activity_status` values
- **0** personal emails or phone numbers detected
- **Global hygiene fixes applied across all records:**
  - Cleared **19** spurious 4-digit `"2008"` values in `social_handles.facebook` (parsed from XML namespaces in earlier scrapes)
  - Replaced **82** `contact_channel` URLs that pointed to WordPress plugin `.css` assets (e.g., `contact-form-7/includes/css/styles.css`) with the organization's verified `website_url`
  - Removed **11** `.css`/asset entries from `source_urls`
  - Replaced dead `/contact-us/` URL on `ngo-af-wrapa-nigeria` with its live homepage `https://wrapanigeria.org/`

---

## 5. Independent 40-Record QA Audit (`data/r3-qa-40.json`)

Stratified random sample: **30 new R3 records + 10 retained `Activists & Advocates` / `Survivor Legal Aid` records**. Every URL was re-opened live in-session.

- **Initial result:** `PASS`: **29** (22/30 new, 7/10 retained) · `WARN`: **9** · `FAIL`: **2** · **0** schema/tag/privacy defects.
- **Note on anti-bot protection:** `r3-med-gl-violence-against-women` returned HTTP 403 Cloudflare challenge (`cf-mitigated: challenge`) and was marked `PASS` per spec (never misclassified as dead).
- **Actions taken on FAIL & actionable WARN items:**
  - **Pruned** `r3-csae-row-3-butterflies-child-rights` (`butterflieschildrights.org` redirected to GoDaddy parked `/lander` page) → `r3-pruned.json` (`dead_domain`).
  - **Pruned** `r3-cfh-african-centre-for-the-treatment-and-rehabilitation` (`actvuganda.org` is a general torture rehab centre with no dedicated CRSV/GBV program) → `r3-pruned.json` (`out_of_scope_general_org`).
  - **Pruned** `kol-na-roxane-gay` (broad cultural critic newsletter, not a core anti-GBV/SV/CSAE specialist) → `r3-pruned.json` (`non_core_kol`).
  - **Fixed** `r3-csae-gne-midwest-rcac` (`.css` `contact_channel`/`source_url` and `facebook: "2008"`), `r3-csae-gne-luna-cyac-calgary` (`facebook: "2008"`), and `ngo-af-wrapa-nigeria` (404 `/contact-us/` → live homepage).
- **Documented non-blocking WARNs (for Phase 2 polish):**
  - `r3-act-oc-nicola-henry` — on-scope TFGBV scholar; `website_url` points to RMIT root instead of her faculty profile.
  - `r3-csae-gne-orasafernet-ro` — SSL hostname mismatch + meta-refresh to parent org `salvaticopiii.ro`.
  - `r3-sv-row-bnwla-bangladesh-national-woman-lawyers-associat` — live & on-scope, expired SSL cert.
  - `r3-trf-challenging-heights` — child anti-trafficking NGO emphasizing labor/economic exploitation alongside protection.
  - `r3-sv-neo-national-crime-victim-law-institute-ncvli` — general crime-victim rights institute (covers sexual violence among other crimes).
  - `kol-na-dr-ramani` — narcissistic-abuse relationship psychologist (overlaps emotional IPV/coercive control).

---

## 6. Known Gaps & Phase 2 Notes

- **URL Probe baseline (`data/r3-url-probe.json`):** On the 1,675 baseline, 1,302 returned `200 OK`, 76 `3xx`, 16 `403/429/Cloudflare`, 6 `404/DNS/500`, 35 timeout/SSL, 71 social profiles skipped, 169 empty/missing (mostly pruned legacy KOLs).
- **Thin region/category cells:**
  - `Podcasts & Newsletters` has **0** entries in Latin America and the Caribbean, Southeast Asia, and Central Asia (English-heavy podcast discovery bias).
  - `Central Asia` grew from 23 → **61** and `East Asia` from 38 → **105**, but Turkmenistan and Uzbekistan still yield very few live, public-contact domains without social-only hosting.
  - Hijacked, parked, or for-sale domains caught and excluded during Wave 2 live checks include `iheartmob.org`, `butterflieschildrights.org`, `daralamal.org`, `arozaza.mg`, `madadgaar.org`, `efacc.org`, `alasdecolibri.org`, `mehribon.uz`, `zabota.kz`, `bovari.tj`, `ecpat.jp`, `stophk.org`, `fundacionmariadelosangeles.org`, `catwlac.org`, `awsadethiopia.org`, `institutoliberta.com.br`, `ucc.kz`, `zeneiren.or.jp`, `jossour.ma`, `adfm.ma`, `reclaimthesestreets.com`, `destroythejoint.org`, `her-choice.org`, `dofeve.org`, `nanum.org`, `australianfemicidewatch.org`, `umarfeminismos.org`.
- **Site build:** `build/build_site.py` was adapted minimally to replace `KOL & Creators` with `Activists & Advocates` and use canonical R3 region names. `index.html` rebuilt cleanly (`2,643,545` bytes, `2,211` records). Full frontend tag-filtering UI and copy de-campaigning are deferred to **Phase 2**.
