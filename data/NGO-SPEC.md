# NGO expansion — record spec (2026-11-25)

Project: Team 3 Global Digital Platform Map for the 2026 "16 Days of Activism against Gender-Based Violence" campaign, Palestine («وبعدين؟ – And Then What?»).
Goal of this round: add **more NGOs and advocacy organisations whose core work is violence against women / gender-based violence (GBV) — shelters, hotlines, legal aid, feminist coalitions, women's funds, GBV coordination bodies**, including ones that publish about Palestine / Gaza / OPT. NGOs are the amplification targets: the team will DM or email them to repost UNFPA-approved campaign content.

## Output
Write one JSON file per researcher: `data/ngo-<slug>.json` — a **JSON array** of record objects, nothing else. Use UTF-8, no trailing commentary, no markdown fence.
Every record must have exactly these keys (same schema as the existing dataset in `data/platforms.json`):

```json
{
  "id": "ngo-<region-suffix>-<kebab-name>",
  "continent": "Europe",
  "region_id": 1,
  "region_name": "Europe",
  "country_or_scope": "United Kingdom",
  "category_tab": "NGOs & Advocacy",
  "platform_name": "Official organisation name, as the org writes it (add local script / acronym in parentheses if standard)",
  "platform_type": "NGO / Women's Rights Organisation",
  "contact_person": "Named public contact if the site names one (e.g. 'Rania Al-Sayed, Advocacy Lead'), else \"Unknown\"",
  "followers_estimate": "",
  "avatar_url": "",
  "ngo_affinity": "",
  "languages": ["en"],
  "website_url": "https://…",
  "social_handles": {"facebook": "", "instagram": "", "x": "", "linkedin": "", "youtube": ""},
  "relevance_score": "High",
  "thematic_tags": ["GBV", "Shelter", "Legal Aid"],
  "why_relevant": "One or two factual sentences: what the org does on GBV, and why it is a useful amplifier (audience, mandate, Palestine/OPT work). No adjectives you cannot source.",
  "contact_channel": "https://…/contact/ (the org's own public contact page or public email found on it)",
  "activity_status": "Active",
  "verification_label": "Verified",
  "verified_at": "2026-11-25",
  "source_urls": ["https://…", "https://…"]
}
```

`platform_type` may instead be `"Women's Fund / Funder"`, `"UN / Institutional Partner"`, `"Legal Aid / Human Rights NGO"`, `"Network / Coalition"`, `"Shelter / Service Provider"`, `"Research / Advocacy Institute"` — whichever is accurate.
`followers_estimate` and `avatar_url` stay `""` for NGOs (this round is not about follower counts).
`social_handles` — only the platform names you actually saw on the site or its footer; leave others `""`. Never guess a handle.
`languages` — ISO-ish short codes of the site's languages (`en`, `ar`, `fr`, `es`, `ru`, `sw`, `pt`, `tr`, `fa`).

## Rules (strict)
1. **Open every page you cite.** A record's `source_urls` must be pages you actually fetched this session and that loaded. Never cite a search-result snippet, a Facebook page you could not open, or a URL you did not request.
2. Listed `source_urls` in `data/ngo-existing-names.txt` are already in the dataset. **Do not duplicate them** (check name, acronym, and domain). Do not add a second record for an org already there under another name.
3. Relevance bar: the organisation's **own published work** must be about violence against women / GBV / women's protection (shelter, hotline, legal aid, FGM, trafficking, domestic violence, sexual violence, GBV in conflict), or feminist organising with GBV as a named programme. A generic human-rights NGO with no GBV programme is out. A general women's-rights org qualifies only if a GBV programme is visible on its site.
4. `verification_label`:
   - `"Verified"` — you opened the org's own site and confirmed the GBV work there.
   - `"Reported"` — the org's own site would not load (blocked, 403, geo) and you confirmed the work only through another page you did open (UN partner list, fund grantee list, Wikipedia). Say which in `source_urls`, and mention that the official site did not load in `why_relevant`.
   - No other labels. Never invent a URL, email, name, date, or programme.
5. `contact_channel`: the org's public contact page URL, or a public generic email printed on that page (`info@…`, `contact@…`). No personal emails scraped from anywhere else; no LinkedIn guessing.
6. `activity_status`: `"Active"` only if you saw dated activity on the site (2025 or 2026 news, report, campaign). Otherwise `"Unknown"`.
7. Prefer organisations with a **real website** and a visible contact route — those are what the outreach team can actually use. Social-only orgs are acceptable only if the bio carries the GBV mandate and a contact route.
8. Quality over quota: **never pad**. If a region genuinely yields fewer, deliver fewer and write the reason in your final message.

## Region ids
1 Europe · 2 North America · 3 South Asia · 4 Southeast Asia · 5 East Asia · 6 Central Asia · 7 Middle East and North Africa (MENA) · 8 Sub-Saharan Africa · 9 Latin America and the Caribbean · 10 Oceania · 11 International and Global Networks

`region_name` must be the exact string above for that id. `continent` is `Europe`, `North America`, `Asia`, `MENA`, `Sub-Saharan Africa`, `Latin America & Caribbean`, `Oceania` or `Global`.

## Final message back
Count of records, file path, the split by country, how many are `Verified` vs `Reported`, and every gap you hit (site blocked, no contact page, org turned out not to be GBV). Keep it short.
