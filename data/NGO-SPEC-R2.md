# NGO expansion round 2 — record spec (2026-11-29)

Project: Team 3 Global Digital Platform Map · 2026 "16 Days of Activism against Gender-Based Violence" · Palestine («وبعدين؟ – And Then What?»).

## What changed vs round 1 (`NGO-SPEC.md`)
Round 1 required the organisation's **own work to be GBV and nothing else**. That excluded humanitarian, medical, reproductive-health and digital-rights organisations. Round 2 widens the bar:

**In scope (any one is enough):**
- GBV / violence against women and girls: shelters, hotlines, rape crisis, legal aid, FGM, trafficking, domestic and sexual violence, GBV in conflict and emergencies.
- Women's protection, women's dignity, women's safety, feminist legal and policy advocacy, women's funds, feminist media and networks.
- **MENA only, explicitly widened:** humanitarian response, medical aid, health, emergency relief and displacement response organisations operating in Palestine / Gaza / Lebanon / Jordan / Egypt / Syria / Yemen / Iraq are in scope even when GBV is not their headline mandate — because in this campaign they are the actors carrying women's protection on the ground.

**Still out:** generic human-rights NGOs with no women's-protection angle, men's organisations, political parties, government ministries (except where a national women's ministry is the only actor — mark it `UN / Institutional Partner`), dead or parked domains, orgs whose site does not load and has no reachable alternative page.

## Output
One JSON array per researcher at the path you were given (`data/r2-ngo-<slug>.json`), UTF-8, no markdown fence, no commentary in the file. Same schema as `data/platforms.json`:

```json
{
  "id": "ngo-r2-<region-suffix>-<kebab-name>",
  "continent": "Europe",
  "region_id": 1,
  "region_name": "Europe",
  "country_or_scope": "United Kingdom",
  "category_tab": "NGOs & Advocacy",
  "platform_name": "Official name as the org writes it (local script / acronym in parentheses)",
  "platform_type": "NGO / Women's Rights Organisation",
  "contact_person": "Named public contact if the site names one, else \"Unknown\"",
  "followers_estimate": "",
  "avatar_url": "",
  "ngo_affinity": "",
  "languages": ["en"],
  "website_url": "https://…",
  "social_handles": {"facebook": "", "instagram": "", "x": "", "linkedin": "", "youtube": ""},
  "relevance_score": "High",
  "thematic_tags": ["GBV", "Shelter"],
  "why_relevant": "One or two factual sentences on what the org does and why it can amplify the campaign. No adjectives you cannot source.",
  "contact_channel": "https://…/contact/ or a public generic email printed on that page",
  "activity_status": "Active",
  "verification_label": "Verified",
  "verified_at": "2026-11-29",
  "source_urls": ["https://…"]
}
```

`platform_type` ∈ `NGO / Women's Rights Organisation`, `Women's Fund / Funder`, `UN / Institutional Partner`, `Legal Aid / Human Rights NGO`, `Network / Coalition`, `Shelter / Service Provider`, `Research / Advocacy Institute`, `Humanitarian / Medical Aid Organisation` (MENA only).
`relevance_score` ∈ `High` (GBV/women's protection is core or a named programme) / `Medium` (adjacent mandate, strong audience, MENA humanitarian).
`followers_estimate` and `avatar_url` stay `""` this round.

## Rules (strict)
1. **Open every page you cite.** `source_urls` = pages you actually fetched this session that loaded. Never cite a search snippet, an unopened Facebook page, or a guessed URL.
2. **Dedupe first.** `data/r2-existing-ngos.txt` lists the 288 NGOs already in the dataset (name | domain | country). Do not add an org already there under any name, acronym or domain. Check domain, not just name.
3. **Also dedupe within your own output** and against other regions: one record per organisation, assigned to its headquarters country.
4. `verification_label`:
   - `Verified` — you opened the org's own site and confirmed the work.
   - `Reported` — own site blocked/403/geo, work confirmed on another page you did open (UN partner list, funder grantee list, Wikipedia); say which, and note in `why_relevant` that the official site did not load.
5. `contact_channel`: public contact page or generic email found on that page. No scraped personal emails, no LinkedIn guessing.
6. `activity_status`: `Active` only with dated activity (2025/2026 news, report, campaign) on the site; otherwise `Unknown`.
7. Prefer orgs with a real website and a visible contact route — the outreach team has to be able to reach them.
8. **Quality over quota. Never pad.** If a country/region yields fewer citable orgs, deliver fewer and say why in your final message.
9. `languages`: ISO-ish short codes of the site's languages (`en`, `ar`, `fr`, `es`, `pt`, `ru`, `sw`, `tr`, `fa`, `id`, `zh`).
10. British/international spelling in `why_relevant`. No em-dash-free AI phrasing; keep it factual and short.

## Region ids
1 Europe · 2 North America · 3 South Asia · 4 Southeast Asia · 5 East Asia · 6 Central Asia · 7 Middle East and North Africa (MENA) · 8 Sub-Saharan Africa · 9 Latin America and the Caribbean · 10 Oceania · 11 International and Global Networks

`continent` ∈ `Europe`, `North America`, `Asia`, `MENA`, `Sub-Saharan Africa`, `Latin America & Caribbean`, `Oceania`, `Global`.
`region_name` must be the exact string above for that id.

## Final message back (keep it under 200 words)
Count of records, file path, split by country, Verified vs Reported count, and every gap: site blocked, no contact page, org turned out not to be in scope. No prose beyond that.
