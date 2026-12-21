# Data Dictionary (R3)

One record = one verified organisation, activist/advocate, specialist media outlet, or specialist podcast/newsletter.  
Canonical file: `data/platforms.json` (JSON array, **2,211 records**). Flat export: `data/platforms.csv` (lists joined with `; `).

| Field | Type | Notes |
|---|---|---|
| `id` | string | Stable unique slug (e.g., `r3-csae-gne-...`, `r3-sv-neo-...`, `ngo-...`, `kol-...`) |
| `continent` | string | `Europe`, `North America`, `Asia`, `MENA`, `Sub-Saharan Africa`, `Latin America & Caribbean`, `Oceania`, `Global` |
| `region_id` | int | `1`–`11` matching the 11 standard regions below |
| `region_name` | string | Exact label: `Europe`, `North America`, `South Asia`, `Southeast Asia`, `East Asia`, `Central Asia`, `Middle East and North Africa (MENA)`, `Sub-Saharan Africa`, `Latin America and the Caribbean`, `Oceania`, `International and Global Networks` |
| `country_or_scope` | string | Country, sub-region, or `Global` |
| `category_tab` | string | Exact 4 values: `NGOs & Advocacy`, `Activists & Advocates`, `Magazines & Media`, `Podcasts & Newsletters` |
| `platform_name` | string | Official name of the organisation, publication, podcast, or advocate |
| `platform_type` | string | Role/type label (e.g., `NGO / Women's Rights Organisation`, `Shelter / Service Provider`, `Survivor Advocate`, `Legal Advocate`, `Scholar / Researcher`, `Investigative Journalist`) |
| `contact_person` | string | Named public contact only if explicitly published on the site, else `Unknown` |
| `followers_estimate` | string | Observed public follower count where available; blank when hidden or not applicable |
| `avatar_url` | string | Cached local avatar path where available; otherwise blank |
| `ngo_affinity` | string | Observed organisational affiliation, blank rather than inferred |
| `languages` | string[] | Language codes (e.g., `en`, `es`, `fr`, `pt`, `ar`, `de`, `ja`, `ko`, `zh`, `ru`) |
| `website_url` | string | Canonical official URL |
| `social_handles` | object | `{facebook, instagram, x, linkedin, youtube}` — verified handles/URLs only, blank when absent |
| `relevance_score` | string | `High` or `Medium` |
| `thematic_tags` | string[] | **Controlled vocabulary ONLY (18 exact tags)** — must contain ≥ 1 Layer 1 core tag |
| `why_relevant` | string | Concise, sourced summary of dedicated anti-GBV / anti-SV / CSAE work |
| `contact_channel` | string | Public generic email, official contact page URL, or `Unknown` (never personal emails/phones) |
| `activity_status` | string | Exact 2 values: `Active` or `Unknown` |
| `verification_label` | string | `Verified` or `Reported` |
| `verified_at` | string | `YYYY-MM-DD` of verification check |
| `source_urls` | string[] | Pages actually opened and verified for the record |

## Controlled Vocabulary (`thematic_tags` — 18 Exact Values)

### Layer 1 — Core Issue Tags (≥ 1 required per record)
- `Domestic & Intimate Partner Violence`
- `Sexual Violence & Rape Crisis`
- `Child Sexual Abuse & Exploitation (CSAE)`
- `Tech-Facilitated GBV (TFGBV)`
- `Sexual Harassment`
- `Conflict-Related Sexual Violence (CRSV)`
- `Harmful Practices (FGM & Child Marriage)`
- `Trafficking & Sexual Exploitation`
- `Femicide`
- `GBV (Cross-cutting)` *(multi-issue anti-GBV coalitions/funds only)*

### Layer 2 — Service & Work Mode Tags (modifiers only)
- `Crisis Helpline`
- `Shelter & Safe House`
- `Survivor Legal Aid` *(GBV/SV/CSAE survivor-specific only; generic `Legal Aid` is banned)*
- `Medical & Psychosocial (MHPSS)`
- `Prevention & Education`
- `Policy & Legal Reform`
- `Research & Data`
- `Funding & Grants`

## Rules

- Deduplication: normalized domain (using full path on shared social/journal hosts) plus normalized `platform_name`.
- No record may be removed silently; pruned entries are archived in `data/r3-pruned.json` with `pruned_reason`.
- HTTP `403`/`429`/Cloudflare anti-bot responses are never treated as dead domains.
