# Changelog

All notable changes to **Anti-GBV Map** are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and dataset/site releases use [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [3.0.0] — 2026-12-21

Round 3 rebuilds the data foundation and frontend into a year-round global reference directory for practitioners working against **gender-based violence (GBV), sexual violence, and child sexual abuse & exploitation (CSAE)** (`1,675` baseline → **`2,211` verified records**, `787` archived in `data/r3-pruned.json`).

### Breaking Changes
- **Category taxonomy:** Retired `KOL & Creators` and replaced it with `Activists & Advocates`. The four standard `category_tab` values are now:
  - `NGOs & Advocacy` (`1,887`)
  - `Activists & Advocates` (`203`)
  - `Magazines & Media` (`66`)
  - `Podcasts & Newsletters` (`55`)
- **Controlled vocabulary:** Replaced 734 free-form `thematic_tags` with an **18-tag controlled vocabulary** (`10` Layer 1 core issue tags + `8` Layer 2 service/work mode modifiers). Every record must carry at least one Layer 1 core tag.
- **Banned generic tags:** Removed free-form and broad tags including generic `Legal Aid` (replaced by survivor-specific `Survivor Legal Aid`), `GBV`, `Women's Rights`, `Human Rights`, and `Humanitarian`.
- **Canonical regions & status:** Normalized `region_name` to 11 exact strings (e.g., `Middle East and North Africa (MENA)`, `Latin America and the Caribbean`) and `activity_status` to `Active` (`2,029`) or `Unknown` (`182`).

### Added
- **Data expansion (Wave 2):** Researched and live-verified **1,323** raw specialist records across 10 parallel batches (`166` cross-batch/baseline duplicates archived), bringing the final dataset to **2,211** unique verified records:
  - `Child Sexual Abuse & Exploitation (CSAE)`: `39` → **`495`** (+456)
  - `Sexual Violence & Rape Crisis`: `268` → **`642`** (+374)
  - `Domestic & Intimate Partner Violence`: `320` → **`563`** (+243)
  - `Trafficking & Sexual Exploitation`: `73` → **`284`** (+211)
  - `Tech-Facilitated GBV (TFGBV)`: `63` → **`233`** (+170)
  - `Harmful Practices (FGM & Child Marriage)`: `68` → **`144`** (+76)
  - `Sexual Harassment`: `39` → **`111`** (+72)
  - `Femicide`: `60` → **`110`** (+50)
  - `Conflict-Related Sexual Violence (CRSV)`: `36` → **`103`** (+67)
  - Thin regions expanded: `Central Asia` (`23` → **`61`**), `East Asia` (`38` → **`105`**), `Southeast Asia` (`59` → **`136`**), `International and Global Networks` (`59` → **`171`**).
- **Frontend filtering (`build/build_site.py`):**
  - Dual-layer controlled-vocabulary tag filter panel (10 Layer 1 + 8 Layer 2 chips) with live cross-filtered counts and multi-select **AND** logic.
  - Active tags bar with single-tag removal and **Clear tags**.
  - Clickable tags inside table rows to toggle filters directly.
  - `Activity` status dropdown (`Active` / `Unknown`).
  - Inline **Source ↗** link per row pointing to `source_urls[0]`.
  - Shareable `?tag=` URL query parameter alongside `?tab=` and `?region=` (legacy `?tab=kol` maps cleanly to `Activists & Advocates`).
- **Pipeline & documentation:**
  - `data/NGO-SPEC-R3.md` — unified global inclusion standard and 18-tag controlled vocabulary.
  - `data/R3-REPORT.md` — full Wave 1/2/3 audit report, 11×4 region/category matrix, tag counts, QA-40 results, and gap notes.
  - `data/r3-pruned.json` — transparent archive of all 787 pruned/deduplicated entries with `pruned_reason` and `pruned_note`.
  - `data/r3-qa-40.json` — independent stratified 40-record live QA report.
  - `data/r3-url-probe.json` and `build/probe_urls.py` — HTTP liveness probe distinguishing `200 OK`, `3xx`, `403/429/Cloudflare`, and `404/DNS/parked`.
  - `build/merge_r3.py` — deduplication and strict schema/controlled-vocabulary validator.
  - `data/r3-stats.json` — machine-readable release summary.

### Removed
- **Unified global standard:** Removed all *16 Days of Activism* campaign framing and the Round 2 MENA-only relaxed humanitarian/medical exception across specs, copy, and UI chrome.
- **Wave 1 & QA pruning (`787` total archived in `data/r3-pruned.json`):**
  - `380` `non_core_kol` (fashion, lifestyle, entertainment, and general feminist influencers without core anti-GBV/SV/CSAE work)
  - `169` `duplicate` (normalized domain / name deduplication across baseline and Wave 2 batches)
  - `155` `out_of_scope_general_org` (general legal aid, broad human rights, or general humanitarian/medical relief without a dedicated GBV/SV/CSAE program)
  - `80` `out_of_scope_general_media` (broad newsrooms and media-freedom outlets without a dedicated GBV/SV/CSAE vertical)
  - `2` `dead_domain` (hijacked/parked domains)
  - `1` `other` (`mena-16days-palestine`, seasonal campaign page)

### Fixed
- **Data hygiene (global sweep across all 2,211 records):**
  - Cleared `19` spurious 4-digit `"2008"` values in `social_handles.facebook` parsed from XML namespaces.
  - Replaced `82` `contact_channel` URLs pointing to WordPress plugin `.css` assets with each organisation's verified `website_url`.
  - Removed `11` `.css`/asset URLs from `source_urls`.
  - Replaced dead `/contact-us/` link on `ngo-af-wrapa-nigeria` with its live homepage `https://wrapanigeria.org/`.
- **QA-40 remediation:** Pruned `r3-csae-row-3-butterflies-child-rights` (GoDaddy parked domain), `r3-cfh-african-centre-for-the-treatment-and-rehabilitation` (general torture rehab without dedicated CRSV/GBV program), and `kol-na-roxane-gay` (broad cultural critic newsletter).
- **UI polish (`build/build_site.py`):**
  - Fixed duplicate dropdown carets on `<select>` filter controls.
  - Increased column spacing (`24px`) in the 4-column Region index grid.
  - Enabled `flex-wrap: wrap` on category tabs to eliminate horizontal clipping at `769px` tablet width.

### Changed
- Updated `README.md`, `data/README.md`, `CONTRIBUTING.md`, and `docs/data-dictionary.md` to reflect R3 standards, schema, and record counts.
- Rebuilt self-contained `index.html` (`2,649,764` bytes; verified `0` JS console errors locally via browser check and `node --check`).

### Verification
- `python3 build/merge_r3.py`: `0` invalid tags, `0` missing Layer 1 tags, `0` legacy `KOL & Creators`, `0` generic `Legal Aid`, `0` duplicate normalized domains, `0` non-standard regions/statuses.
- Independent 40-record live QA (`data/r3-qa-40.json`): `29 PASS`, `9 WARN`, `2 FAIL` (both `FAIL`s and actionable `WARN`s remediated above); `0` privacy/personal-email issues.
- Local browser verification (`http://127.0.0.1:8000/`): `0` console errors; Layer 1 + Layer 2 AND filtering confirmed (`Child Sexual Abuse & Exploitation (CSAE)` → `495`, `+ Crisis Helpline` → `142`).

## [2.1.0] — 2026-11-30
- Expanded NGOs & Advocacy to `1,071` records (`1,675` total) with Round 3 Jev verification (`1fd1cb3`, `69095e9`).

## [2.0.0] — 2026-11-29
- Completed Round 2 global NGO re-search (`882` → `1,110` records, documented in `data/R2-REPORT.md`).
- Rebranded directory to **Anti-GBV Map** (`9379639`) and refined typography (`3f5cad8`).

## [1.0.0] — 2026-11-25
- Initial release (`882` verified records across 11 regional divisions, documented in `data/NGO-SPEC.md`).
