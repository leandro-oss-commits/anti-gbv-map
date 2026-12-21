#!/usr/bin/env python3
"""Concurrent HTTP liveness probe for R3 Phase 1 Wave 1.

Classifies every baseline record's website_url into:
  - ok_200
  - redirect_3xx
  - blocked_403_429_cf
  - dead_404_dns_parked
  - empty_or_invalid
  - other_error

Does NOT prune or treat 403/429/Cloudflare as dead.
"""
import concurrent.futures
import json
import re
import ssl
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IN_PATH = ROOT / "data" / "platforms.v1675.bak.json"
OUT_PATH = ROOT / "data" / "r3-url-probe.json"

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
PARKED_PATTERNS = re.compile(
    r"(domain is for sale|buy this domain|this domain has expired|parked free|"
    r"sedoparking|godaddy.*parking|afternic|dan\.com|hugedomains|domain parking|"
    r"renew this domain|account suspended)",
    re.I,
)
CF_PATTERNS = re.compile(
    r"(cloudflare|just a moment|attention required|cf-ray|enable javascript and cookies|"
    r"checking your browser|access denied|bot detection|incapsula|imperva)",
    re.I,
)

CTX = ssl.create_default_context()
CTX.check_hostname = False
CTX.verify_mode = ssl.CERT_NONE


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def probe_one(rec):
    rid = rec["id"]
    url = (rec.get("website_url") or "").strip()
    if not url or not url.startswith(("http://", "https://")):
        return rid, {"url": url, "status": None, "bucket": "empty_or_invalid", "note": "missing or non-http"}

    # Skip probing social media profile URLs with strict HEAD/GET to avoid mass 429s;
    # still tag them cleanly as social_profile_skipped
    host = urllib.parse.urlparse(url).netloc.lower()
    if any(h in host for h in ("instagram.com", "facebook.com", "twitter.com", "x.com", "linkedin.com", "tiktok.com")):
        return rid, {"url": url, "status": None, "bucket": "social_skipped", "note": f"social host: {host}"}

    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,*/*;q=0.8"}, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=10, context=CTX) as resp:
            code = resp.getcode()
            final_url = resp.geturl()
            body = resp.read(16384).decode("utf-8", errors="ignore")
            if PARKED_PATTERNS.search(body):
                return rid, {"url": url, "final_url": final_url, "status": code, "bucket": "dead_404_dns_parked", "note": "suspected parked domain"}
            if CF_PATTERNS.search(body) and len(body) < 12000:
                return rid, {"url": url, "final_url": final_url, "status": code, "bucket": "blocked_403_429_cf", "note": "cloudflare/bot challenge"}
            if final_url.rstrip("/") != url.rstrip("/"):
                return rid, {"url": url, "final_url": final_url, "status": code, "bucket": "redirect_3xx", "note": f"-> {final_url[:100]}"}
            return rid, {"url": url, "final_url": final_url, "status": code, "bucket": "ok_200", "note": ""}
    except urllib.error.HTTPError as e:
        code = e.code
        body = ""
        try:
            body = e.read(4096).decode("utf-8", errors="ignore")
        except Exception:
            pass
        if code in (401, 403, 406, 429, 451, 503) or CF_PATTERNS.search(body):
            return rid, {"url": url, "status": code, "bucket": "blocked_403_429_cf", "note": f"HTTP {code}"}
        if code in (404, 410, 500, 502, 504, 522, 523, 525, 526):
            return rid, {"url": url, "status": code, "bucket": "dead_404_dns_parked", "note": f"HTTP {code}"}
        return rid, {"url": url, "status": code, "bucket": "other_error", "note": f"HTTP {code}"}
    except Exception as e:
        msg = str(e)
        low = msg.lower()
        if any(k in low for k in ("nodename nor servname", "name or service not known", "nxdomain", "failed to establish", "connection refused")):
            return rid, {"url": url, "status": None, "bucket": "dead_404_dns_parked", "note": msg[:120]}
        if "timed out" in low or "timeout" in low:
            return rid, {"url": url, "status": None, "bucket": "other_error", "note": "timeout"}
        if "ssl" in low or "certificate" in low:
            return rid, {"url": url, "status": None, "bucket": "other_error", "note": f"ssl: {msg[:90]}"}
        return rid, {"url": url, "status": None, "bucket": "other_error", "note": msg[:120]}


def main():
    data = json.load(open(IN_PATH, encoding="utf-8"))
    results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=32) as ex:
        for rid, res in ex.map(probe_one, data):
            results[rid] = res
    from collections import Counter
    counts = Counter(v["bucket"] for v in results.values())
    OUT_PATH.write_text(json.dumps({"counts": dict(counts), "results": results}, ensure_ascii=False, indent=2), encoding="utf-8")
    print("Probe complete:", len(results), "records")
    for k, v in sorted(counts.items()):
        print(f"  {k}: {v}")


if __name__ == "__main__":
    main()
