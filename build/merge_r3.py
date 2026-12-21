#!/usr/bin/env python3
"""Wave 3 merge, deduplication, and strict controlled-vocabulary validator for R3 Phase 1.

Inputs:
  - data/r3-w1-kept-all.json  (1,057 audited Wave 1 records)
  - data/r3-pruned-w1.json    (618 Wave 1 pruned records)
  - Wave 2A & 2B JSON files:
      data/r3-tfgbv.json
      data/r3-csae-global-na-eu.json
      data/r3-sv-na-eu-oc.json
      data/r3-csae-row.json
      data/r3-sv-row.json
      data/r3-thin-asia-oc-global.json
      data/r3-crsv-femicide-hp.json
      data/r3-media-podcasts.json
      data/r3-activists.json
      data/r3-trafficking-regions.json

Outputs:
  - data/r3-pruned.json       (Wave 1 pruned + any cross-batch/Wave 2 duplicate/dead pruned)
  - data/platforms.json       (and root platforms.json)
  - data/platforms.csv        (and root platforms.csv)
  - data/r3-stats.json        (full summary stats for R3-REPORT.md)
"""
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

LAYER1_TAGS = {
    "Domestic & Intimate Partner Violence",
    "Sexual Violence & Rape Crisis",
    "Child Sexual Abuse & Exploitation (CSAE)",
    "Tech-Facilitated GBV (TFGBV)",
    "Sexual Harassment",
    "Conflict-Related Sexual Violence (CRSV)",
    "Harmful Practices (FGM & Child Marriage)",
    "Trafficking & Sexual Exploitation",
    "Femicide",
    "GBV (Cross-cutting)",
}
LAYER2_TAGS = {
    "Crisis Helpline",
    "Shelter & Safe House",
    "Survivor Legal Aid",
    "Medical & Psychosocial (MHPSS)",
    "Prevention & Education",
    "Policy & Legal Reform",
    "Research & Data",
    "Funding & Grants",
}
ALLOWED_TAGS = LAYER1_TAGS | LAYER2_TAGS

ALLOWED_CATEGORIES = {
    "NGOs & Advocacy",
    "Activists & Advocates",
    "Magazines & Media",
    "Podcasts & Newsletters",
}

REGION_MAP = {
    "Europe": (1, "Europe"),
    "North America": (2, "North America"),
    "Latin America and the Caribbean": (3, "Latin America"),
    "Sub-Saharan Africa": (4, "Africa"),
    "Middle East and North Africa (MENA)": (5, "MENA"),
    "South Asia": (6, "Asia"),
    "Southeast Asia": (7, "Asia"),
    "East Asia": (8, "Asia"),
    "Central Asia": (9, "Asia"),
    "Oceania": (10, "Oceania"),
    "International and Global Networks": (11, "Global"),
}
ALLOWED_REGIONS = set(REGION_MAP.keys())
ALLOWED_STATUS = {"Active", "Unknown"}

EXPECTED_KEYS = [
    "id", "continent", "region_id", "region_name", "country_or_scope",
    "category_tab", "platform_name", "platform_type", "contact_person",
    "followers_estimate", "avatar_url", "ngo_affinity", "languages",
    "website_url", "social_handles", "relevance_score", "thematic_tags",
    "why_relevant", "contact_channel", "activity_status",
    "verification_label", "verified_at", "source_urls",
]

SOCIAL_HOSTS = {
    "instagram.com", "facebook.com", "x.com", "twitter.com",
    "linkedin.com", "youtube.com", "tiktok.com", "substack.com",
    "linktr.ee", "t.me", "bsky.app", "podcasts.apple.com",
    "open.spotify.com", "en.wikipedia.org", "wikipedia.org",
    "scholar.google.com", "orcid.org", "journals.sagepub.com",
    "link.springer.com", "tandfonline.com", "onlinelibrary.wiley.com",
    "sciencedirect.com", "bristoluniversitypress.co.uk", "home.liebertpub.com",
    "amazon.com", "medium.com", "github.com",
}

INPUT_FILES = [
    "r3-w1-kept-all.json",
    "r3-tfgbv.json",
    "r3-csae-global-na-eu.json",
    "r3-sv-na-eu-oc.json",
    "r3-csae-row.json",
    "r3-sv-row.json",
    "r3-thin-asia-oc-global.json",
    "r3-crsv-femicide-hp.json",
    "r3-media-podcasts.json",
    "r3-activists.json",
    "r3-trafficking-regions.json",
]

CSV_FIELDS = [
    "id", "category_tab", "region_id", "region_name", "continent",
    "country_or_scope", "platform_name", "platform_type", "contact_person",
    "contact_channel", "website_url", "followers_estimate", "languages",
    "relevance_score", "thematic_tags", "activity_status",
    "verification_label", "verified_at", "source_urls", "ngo_affinity",
    "why_relevant", "avatar_url",
]


def norm_domain_key(url: str) -> str:
    u = (url or "").strip().lower()
    if not u.startswith(("http://", "https://")):
        return ""
    p = urlparse(u)
    host = p.netloc.removeprefix("www.")
    if host in SOCIAL_HOSTS or any(host.endswith("." + s) for s in SOCIAL_HOSTS):
        path = p.path.rstrip("/")
        return f"{host}{path}" if path else ""
    return host


def norm_name_key(name: str) -> str:
    n = (name or "").strip().lower()
    n = re.sub(r"\s*\(@[^)]+\)\s*", "", n)
    n = re.sub(r"[^a-z0-9\u00c0-\u024f\u0400-\u04ff\u0600-\u06ff\u4e00-\u9fff\u3040-\u30ff\uac00-\ud7af]+", " ", n)
    return " ".join(n.split())


def main():
    pruned = json.load(open(DATA / "r3-pruned-w1.json", encoding="utf-8"))
    # Keep track of canonical records
    merged = []
    seen_ids = set()
    seen_doms = {}
    seen_names = {}
    source_counts = {}
    dup_drops = Counter()

    for fname in INPUT_FILES:
        fpath = DATA / fname
        if not fpath.exists():
            print(f"ERROR: missing {fpath}", file=sys.stderr)
            sys.exit(1)
        arr = json.load(open(fpath, encoding="utf-8"))
        kept_from_file = 0
        dropped_from_file = 0
        for rec in arr:
            r = dict(rec)
            # Normalize region_name / id / continent using canonical table
            reg = r.get("region_name", "")
            if reg == "MENA, incl. Palestine":
                reg = "Middle East and North Africa (MENA)"
            elif reg == "Latin America & Caribbean":
                reg = "Latin America and the Caribbean"
            if reg not in REGION_MAP:
                print(f"ERROR: invalid region '{reg}' in {r.get('id')}", file=sys.stderr)
                sys.exit(1)
            r["region_name"] = reg
            # Keep existing region_id/continent if valid; harmonize to baseline convention
            if r.get("region_id") is None:
                r["region_id"], r["continent"] = REGION_MAP[reg]

            # Normalize activity_status
            st = (r.get("activity_status") or "").strip()
            if st not in ALLOWED_STATUS:
                if st and st != "Unclear":
                    r["why_relevant"] = f"{(r.get('why_relevant') or '').strip()} [Status note: {st}]".strip()
                r["activity_status"] = "Unknown"

            # Dedupe by domain key & name key
            dk = norm_domain_key(r.get("website_url", ""))
            nk = norm_name_key(r.get("platform_name", ""))
            dup_of = None
            dup_kind = None
            if dk and dk in seen_doms:
                dup_of = seen_doms[dk]
                dup_kind = "domain"
            elif nk and nk in seen_names:
                dup_of = seen_names[nk]
                dup_kind = "name"

            if dup_of:
                dropped_from_file += 1
                dup_drops[fname] += 1
                pr = dict(rec)
                pr["pruned_reason"] = "duplicate"
                pr["pruned_note"] = f"Duplicate ({dup_kind}) of {dup_of} during R3 merge from {fname}"
                pruned.append(pr)
                continue

            # Ensure unique ID
            rid = r.get("id", "")
            if not rid or rid in seen_ids:
                base = rid or "r3-item"
                i = 2
                while f"{base}-{i}" in seen_ids:
                    i += 1
                r["id"] = f"{base}-{i}"
            seen_ids.add(r["id"])
            if dk:
                seen_doms[dk] = r["id"]
            if nk:
                seen_names[nk] = r["id"]

            # Ensure exact key order and no extra keys
            ordered = {k: r.get(k, [] if k in ("languages", "thematic_tags", "source_urls") else ({} if k == "social_handles" else "")) for k in EXPECTED_KEYS}
            merged.append(ordered)
            kept_from_file += 1
        source_counts[fname] = {"input": len(arr), "kept": kept_from_file, "dups_dropped": dropped_from_file}
        print(f"  {fname}: in={len(arr)} kept={kept_from_file} dup_dropped={dropped_from_file}")

    # Strict post-merge validation
    errors = []
    dom_check = set()
    for r in merged:
        rid = r["id"]
        if r["category_tab"] not in ALLOWED_CATEGORIES:
            errors.append(f"{rid}: bad category_tab={r['category_tab']!r}")
        if r["category_tab"] == "KOL & Creators":
            errors.append(f"{rid}: legacy KOL & Creators found")
        if r["region_name"] not in ALLOWED_REGIONS:
            errors.append(f"{rid}: bad region_name={r['region_name']!r}")
        if r["activity_status"] not in ALLOWED_STATUS:
            errors.append(f"{rid}: bad activity_status={r['activity_status']!r}")
        tags = r["thematic_tags"]
        if not isinstance(tags, list) or not tags:
            errors.append(f"{rid}: empty thematic_tags")
        else:
            for t in tags:
                if t not in ALLOWED_TAGS:
                    errors.append(f"{rid}: invalid tag={t!r}")
                if t == "Legal Aid":
                    errors.append(f"{rid}: banned generic Legal Aid")
            if not (set(tags) & LAYER1_TAGS):
                errors.append(f"{rid}: missing Layer 1 core tag: {tags}")
        dk = norm_domain_key(r["website_url"])
        if dk:
            if dk in dom_check:
                errors.append(f"{rid}: duplicate normalized domain {dk}")
            dom_check.add(dk)

    if errors:
        print(f"VALIDATION FAILED ({len(errors)} errors):", file=sys.stderr)
        for e in errors[:30]:
            print(" ", e, file=sys.stderr)
        sys.exit(1)

    # Write outputs
    # 1. data/r3-pruned.json
    (DATA / "r3-pruned.json").write_text(json.dumps(pruned, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # 2. data/platforms.json and root platforms.json
    payload = json.dumps(merged, ensure_ascii=False, indent=2) + "\n"
    (DATA / "platforms.json").write_text(payload, encoding="utf-8")
    (ROOT / "platforms.json").write_text(payload, encoding="utf-8")

    # 3. data/platforms.csv and root platforms.csv
    for csv_path in (DATA / "platforms.csv", ROOT / "platforms.csv"):
        with open(csv_path, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=CSV_FIELDS)
            w.writeheader()
            for r in merged:
                row = {}
                for k in CSV_FIELDS:
                    val = r.get(k, "")
                    if isinstance(val, list):
                        row[k] = "; ".join(str(x) for x in val)
                    else:
                        row[k] = val
                w.writerow(row)

    # Compute comprehensive stats
    cat_counts = Counter(r["category_tab"] for r in merged)
    reg_counts = Counter(r["region_name"] for r in merged)
    status_counts = Counter(r["activity_status"] for r in merged)
    tag_counts = Counter(t for r in merged for t in r["thematic_tags"])
    pruned_counts = Counter(p.get("pruned_reason", "unspecified") for p in pruned)
    matrix = defaultdict(lambda: Counter())
    for r in merged:
        matrix[r["region_name"]][r["category_tab"]] += 1

    stats = {
        "baseline_v1675": 1675,
        "w1_kept": source_counts["r3-w1-kept-all.json"]["input"],
        "w1_pruned": len(pruned) - sum(dup_drops.values()),
        "total_pruned": len(pruned),
        "pruned_by_reason": dict(pruned_counts),
        "total_merged": len(merged),
        "wave2_net_added": len(merged) - source_counts["r3-w1-kept-all.json"]["kept"],
        "source_counts": source_counts,
        "by_category": dict(cat_counts),
        "by_region": dict(reg_counts),
        "by_status": dict(status_counts),
        "by_tag": dict(tag_counts),
        "region_x_category": {reg: dict(cnts) for reg, cnts in sorted(matrix.items())},
        "validation_errors": 0,
    }
    (DATA / "r3-stats.json").write_text(json.dumps(stats, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print("\n=== MERGE & STRICT VALIDATION PASSED ===")
    print(f"Baseline: 1675 -> Total final: {len(merged)} (Pruned archive: {len(pruned)})")
    print("Categories:", dict(cat_counts))
    print("Status:", dict(status_counts))
    print("Pruned reasons:", dict(pruned_counts))
    print("\nRegions:")
    for reg, c in reg_counts.most_common():
        print(f"  {reg}: {c}")
    print("\nTags (18 controlled):")
    for t in sorted(LAYER1_TAGS) + sorted(LAYER2_TAGS):
        layer = "L1" if t in LAYER1_TAGS else "L2"
        print(f"  [{layer}] {t}: {tag_counts.get(t, 0)}")


if __name__ == "__main__":
    main()
