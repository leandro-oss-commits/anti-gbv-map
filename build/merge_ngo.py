#!/usr/bin/env python3
"""Merge NGO expansion files (data/ngo-*.json) into the master dataset.

- keeps every existing record untouched,
- drops records that duplicate an existing NGO (by normalised domain, then name),
- fills missing keys with the schema defaults,
- requires category_tab 'NGOs & Advocacy',
- rewrites data/platforms.json and data/platforms.csv.

Usage: python3 build/merge_ngo.py
"""
import csv
import glob
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
MASTER = os.path.join(DATA, "platforms.json")

FIELDS = [
    "id", "continent", "region_id", "region_name", "country_or_scope", "category_tab",
    "platform_name", "platform_type", "contact_person", "followers_estimate",
    "avatar_url", "ngo_affinity", "languages", "website_url", "social_handles",
    "relevance_score", "thematic_tags", "why_relevant", "contact_channel",
    "activity_status", "verification_label", "verified_at", "source_urls",
]

REGION_NAMES = {
    1: ("Europe", "Europe"),
    2: ("North America", "North America"),
    3: ("South Asia", "Asia"),
    4: ("Southeast Asia", "Asia"),
    5: ("East Asia", "Asia"),
    6: ("Central Asia", "Asia"),
    7: ("Middle East and North Africa (MENA)", "MENA"),
    8: ("Sub-Saharan Africa", "Sub-Saharan Africa"),
    9: ("Latin America and the Caribbean", "Latin America & Caribbean"),
    10: ("Oceania", "Oceania"),
    11: ("International and Global Networks", "Global"),
}

STOP = {"the", "of", "and", "for", "women", "womens", "women's", "center", "centre",
        "association", "foundation", "org", "organization", "organisation", "network"}


def domain_key(e):
    u = (e.get("website_url") or "").strip().lower()
    u = re.sub(r"^https?://", "", u)
    u = re.sub(r"^www\.", "", u).rstrip("/")
    if not u:
        return ""
    host = u.split("/")[0]
    host = host.replace("m.", "").replace("en.", "")
    return "d:" + host


def name_key(e):
    n = (e.get("platform_name") or "").lower()
    n = re.sub(r"\(.*?\)", " ", n)
    n = re.sub(r"[^\w\u0600-\u06ff ]+", " ", n)
    words = [w for w in n.split() if w and w not in STOP]
    return "n:" + " ".join(words)


def norm(e):
    o = {}
    for f in FIELDS:
        o[f] = e.get(f, "")
    if not isinstance(o.get("social_handles"), dict):
        o["social_handles"] = {"facebook": "", "instagram": "", "x": "", "linkedin": "", "youtube": ""}
    else:
        o["social_handles"] = {k: (o["social_handles"].get(k) or "") for k in
                              ("facebook", "instagram", "x", "linkedin", "youtube")}
    for f in ("languages", "thematic_tags", "source_urls"):
        v = o.get(f)
        if isinstance(v, str):
            o[f] = [x.strip() for x in v.split(";") if x.strip()]
        elif not isinstance(v, list):
            o[f] = []
    rid = int(o.get("region_id") or 11)
    o["region_id"] = rid
    rname, cont = REGION_NAMES[rid]
    o["region_name"] = rname
    o["continent"] = cont
    o["category_tab"] = "NGOs & Advocacy"
    for f in ("contact_person", "followers_estimate", "avatar_url", "ngo_affinity",
              "website_url", "contact_channel", "activity_status", "why_relevant",
              "platform_type", "relevance_score", "verified_at", "country_or_scope",
              "platform_name", "id"):
        if not isinstance(o.get(f), str):
            o[f] = "" if o.get(f) in (None, 0) else str(o.get(f))
        o[f] = o[f].strip()
    o["contact_person"] = o["contact_person"] or "Unknown"
    o["platform_type"] = o["platform_type"] or "NGO / Women's Rights Organisation"
    o["relevance_score"] = o["relevance_score"] or "High"
    o["activity_status"] = o["activity_status"] or "Unknown"
    o["verification_label"] = o["verification_label"] if o["verification_label"] in ("Verified", "Reported") else "Reported"
    o["verified_at"] = o["verified_at"] or "2026-11-25"
    return o


def main():
    master = json.load(open(MASTER))
    seen_d, seen_n, seen_id = set(), set(), set()
    for e in master:
        seen_id.add(e.get("id"))
        if e.get("category_tab") == "NGOs & Advocacy":
            d, n = domain_key(e), name_key(e)
            if d:
                seen_d.add(d)
            if n:
                seen_n.add(n)

    added, dupes, files = 0, [], []
    for path in sorted(glob.glob(os.path.join(DATA, "ngo-*.json"))):
        files.append(os.path.basename(path))
        try:
            batch = json.load(open(path))
        except Exception as exc:
            print("SKIP unreadable", path, exc)
            continue
        for raw in batch:
            e = norm(raw)
            if not e["platform_name"] or not e["website_url"]:
                dupes.append((os.path.basename(path), e.get("platform_name"), "missing name/website"))
                continue
            d, n = domain_key(e), name_key(e)
            if (d and d in seen_d) or (n and n in seen_n):
                dupes.append((os.path.basename(path), e["platform_name"], "duplicate"))
                continue
            base = e["id"] or re.sub(r"[^a-z0-9]+", "-", e["platform_name"].lower()).strip("-")
            eid, i = base, 2
            while eid in seen_id:
                eid = "%s-%d" % (base, i)
                i += 1
            e["id"] = eid
            seen_id.add(eid)
            if d:
                seen_d.add(d)
            if n:
                seen_n.add(n)
            master.append({f: e[f] for f in FIELDS})
            added += 1

    json.dump(master, open(MASTER, "w"), ensure_ascii=False, indent=1)

    cols = FIELDS
    with open(os.path.join(DATA, "platforms.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for e in master:
            row = {}
            for c in cols:
                v = e.get(c, "")
                if isinstance(v, (list, dict)):
                    v = ";".join(v) if isinstance(v, list) else ";".join(
                        "%s=%s" % (k, x) for k, x in v.items() if x)
                row[c] = v
            w.writerow(row)

    from collections import Counter
    cat = Counter(e["category_tab"] for e in master)
    ngo = [e for e in master if e["category_tab"] == "NGOs & Advocacy"]
    print("files:", files)
    print("added:", added, "| dropped as duplicate/incomplete:", len(dupes))
    for d in dupes:
        print("   -", d)
    print("master total:", len(master), dict(cat))
    print("NGOs:", len(ngo), "by region:", sorted(Counter((e["region_id"], e["region_name"]) for e in ngo).items()))
    print("labels:", Counter(e["verification_label"] for e in ngo))
    print("with contact channel:", sum(1 for e in ngo if e["contact_channel"] and e["contact_channel"] != "Unknown"))


if __name__ == "__main__":
    main()
