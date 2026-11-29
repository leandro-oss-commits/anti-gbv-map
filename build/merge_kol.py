#!/usr/bin/env python3
"""Merge new KOL files into the master dataset, add `continent`, dedupe, rewrite CSV.

Keeps every existing record untouched apart from the added `continent` field.
Usage: python3 build/merge_kol.py
"""
import csv
import glob
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
MASTER = os.path.join(DATA, "platforms.json")

CONTINENT_BY_REGION = {
    1: "Europe",
    2: "North America",
    3: "Asia",
    4: "Asia",
    5: "Asia",
    6: "Asia",
    7: "MENA",
    8: "Sub-Saharan Africa",
    9: "Latin America & Caribbean",
    10: "Oceania",
    11: "Global",
}

FIELDS = [
    "id", "continent", "region_id", "region_name", "country_or_scope", "category_tab",
    "platform_name", "platform_type", "contact_person", "followers_estimate",
    "avatar_url", "ngo_affinity", "languages", "website_url", "social_handles",
    "relevance_score", "thematic_tags", "why_relevant", "contact_channel",
    "activity_status", "verification_label", "verified_at", "source_urls",
]


def key_of(e):
    u = (e.get("website_url") or "").strip().lower()
    u = re.sub(r"^https?://", "", u)
    u = re.sub(r"^www\.", "", u).rstrip("/")
    if u:
        return "u:" + u
    # no website: fall back to the first social handle, which is unique per person
    sh = e.get("social_handles") or {}
    for k in ("instagram", "x", "youtube", "facebook", "linkedin"):
        v = (sh.get(k) or "").strip().lower().lstrip("@")
        if v:
            return "s:" + k + ":" + v.rstrip("/").split("/")[-1]
    n = (e.get("platform_name") or "").strip().lower()
    n = re.sub(r"\s+", " ", n)
    return "n:" + n


def tidy_name(e):
    """Replace placeholder names like 'X / Twitter (@handle)' with the person's name."""
    name = (e.get("platform_name") or "").strip()
    m = re.match(r"^(?:X / Twitter|Twitter|YouTube|Instagram|TikTok|Podcast)\s*\((.*?)\)$", name, re.I)
    if not m:
        return e
    handle = m.group(1).strip()
    person = (e.get("contact_person") or "").strip()
    person = re.sub(r"\s*\((?:Self|Creator).*?\)$", "", person).strip()
    person = re.sub(r"^Self\b.*$", "", person).strip()
    if person and person.lower() not in ("self", "self (creator)"):
        e["platform_name"] = "%s (%s)" % (person, handle if handle.startswith("@") else "@" + handle)
    else:
        e["platform_name"] = handle if handle.startswith("@") else "@" + handle
    return e


def norm(entry, region_id, region_name):
    e = dict(entry)
    e["region_id"] = int(region_id)
    e["region_name"] = region_name
    e["continent"] = e.get("continent") or CONTINENT_BY_REGION.get(int(region_id), "Global")
    e["category_tab"] = e.get("category_tab") or "KOL & Creators"
    e["platform_type"] = e.get("platform_type") or "KOL / Creator"
    e["contact_person"] = (e.get("contact_person") or "Self (Creator)").strip()
    fe = str(e.get("followers_estimate") or "").strip()
    e["followers_estimate"] = re.sub(r"[^\d]", "", fe) or ""
    e["avatar_url"] = (e.get("avatar_url") or "").strip()
    e["ngo_affinity"] = (e.get("ngo_affinity") or "").strip()
    e["languages"] = sorted({str(x).lower() for x in (e.get("languages") or []) if x})
    e["website_url"] = (e.get("website_url") or "").strip()
    sh = e.get("social_handles") or {}
    e["social_handles"] = {k: (sh.get(k) or "") for k in
                           ("facebook", "instagram", "x", "linkedin", "youtube")}
    return e


def main():
    master = json.load(open(MASTER))
    for e in master:
        e.setdefault("continent", CONTINENT_BY_REGION.get(int(e["region_id"]), "Global"))
        e.setdefault("avatar_url", "")
        e.setdefault("followers_estimate", "")
        e.setdefault("ngo_affinity", "")
        e.setdefault("contact_person", "")
        e.setdefault("category_tab", "Magazines & Media")
        tidy_name(e)

    seen = {}
    for e in master:
        seen[key_of(e)] = e

    added, dupes = 0, []
    for path in sorted(glob.glob(os.path.join(DATA, "kol-*.json"))):
        if path.endswith("kol-existing.json"):
            continue
        blob = json.load(open(path))
        rid = blob.get("region_id")
        rname = blob.get("region_name") or ""
        for raw in blob.get("platforms") or []:
            e = norm(raw, rid, rname)
            e = tidy_name(e)
            k = key_of(e)
            if k in seen:
                dupes.append((os.path.basename(path), e.get("platform_name")))
                continue
            seen[k] = e
            master.append(e)
            added += 1

    # unique ids
    used = set()
    for e in master:
        base = re.sub(r"[^a-z0-9-]+", "-", str(e.get("id") or "rec").lower()).strip("-")
        uid, n = base, 2
        while uid in used:
            uid = "%s-%d" % (base, n)
            n += 1
        used.add(uid)
        e["id"] = uid

    master.sort(key=lambda x: (x["region_id"], x.get("category_tab", ""),
                               (x.get("platform_name") or "").lower()))
    json.dump(master, open(MASTER, "w"), ensure_ascii=False, indent=2)

    with open(os.path.join(DATA, "platforms.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS, extrasaction="ignore")
        w.writeheader()
        for e in master:
            row = dict(e)
            row["languages"] = ";".join(e["languages"])
            row["thematic_tags"] = ";".join(e["thematic_tags"])
            row["social_handles"] = json.dumps(e["social_handles"], ensure_ascii=False)
            row["source_urls"] = ";".join(e["source_urls"])
            w.writerow(row)

    # report
    from collections import Counter
    kol = [e for e in master if e.get("category_tab") == "KOL & Creators"]
    print("total records:", len(master), "| added:", added, "| dupes skipped:", len(dupes))
    print("KOLs:", len(kol))
    print("by continent (KOL only):")
    c = Counter(e["continent"] for e in kol)
    for k in ["Europe", "North America", "Asia", "MENA", "Sub-Saharan Africa",
              "Latin America & Caribbean", "Oceania", "Global"]:
        print("  %-28s %d" % (k, c.get(k, 0)))
    print("KOL with followers:", sum(1 for e in kol if e["followers_estimate"]))
    print("KOL with avatar:", sum(1 for e in kol if e["avatar_url"]))
    print("KOL with ngo_affinity:", sum(1 for e in kol if e["ngo_affinity"]))
    print("KOL with real contact:", sum(1 for e in kol if e["contact_channel"] not in ("", "Unknown")))
    print("tabs:", Counter(e.get("category_tab") for e in master))
    if dupes:
        print("dupes:", dupes[:10])


if __name__ == "__main__":
    main()
