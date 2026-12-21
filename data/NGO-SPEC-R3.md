# Anti-GBV Map — Round 3 Data Specification (`NGO-SPEC-R3.md`)

**Status:** Active (R3 Phase 1 — Data Foundation Overhaul & Expansion)  
**Baseline backup:** `data/platforms.v1675.bak.json` (1,675 records, commit `1fd1cb3`)  
**Scope:** Global, year-round professional reference directory for practitioners working on **anti-GBV, anti-sexual violence, and child sexual abuse & exploitation (CSAE) prevention**.

---

## 1. Unified Global Standard (No Campaign Framing)

- Remove all **"16 Days of Activism"** campaign positioning.
- Remove the Round 2 **"MENA-only relaxed humanitarian/medical exception"**.
- Apply one consistent inclusion threshold globally across all 11 regions and all 4 categories.

---

## 2. Controlled Vocabulary (`thematic_tags` — 18 Standard Values Only)

Free-form tags are prohibited. Every `thematic_tags` entry must be an exact match to one of the 18 values below.

### Layer 1 — Core Issue Tags (≥ 1 REQUIRED per record; determines inclusion)
1. `Domestic & Intimate Partner Violence`
2. `Sexual Violence & Rape Crisis`
3. `Child Sexual Abuse & Exploitation (CSAE)`
4. `Tech-Facilitated GBV (TFGBV)`
5. `Sexual Harassment`
6. `Conflict-Related Sexual Violence (CRSV)`
7. `Harmful Practices (FGM & Child Marriage)`
8. `Trafficking & Sexual Exploitation`
9. `Femicide`
10. `GBV (Cross-cutting)` *(only for multi-issue anti-GBV coalitions, alliances, or dedicated GBV funds; do not overuse)*

### Layer 2 — Service & Work Mode Tags (modifier only; CANNOT justify inclusion alone)
11. `Crisis Helpline`
12. `Shelter & Safe House`
13. `Survivor Legal Aid` *(GBV/SV/CSAE survivor-specific only; generic `Legal Aid` is banned)*
14. `Medical & Psychosocial (MHPSS)`
15. `Prevention & Education`
16. `Policy & Legal Reform`
17. `Research & Data`
18. `Funding & Grants`

---

## 3. Standard Categories (`category_tab` — 4 Values Only)

`KOL & Creators` is retired and replaced by `Activists & Advocates`.

1. `NGOs & Advocacy` — Dedicated anti-GBV, anti-SV, and CSAE prevention NGOs, shelters, rape crisis centres, child advocacy centres, survivor legal aid providers, helplines, coalitions, and dedicated funds.
2. `Activists & Advocates` — Frontline activists, survivor advocates, specialized lawyers/scholars, investigative journalists, and organisation founders whose **core work** is anti-GBV, anti-sexual violence, or CSAE protection.
3. `Magazines & Media` — Specialist publications, investigative desks, and media platforms focused on GBV, sexual violence, femicide, or child protection.
4. `Podcasts & Newsletters` — Specialist podcasts and newsletters focused on GBV, sexual violence, or CSAE prevention and survivor support.

---

## 4. Explicit Exclusion List

Do **not** include (and prune from existing baseline into `data/r3-pruned.json`):
- **Generic organisations** without an explicit, dedicated GBV / sexual violence / CSAE program (e.g., general legal aid societies, broad human rights groups, general humanitarian/medical relief agencies, general charities, broad women's empowerment/business networks, non-dedicated government ministries).
- **Non-core influencers / KOLs**: Fashion, lifestyle, entertainment, wellness, or general feminist bloggers/celebrities who post everyday content and only occasionally repost GBV topics.
- **Broad media**: General newsrooms or media-freedom groups without a dedicated GBV/SV/CSAE vertical.
- **Dead, parked, or unreachable domains** (note: HTTP `403`/`429`/Cloudflare anti-bot responses are **not** dead links and must never be pruned solely for 403).
- **Duplicates** (matched by normalized domain or organization name).

Every pruned record must be archived in `data/r3-pruned.json` with its original fields plus `pruned_reason` (`non_core_kol`, `out_of_scope_general_org`, `out_of_scope_general_media`, `dead_domain`, `duplicate`, or `other` with a concise note).

---

## 5. Standard Regions & Activity Status

### `region_name` (11 exact values)
- `Europe`
- `North America`
- `Latin America and the Caribbean`
- `Sub-Saharan Africa`
- `Middle East and North Africa (MENA)`
- `South Asia`
- `Southeast Asia`
- `East Asia`
- `Central Asia`
- `Oceania`
- `International and Global Networks`

### `activity_status` (2 exact values)
- `Active`
- `Unknown`
*(Move any long explanatory notes into `why_relevant`.)*

---

## 6. Evidence, Privacy & Schema Rules

- Every new or modified record must include `source_urls` pointing to pages **actually opened and verified** in this session.
- **No personal emails or personal phone numbers** — only official/generic institutional channels (e.g., `info@`, `contact@`, official contact page URL, or `Unknown`).
- Strict deduplication by **normalized domain** (ignoring `www.`, protocol, trailing slashes, and excluding shared social host root domains like `instagram.com`, `facebook.com`, `x.com`, `linkedin.com`, `youtube.com`, `substack.com`, where full normalized handle/path is used) **plus normalized `platform_name`**.
- Output schema keeps all 23 existing fields (`id`, `continent`, `region_id`, `region_name`, `country_or_scope`, `category_tab`, `platform_name`, `platform_type`, `contact_person`, `followers_estimate`, `avatar_url`, `ngo_affinity`, `languages`, `website_url`, `social_handles`, `relevance_score`, `thematic_tags`, `why_relevant`, `contact_channel`, `activity_status`, `verification_label`, `verified_at`, `source_urls`).
