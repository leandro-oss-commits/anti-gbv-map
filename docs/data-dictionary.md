# Data dictionary

One record = one platform, organisation or creator. Canonical file: `data/platforms.json` (JSON array). Flat export: `data/platforms.csv` (lists joined with `;`).

| field | type | notes |
|---|---|---|
| `id` | string | stable slug, `ngo-<region>-<kebab-name>` or `kol-<region>-<kebab-name>` |
| `continent` | string | `Europe`, `North America`, `Asia`, `MENA`, `Sub-Saharan Africa`, `Latin America & Caribbean`, `Oceania`, `Global` |
| `region_id` | int | 1–11, see README |
| `region_name` | string | exact label for the region id |
| `country_or_scope` | string | country, or `Global` for multi-country bodies |
| `category_tab` | string | `NGOs & Advocacy`, `KOL & Creators`, `Magazines & Media`, `Podcasts & Newsletters` |
| `platform_name` | string | the name as the organisation or person writes it |
| `platform_type` | string | see README table |
| `contact_person` | string | named public contact only if the site names one, else `Unknown` |
| `followers_estimate` | string | only from a page that could be opened without signing in; blank means hidden, never estimated |
| `avatar_url` | string | creator avatar; NGOs usually blank |
| `ngo_affinity` | string | observed affiliation of a creator, blank rather than inferred |
| `languages` | string[] | ISO-ish codes: `en`, `ar`, `es`, `pt`, `fr`, `id`, `sw`, `ru` |
| `website_url` | string | canonical site |
| `social_handles` | object | `facebook`, `instagram`, `x`, `linkedin`, `youtube` — full URLs or handles, blank when not seen on the page |
| `relevance_score` | string | `High` (GBV / women's protection is the mandate or a named programme) or `Medium` (adjacent mandate, strong audience) |
| `thematic_tags` | string[] | `GBV`, `Palestine`, `Shelter`, `Legal Aid`, `FGM`, `CRSV`, `Trafficking`, … |
| `why_relevant` | string | one or two sourced sentences: what they do, why they can amplify |
| `contact_channel` | string | public contact page URL or generic public email printed on that page |
| `activity_status` | string | `Active` (dated 2025/26 activity on the site) or `Unknown` |
| `verification_label` | string | `Verified` (own site opened and matched) or `Reported` (own site unreachable, confirmed elsewhere) |
| `verified_at` | string | `YYYY-MM-DD` of the check |
| `source_urls` | string[] | the pages actually fetched for this record |

## Counting rules

- A record counts once. Dedupe is by normalised domain, then by name.
- `Verified` / `Reported` are the only two labels. There is no "probably".
- `activity_status: Active` requires dated evidence, not an undated about-page.
