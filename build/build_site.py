#!/usr/bin/env python3
"""Build the English static directory site from data/platforms.json.

v4 (R3): global professional reference directory with 18-tag controlled
vocabulary filtering (10 Layer 1 core issue tags + 8 Layer 2 service/work
mode modifiers), Activity Status filter, Activists & Advocates category,
and unified global standard (no campaign framing).
"""
import json, os, re, shutil, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "platforms.json")
SITE = ROOT  # index.html + assets/ live at the repo root so the repo deploys as-is
ICONS_SRC = os.path.join(ROOT, "build", "icons")

with open(DATA) as fh:
    platforms = json.load(fh)


def social_url(kind, h):
    h = (h or "").strip()
    if not h:
        return ""
    if re.match(r"^https?://", h, re.I):
        return h
    h = h.lstrip("@") if kind in ("instagram", "x", "facebook") else h
    if kind == "facebook":
        return f"https://www.facebook.com/{h}"
    if kind == "instagram":
        return f"https://www.instagram.com/{h}"
    if kind == "x":
        return f"https://x.com/{h}"
    if kind == "linkedin":
        return f"https://www.linkedin.com/{h}" if "/" in h else f"https://www.linkedin.com/company/{h}"
    if kind == "youtube":
        if h.startswith("@") or re.match(r"^(channel|user|c)/", h):
            return f"https://www.youtube.com/{h}"
        if re.match(r"^UC[\w-]{22}$", h):
            return f"https://www.youtube.com/channel/{h}"
        return f"https://www.youtube.com/@{h}"
    return h


TABS = ["Activists & Advocates", "NGOs & Advocacy", "Magazines & Media", "Podcasts & Newsletters"]

for p in platforms:
    p["_social"] = {k: social_url(k, v) for k, v in (p.get("social_handles") or {}).items() if v}
    # Local avatars are stored as /assets/avatars/<id>.jpg; make them relative so the
    # page also works when opened from a sub-path or a local server.
    av = (p.get("avatar_url") or "").strip()
    if av.startswith("/assets/"):
        av = av[1:]
    p["avatar_url"] = av
    f = str(p.get("followers_estimate") or "").strip()
    p["_followers"] = int(f) if f.isdigit() else 0
    if p.get("category_tab") not in TABS:
        p["category_tab"] = "Magazines & Media"

payload = json.dumps(platforms, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
today = datetime.date.today().isoformat()

HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="text-scale" content="scale">
<title>Anti-GBV Map — a verified directory of organisations, activists and media working against gender-based violence, sexual violence and CSAE</title>
<meta name="description" content="__TOTAL__ verified organisations, activists & advocates, media outlets, podcasts and newsletters across 11 regional divisions working against gender-based violence, sexual violence and child sexual abuse & exploitation. Every record cites the page that was checked.">
<meta property="og:title" content="Anti-GBV Map — verified organisations, activists and media against GBV, sexual violence and CSAE">
<meta property="og:description" content="__TOTAL__ verified records across 11 regions, including __KOLS__ activists & advocates.">
<meta name="theme-color" content="#ffffff">
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='6' fill='%230a0a0a'/%3E%3Ctext x='32' y='45' text-anchor='middle' font-family='Helvetica,Arial' font-size='36' font-weight='600' fill='%23ffffff'%3E3%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
:root{
  --bg:#ffffff; --alt:#f6f6f4; --ink:#0a0a0a; --ink-2:#525252; --muted:#767676;
  --line:#e6e6e6; --line-2:#c8c8c8;
  --accent:#F7931A; --accent-ink:#a35a00; --accent-soft:#fff4e6;
  --max:1320px; --gut:clamp(20px,3vw,40px);
  --ease:cubic-bezier(.22,1,.36,1); --expo:cubic-bezier(.16,1,.3,1);
}
*{box-sizing:border-box;margin:0;padding:0}
html{background:var(--bg);color:var(--ink);font-family:"Plus Jakarta Sans",-apple-system,BlinkMacSystemFont,"Helvetica Neue",Arial,sans-serif;
  line-height:1.55;-webkit-font-smoothing:antialiased;scroll-behavior:smooth}
::selection{background:var(--ink);color:#fff}
a{color:inherit;text-decoration:none}
button,input,select{font:inherit;color:inherit}
button{cursor:pointer;background:none;border:0}
:focus-visible{outline:2px solid var(--accent);outline-offset:3px;border-radius:2px}
.wrap{max-width:var(--max);margin:0 auto;padding:0 var(--gut)}
.skip{position:absolute;left:-999px;top:8px;z-index:99;background:var(--ink);color:#fff;padding:10px 14px}
.skip:focus{left:8px}
.u{background:linear-gradient(currentColor,currentColor) 0 100%/0 1px no-repeat;transition:background-size .35s var(--expo)}
.u:hover,.u.on{background-size:100% 1px}
.plus{width:12px;height:12px;transition:transform .5s var(--expo)}
a:hover .plus,button:hover .plus{transform:rotate(90deg)}

/* nav */
.nav{position:sticky;top:0;z-index:40;background:rgba(255,255,255,.9);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);border-bottom:1px solid var(--line)}
.nav .wrap{display:grid;grid-template-columns:1fr auto auto;align-items:center;gap:40px;height:58px;font-size:13.5px;font-weight:500}
.nav a{display:inline-flex;align-items:center;gap:10px;min-height:44px}
.nav-links{display:flex;gap:6px;align-items:center;color:var(--ink-2)}
.nav-links a:hover{color:var(--ink)}
.nav-links .sep{opacity:.45}

/* hero */
@keyframes markIn{from{opacity:0;transform:translateY(.25em)}to{opacity:1;transform:none}}
@keyframes fadeUp{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
.hero{padding:clamp(56px,9vh,104px) 0 0}
.hero-top{display:grid;grid-template-columns:repeat(12,1fr);gap:24px;align-items:end}
.eyebrow{font-size:12px;font-weight:600;letter-spacing:.09em;text-transform:uppercase;color:var(--muted)}
.hero .eyebrow{grid-column:1/-1;margin-bottom:22px}
.dot{width:8px;height:8px;border-radius:50%;background:var(--accent);display:inline-block;margin-right:10px;vertical-align:1px}
.mark{grid-column:1/9;font-weight:600;font-size:clamp(52px,8.4vw,132px);line-height:.88;letter-spacing:-.045em}
.mark span{display:inline-block;animation:markIn 1s var(--expo) both}
.mark .b{color:var(--muted);animation-delay:.12s}
.mark .ar{font-family:"IBM Plex Sans Arabic",sans-serif;font-weight:600;color:var(--accent);letter-spacing:0;font-size:.62em;margin-inline-start:.18em;animation-delay:.22s}
.intro{grid-column:9/13;animation:fadeUp .8s .3s var(--expo) both}
.lede{font-size:clamp(16px,1.3vw,19px);line-height:1.35;letter-spacing:-.015em;font-weight:500}
.meta{margin-top:20px;display:grid;font-size:13px;border-top:1px solid var(--ink)}
.meta div{display:grid;grid-template-columns:104px 1fr;gap:10px;padding:8px 0;border-bottom:1px solid var(--line)}
.meta dt{color:var(--muted)}
.kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:24px;margin-top:clamp(48px,8vh,88px);padding-bottom:clamp(48px,7vh,72px);border-bottom:1px solid var(--line)}
.kpi{border-top:1px solid var(--ink);padding-top:14px;animation:fadeUp .8s var(--expo) both}
.kpi:nth-child(2){animation-delay:.06s}.kpi:nth-child(3){animation-delay:.12s}.kpi:nth-child(4){animation-delay:.18s}
.kpi .v{font-size:clamp(38px,4.4vw,64px);font-weight:500;letter-spacing:-.045em;line-height:1;font-variant-numeric:tabular-nums}
.kpi .v small{font-size:.42em;color:var(--muted);letter-spacing:-.02em;margin-left:2px}
.kpi .k{margin-top:10px;font-size:13px;font-weight:600}
.kpi .n{font-size:12.5px;color:var(--muted)}

/* section heads */
.sec{padding:clamp(56px,9vh,96px) 0 0}
.sec-head{display:grid;grid-template-columns:repeat(12,1fr);gap:24px;align-items:end;margin-bottom:28px}
.sec-head .idx{grid-column:1/-1}
.sec-head h2{grid-column:1/8;font-weight:500;font-size:clamp(28px,3vw,42px);line-height:1.08;letter-spacing:-.03em}
.sec-head h2 .g{color:var(--muted)}
.sec-head p{grid-column:9/13;color:var(--ink-2);font-size:14px}

/* category tabs */
.filter-heading{font-size:16px;font-weight:700;margin:0 0 12px;color:var(--ink)}
.filter-heading span{font-size:13px;font-weight:400;color:var(--ink-2);margin-left:8px}
.category-dot{display:inline-block;flex:none;width:9px;height:9px;border-radius:50%;background:var(--category)}
.category-label{display:flex;align-items:center;gap:6px;color:var(--category);font-size:11px;font-weight:700;line-height:1.3;margin-bottom:5px}
.tabs{gap:8px!important;border:0!important;padding:2px 2px 8px;scrollbar-width:thin!important}
.tab{align-items:center!important;gap:8px!important;padding:12px 14px!important;border:1px solid #aaa!important;border-radius:8px;background:#fff;color:#222!important;font-size:13px!important;font-weight:700!important;cursor:pointer;transition:background .15s,color .15s,border-color .15s}
.tab::after{display:none}
.tab sup{margin:0!important;padding:2px 6px;border-radius:4px;background:#eee;color:#222!important;font-size:11px!important}
.tab:hover{border-color:var(--category)!important;background:#f4f4f4}
.tab[aria-selected="true"]{background:var(--category)!important;border-color:var(--category)!important;color:#fff!important}
.tab[aria-selected="true"] .category-dot{background:#fff}
.tab[aria-selected="true"] sup{background:#fff;color:var(--category)!important}
.tab:focus-visible{outline:3px solid #e5732f;outline-offset:3px}
@media(max-width:600px){.filter-heading span{display:block;margin:4px 0 0}.tab{padding:11px 12px!important}}
.tabs{display:flex;flex-wrap:wrap;gap:clamp(18px,2.6vw,40px);border-bottom:1px solid var(--line)}
.tabs::-webkit-scrollbar{display:none}
.tab{position:relative;display:inline-flex;align-items:flex-start;gap:6px;padding:10px 0 16px;white-space:nowrap;
  font-size:clamp(17px,1.6vw,22px);font-weight:500;letter-spacing:-.02em;color:var(--muted);transition:color .2s;min-height:44px}
.tab sup{font-size:12px;font-weight:600;letter-spacing:0;font-variant-numeric:tabular-nums;margin-top:2px;color:var(--muted)}
.tab::after{content:"";position:absolute;left:0;right:0;bottom:-1px;height:2px;background:var(--ink);transform:scaleX(0);transform-origin:left;transition:transform .35s var(--expo)}
.tab:hover{color:var(--ink)}
.tab:hover::after{transform:scaleX(.35)}
.tab[aria-selected="true"]{color:var(--ink)}
.tab[aria-selected="true"] sup{color:var(--accent-ink)}
.tab[aria-selected="true"]::after{transform:scaleX(1);background:var(--accent)}
.tab-note{margin:14px 0 26px;font-size:13.5px;color:var(--ink-2);max-width:72ch;min-height:1.5em}

/* regions */
.sub{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:10px}
.regions{display:grid;grid-template-columns:repeat(4,1fr);column-gap:24px;border-top:1px solid var(--ink)}
.rg{display:grid;grid-template-columns:28px 1fr auto;gap:8px;align-items:baseline;text-align:left;padding:14px 4px 14px 0;
  border-bottom:1px solid var(--line);font-size:14.5px;font-weight:500;min-height:52px;transition:color .2s}
.rg .no{font-size:12px;color:var(--muted);font-variant-numeric:tabular-nums;font-weight:600}
.rg .c{font-size:12.5px;color:var(--muted);font-variant-numeric:tabular-nums}
.rg .nm{background:linear-gradient(currentColor,currentColor) 0 100%/0 1px no-repeat;transition:background-size .35s var(--expo)}
.rg:hover .nm{background-size:100% 1px}
.rg.zero{color:#b5b5b5}
.rg.on,.rg.on .no,.rg.on .c{color:var(--accent-ink)}
.rg.on .nm{background-size:100% 1.5px}

/* controls */
.controls{display:grid;grid-template-columns:minmax(240px,2fr) repeat(3,minmax(130px,1fr)) auto;gap:20px;align-items:end;margin:36px 0 0;padding-bottom:20px}
.field label{display:block;font-size:11.5px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin-bottom:4px}
.field input,.field select{width:100%;height:44px;border:0;border-bottom:1px solid var(--line-2);background:transparent;font-size:14.5px;border-radius:0;
  transition:border-color .2s}
.field select{appearance:auto;-webkit-appearance:menulist;padding-right:4px;cursor:pointer}
.field input:focus,.field select:focus{outline:none;border-color:var(--ink)}
.field input::placeholder{color:#a3a3a3}
.actions{display:flex;gap:10px}
.btn{display:inline-flex;align-items:center;gap:9px;height:44px;padding:0 18px;border-radius:2px;font-size:13px;font-weight:600;border:1px solid transparent;
  transition:background .18s,border-color .18s,color .18s,transform .14s;white-space:nowrap}
.btn:active{transform:translateY(1px)}
.btn-p{background:var(--ink);color:#fff}.btn-p:hover{background:#2b2b2b}
.btn-s{border-color:var(--line-2)}.btn-s:hover{border-color:var(--ink);background:var(--alt)}
.bar{display:flex;justify-content:space-between;align-items:center;gap:16px;border-top:1px solid var(--ink);padding:12px 0;font-size:13px;color:var(--muted)}
.bar b{color:var(--ink);font-weight:600}
.linkbtn{font-size:13px;font-weight:500;color:var(--ink);min-height:44px;display:inline-flex;align-items:center;gap:8px}

/* table */
table{width:100%;border-collapse:collapse;font-size:13.5px}
thead th{position:sticky;top:58px;z-index:2;background:rgba(255,255,255,.96);text-align:left;font-size:11.5px;font-weight:600;letter-spacing:.08em;
  text-transform:uppercase;color:var(--muted);padding:10px 14px 10px 0;border-bottom:1px solid var(--line)}
tbody td{padding:18px 14px 18px 0;border-bottom:1px solid var(--line);vertical-align:top}
tbody tr{transition:background .2s}
tbody tr:hover{background:var(--alt)}
tbody tr:hover td:first-child{box-shadow:inset 2px 0 0 var(--accent)}
td:first-child,th:first-child{padding-left:12px}
.who{display:flex;gap:12px;align-items:flex-start}
.av{flex:none;width:44px;height:44px;border-radius:50%;overflow:hidden;background:var(--alt);box-shadow:0 0 0 1px var(--line);
  display:grid;place-items:center;font-size:14px;font-weight:600;letter-spacing:.02em;color:var(--ink-2);position:relative}
.av img{width:100%;height:100%;object-fit:cover;border-radius:50%;display:block;transition:transform .45s var(--ease)}
tbody tr:hover .av img{transform:scale(1.04)}
.pn{font-weight:600;font-size:15px;letter-spacing:-.01em;line-height:1.3}
.handle{font-size:12.5px;color:var(--ink-2);font-weight:500}
.pm{font-size:12.5px;color:var(--muted);margin-top:3px}
.pm .ty{color:var(--ink-2);font-weight:500}
.fol{display:inline-flex;align-items:center;gap:5px;margin-top:6px;font-size:11.5px;font-weight:600;padding:2px 8px;border-radius:999px;background:var(--accent-soft);color:var(--accent-ink);font-variant-numeric:tabular-nums}
.rgn{font-size:13px;color:var(--ink-2)}
.rgn .no{color:var(--muted);font-variant-numeric:tabular-nums;margin-right:4px}
.tags{display:flex;flex-wrap:wrap;gap:4px}
.tag{font-size:11.5px;font-weight:500;padding:2px 8px;border:1px solid var(--line-2);border-radius:999px;white-space:nowrap;color:var(--ink-2)}
.tag.hot{border-color:var(--accent);color:var(--accent-ink)}
.rel{display:inline-flex;align-items:center;gap:6px;margin-top:8px;font-size:12px;font-weight:600}
.rel i{width:7px;height:7px;border-radius:50%;background:var(--ink)}
.rel.m{color:var(--muted)}.rel.m i{background:transparent;border:1px solid var(--muted)}
.why{color:var(--ink-2);font-size:13px;line-height:1.5;max-width:48ch}
.aff{margin-top:8px;font-size:12.5px;line-height:1.45;color:var(--ink-2);padding-left:10px;border-left:2px solid var(--accent);max-width:48ch}
.aff b{font-weight:600;color:var(--ink)}

.ch{display:flex;flex-wrap:wrap;gap:0;margin-left:-7px;max-width:200px}
.ch a{width:32px;height:36px;flex:none;display:grid;place-items:center;border-radius:50%;transition:transform .25s var(--expo),background .2s}
.ch a:hover{transform:translateY(-2px);background:#fff;box-shadow:0 0 0 1px var(--line)}
.ch img{width:19px;height:19px;display:block}
.ch a.yt img{width:21px;height:15px}
.ch svg{width:18px;height:18px}
.ch .none{font-size:12.5px;color:var(--muted);padding-left:8px;line-height:36px}

.ct{font-size:13px}
.cp{font-weight:600;font-size:13px;line-height:1.35}
.cp small{display:block;font-weight:400;font-size:12px;color:var(--muted)}
.ct a{white-space:nowrap;display:inline-flex;align-items:center;gap:7px;min-height:32px}
.ct a svg{width:15px;height:15px;flex:none}
.ct .unk{color:var(--muted);display:inline-block;margin-top:6px}
.st{white-space:nowrap;font-size:12.5px;font-weight:600;display:inline-flex;align-items:center;gap:6px}
.st svg{width:13px;height:13px}
.st.rep{color:var(--muted)}
.empty{padding:64px 0;text-align:center;color:var(--muted)}
.more{display:flex;justify-content:center;padding:28px 0 0}

/* method */
.method{display:grid;grid-template-columns:repeat(12,1fr);gap:24px;border-top:1px solid var(--ink);padding-top:28px}
.method .col{grid-column:span 4;font-size:14px;color:var(--ink-2)}
.method h3{font-size:15px;font-weight:600;color:var(--ink);margin-bottom:8px;letter-spacing:-.01em}
.note{grid-column:1/-1;margin-top:8px;padding:18px 20px;background:var(--accent-soft);border-left:2px solid var(--accent);font-size:14px;color:#4a2a00}
.note b{color:#2e1a00}

footer{margin-top:clamp(64px,10vh,120px);border-top:1px solid var(--line);padding:28px 0 40px;font-size:12.5px;color:var(--muted)}
footer .wrap{display:flex;justify-content:space-between;gap:24px;flex-wrap:wrap}
.big{font-weight:600;font-size:clamp(44px,9vw,150px);letter-spacing:-.05em;line-height:.85;color:var(--ink);margin-top:clamp(64px,10vh,120px)}
.big .g{color:#d4d4d4}

@media (max-width:1100px){
  .controls{grid-template-columns:1fr 1fr 1fr}
  .controls .field:first-child{grid-column:1/-1}
  .actions{grid-column:1/-1}
  .regions{grid-template-columns:repeat(3,1fr)}
  th.c-rgn,td.c-rgn{display:none}
}
@media (max-width:860px){
  .nav-links{display:none}
  .nav .wrap{grid-template-columns:1fr auto}
  .mark,.intro{grid-column:1/-1}
  .intro{margin-top:28px}
  .kpis{grid-template-columns:repeat(2,1fr);row-gap:32px}
  .sec-head h2,.sec-head p{grid-column:1/-1}
  .regions{grid-template-columns:repeat(2,1fr)}
  .method .col{grid-column:1/-1}
  thead{display:none}
  table,tbody,tr,td{display:block;width:100%}
  tbody tr{display:grid;grid-template-columns:1fr auto;gap:12px 16px;padding:22px 0;border-bottom:1px solid var(--line)}
  tbody tr:hover{background:none}
  tbody tr:hover td:first-child{box-shadow:none}
  tbody td{padding:0;border:0}
  td:first-child{padding-left:0}
  td.c-name{grid-column:1/2}
  td.c-st{grid-column:2/3;grid-row:1;text-align:right}
  td.c-rgn{display:none}
  td.c-fit,td.c-why{grid-column:1/-1}
  td.c-ch{grid-column:1/2}
  td.c-ct{grid-column:2/3;text-align:right}
  .ct .cp{display:none}
  .ch a{width:40px;height:44px}
  .why,.aff{max-width:none}
}
@media (max-width:520px){
  .rg{padding-right:8px;font-size:13.5px}
  .controls{grid-template-columns:1fr}
  .actions .btn{flex:1;justify-content:center}
  .kpis{gap:20px}
  .av{width:48px;height:48px}
}
/* A compact editorial directory, not a campaign landing page. */
html{font-family:"DM Sans",-apple-system,BlinkMacSystemFont,"Helvetica Neue",Arial,sans-serif}
:root{--ink:#172229;--ink-2:#37474f;--muted:#53636b;--line:#dce3e4;--accent:#006b61;--accent-ink:#006052;--accent-soft:#eaf4f1;--alt:#f5f8f7}
.nav .wrap{min-height:4rem;height:auto;font-size:.875rem;gap:2rem}
.nav .wrap > a{font-size:1.125rem;font-weight:700;letter-spacing:-.025em}
.hero{padding:3rem 0 0}
.hero-top{display:block}
.mark{font-size:clamp(2.75rem, 2rem + 2.7vw, 4.5rem);line-height:1.05;letter-spacing:-.045em;font-weight:700}
.mark span{animation:none}.mark .b{color:var(--ink)}
.intro{margin:1rem 0 0;animation:none;max-width:58rem}
.lede{font-size:1rem;line-height:1.6;letter-spacing:0;font-weight:400;max-width:65ch}
.meta{display:flex;gap:1.5rem;flex-wrap:wrap;margin-top:1.25rem;border:0;font-size:.875rem}
.meta div{display:flex;gap:.4rem;padding:0;border:0}
.kpis{display:none}
.sec{padding:3rem 0 0}
.sec-head{display:block;margin-bottom:1.5rem}
.sec-head h2{font-size:1.5rem;line-height:1.2;font-weight:700;letter-spacing:-.025em}
.sec-head p{margin-top:.6rem;font-size:1rem;max-width:65ch}
.eyebrow,.field label{text-transform:none;letter-spacing:0;font-size:.875rem;color:var(--ink-2)}
.filter-heading{font-size:.875rem}.filter-heading span{font-size:.875rem}
.tab-note,.bar,.linkbtn,.method .col,.note{font-size:.875rem}
.method h3{font-size:1rem}
thead th{text-transform:none;letter-spacing:0;font-size:.8125rem;color:var(--ink-2)}
.tag{border:0;border-radius:0;background:none;padding:0;white-space:normal;font-size:.8125rem}
.tags{gap:.25rem .6rem}
.fol{background:none;padding:0;border-radius:0}
.big{display:none}
footer{font-size:.875rem}
@media(max-width:860px){.intro{margin-top:1rem}.hero{padding-top:2rem}.sec{padding-top:2.5rem}}
@media(max-width:520px){.meta{gap:.5rem 1rem}.meta div{flex-wrap:wrap}.mark{font-size:clamp(2.5rem, 2rem + 2vw, 3.25rem)}}
/* R3 controlled-vocabulary tag filter panel */
.tag-filters{margin-top:26px;padding:18px 0 8px;border-top:1px solid var(--line)}
.tf-group{margin-bottom:14px}
.tf-group:last-child{margin-bottom:0}
.tf-label{font-size:12.5px;font-weight:700;color:var(--ink);margin-bottom:8px;display:flex;align-items:baseline;gap:8px;flex-wrap:wrap}
.tf-label span{font-size:12px;font-weight:400;color:var(--muted)}
.tf-chips{display:flex;flex-wrap:wrap;gap:6px}
.tchip{display:inline-flex;align-items:center;gap:6px;padding:6px 10px;border:1px solid var(--line-2);border-radius:999px;background:#fff;color:var(--ink-2);font-size:12px;font-weight:500;line-height:1.2;transition:background .15s,border-color .15s,color .15s}
.tchip .tc{font-size:11px;color:var(--muted);font-variant-numeric:tabular-nums}
.tchip:hover{border-color:var(--accent);color:var(--ink)}
.tchip.l1{border-color:#b8ccc7;color:#173d36}
.tchip.on{background:var(--accent);border-color:var(--accent);color:#fff}
.tchip.on .tc{color:rgba(255,255,255,.88)}
.tchip.zero{opacity:.45}
.tag-btn{cursor:pointer;display:inline-flex;align-items:center;padding:2px 7px;border-radius:4px;font-size:11.5px;font-weight:500;line-height:1.35;border:1px solid var(--line);background:var(--alt);color:var(--ink-2);transition:border-color .15s,background .15s,color .15s}
.tag-btn.l1{border-color:#c6dbd5;background:var(--accent-soft);color:var(--accent-ink);font-weight:600}
.tag-btn:hover{border-color:var(--accent);color:var(--ink)}
.tag-btn.on{background:var(--accent);border-color:var(--accent);color:#fff}
.controls-r3{grid-template-columns:minmax(220px,2fr) repeat(4,minmax(120px,1fr)) auto}
@media(max-width:1100px){.controls-r3{grid-template-columns:1fr 1fr 1fr}.controls-r3 .field:first-child{grid-column:1/-1}.controls-r3 .actions{grid-column:1/-1}}
@media(max-width:520px){.controls-r3{grid-template-columns:1fr}}
.active-bar{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin-top:10px}
.active-bar[hidden]{display:none}
.active-bar .ab-label{font-size:12px;color:var(--muted);margin-right:4px}
.source-link{display:inline-block;margin-top:6px;font-size:12px;color:var(--accent-ink)}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
</head>
<body>
<a class="skip" href="#directory">Skip to the directory</a>

<header class="nav">
  <div class="wrap">
    <a href="#top"><svg class="plus" viewBox="0 0 14 14" aria-hidden="true"><path d="M7 0v14M0 7h14" stroke="currentColor" stroke-width="1.3"/></svg><span>Anti-GBV Map</span></a>
    <nav class="nav-links" aria-label="Sections">
      <a class="u" href="#directory">Directory</a><span class="sep" aria-hidden="true">/</span>
      <a class="u" href="#directory" data-jump="Activists & Advocates">Activists</a><span class="sep" aria-hidden="true">/</span>
      <a class="u" href="#method">Method</a>
    </nav>
    <button type="button" id="csv-top" class="linkbtn"><span class="u">Export CSV</span><svg class="plus" viewBox="0 0 14 14" aria-hidden="true"><path d="M7 0v14M0 7h14" stroke="currentColor" stroke-width="1.3"/></svg></button>
  </div>
</header>

<main>
<section class="hero" id="top" data-enter>
  <div class="wrap">
    <div class="hero-top">
      <h1 class="mark"><span>Anti-GBV</span> <span class="b">Map</span></h1>
      <div class="intro">
        <p class="lede">A global, verifiable reference directory for practitioners working against gender-based violence, sexual violence, and child sexual abuse &amp; exploitation (CSAE). Filter by category, region, core issue, service type, language, or activity status, and inspect the linked source pages before reaching out.</p>
        <dl class="meta">
          <div><dt>Directory</dt><dd>__TOTAL__ verified records</dd></div>
          <div><dt>Coverage</dt><dd>11 regional divisions</dd></div>
          <div><dt>Taxonomy</dt><dd>18 controlled tags</dd></div>
          <div><dt>Snapshot</dt><dd>__TODAY__</dd></div>
        </dl>
      </div>
    </div>
    <div class="kpis" id="kpis"></div>
  </div>
</section>

<section class="sec" id="directory">
  <div class="wrap">
    <div class="sec-head">
      <h2>Explore the directory</h2>
      <p>Combine category, region, and controlled-vocabulary tags (AND logic) to find specialist organisations, advocates, publications, and podcasts.</p>
    </div>

    <div class="filter-heading">Filter by category <span>Choose one to narrow the directory</span></div>
    <div class="tabs" id="tabs" role="tablist" aria-label="Filter by category"></div>
    <p class="tab-note" id="tab-note"></p>

    <div class="sub"><p class="eyebrow">Region</p></div>
    <div class="regions" id="region-list"></div>

    <div class="tag-filters" id="tag-filters">
      <div class="tf-group">
        <div class="tf-label">Core issue (Layer 1) <span>Every record carries at least 1 core issue tag; click to combine filters</span></div>
        <div class="tf-chips" id="tags-l1"></div>
      </div>
      <div class="tf-group">
        <div class="tf-label">Service &amp; work mode (Layer 2) <span>Narrow by helpline, shelter, survivor legal aid, MHPSS, prevention, policy, research, or funding</span></div>
        <div class="tf-chips" id="tags-l2"></div>
      </div>
      <div class="active-bar" id="active-tags" hidden></div>
    </div>

    <div class="controls controls-r3">
      <div class="field"><label for="q">Search</label><input id="q" type="search" placeholder="Name, country, contact, NGO or keyword" autocomplete="off"></div>
      <div class="field"><label for="f-type">Type / Role</label><select id="f-type"><option value="">All types</option></select></div>
      <div class="field"><label for="f-lang">Language</label><select id="f-lang"><option value="">All languages</option></select></div>
      <div class="field"><label for="f-status">Activity</label><select id="f-status"><option value="">All statuses</option><option value="Active">Active</option><option value="Unknown">Unknown</option></select></div>
      <div class="field"><label for="f-rel">Relevance</label><select id="f-rel"><option value="">All</option><option value="High">High</option><option value="Medium">Medium</option></select></div>
      <div class="actions">
        <button class="btn btn-p" id="csv" type="button">Export CSV</button>
        <button class="btn btn-s" id="json" type="button">Export JSON</button>
      </div>
    </div>
    <div class="bar"><span id="count" aria-live="polite"></span><button class="linkbtn" id="reset" type="button"><span class="u">Reset filters</span></button></div>
    <table>
      <thead><tr>
        <th style="width:22%">Platform</th>
        <th class="c-rgn" style="width:10%">Region</th>
        <th style="width:13%">Thematic fit</th>
        <th style="width:25%">Why relevant</th>
        <th style="width:12%">Channels</th>
        <th style="width:11%">Contact</th>
        <th style="width:7%">Status</th>
      </tr></thead>
      <tbody id="rows"></tbody>
    </table>
    <div class="empty" id="empty" hidden>No platforms match these filters. <button class="linkbtn" id="reset2" type="button"><span class="u on">Reset filters</span></button></div>
    <div class="more" id="more" hidden><button class="btn btn-s" id="more-btn" type="button">Show more</button></div>
  </div>
</section>

<section class="sec" id="method">
  <div class="wrap">
    <div class="sec-head">
      <h2>About the directory</h2>
    </div>
    <div class="method">
      <div class="col"><h3>Unified R3 standard</h3><p>One global inclusion bar applies across all 11 regions: explicit, dedicated work on anti-GBV, anti-sexual violence, or child sexual abuse &amp; exploitation (CSAE). General legal aid, broad humanitarian relief, and lifestyle influencers are excluded.</p></div>
      <div class="col"><h3>Controlled vocabulary</h3><p>All thematic tags map strictly to 18 standard values: 10 Layer 1 core issue tags (at least one required per record) and 8 Layer 2 service/work mode modifiers. Free-form tags are prohibited.</p></div>
      <div class="col"><h3>Verification &amp; privacy</h3><p>Every record cites pages opened and verified on its snapshot date. Contacts are official generic emails or public contact URLs only — never personal emails or phone numbers. Sites protected by anti-bot/403 walls are retained rather than treated as dead.</p></div>
      <p class="note"><b>Before reaching out:</b> check the linked source pages for current programmes, operating status, and preferred contact channel. Pruned baseline records and QA audit notes are archived transparently in the repository.</p>
    </div>
    
  </div>
</section>
</main>

<footer>
  <div class="wrap">
    <span>Anti-GBV Map · <span id="foot-count"></span> records · snapshot __TODAY__ · data CC BY 4.0 · code MIT</span>
    <span>Brand icons: SVG Logos by Gil Barbara (CC0); organisation names, marks and profile photos belong to their owners.</span>
  </div>
</footer>

<script>
const DATA = __DATA__;
const REGIONS = __REGIONS__;
const TABS = [
  {id:"", label:"All", note:"Every verified record across all four categories."},
  {id:"Activists & Advocates", label:"Activists & Advocates", note:"Frontline activists, survivor advocates, specialized lawyers, scholars, investigative journalists, and founders whose core work is anti-GBV, anti-sexual violence, or CSAE prevention."},
  {id:"NGOs & Advocacy", label:"NGOs & Advocacy", note:"Dedicated anti-GBV, rape crisis, CSAE prevention, shelter, helpline, survivor legal aid, anti-trafficking, and coalition organisations."},
  {id:"Magazines & Media", label:"Magazines & Media", note:"Specialist publications, investigative desks, peer-reviewed journals, and femicide observatories focused on GBV, sexual violence, or CSAE."},
  {id:"Podcasts & Newsletters", label:"Podcasts & Newsletters", note:"Specialist podcasts and newsletters dedicated to GBV, sexual violence, or CSAE prevention and survivor support."},
];
const ICON = {facebook:"assets/icons/facebook.svg", instagram:"assets/icons/instagram.svg",
  x:"assets/icons/x.svg", youtube:"assets/icons/youtube.svg", linkedin:"assets/icons/linkedin.svg", bluesky:"assets/icons/bluesky.svg"};
const LABEL = {website:"Website", facebook:"Facebook", instagram:"Instagram", x:"X", youtube:"YouTube", linkedin:"LinkedIn", bluesky:"Bluesky"};
const ORDER = ["website","instagram","facebook","x","youtube","linkedin","bluesky"];
function hostKey(u){
  try{const h=new URL(u).hostname.replace(/^www\./,"").toLowerCase();
    if(h==="youtube.com"||h==="m.youtube.com"||h==="youtu.be") return "youtube";
    if(h==="bsky.app") return "bluesky";
    if(h==="instagram.com") return "instagram";
    if(h==="facebook.com"||h==="fb.com"||h==="m.facebook.com") return "facebook";
    if(h==="x.com"||h==="twitter.com") return "x";
    if(h==="linkedin.com") return "linkedin";
  }catch(e){}
  return null;
}
const GLOBE = '<svg viewBox="0 0 24 24" fill="none" stroke="#0a0a0a" stroke-width="1.5" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/></svg>';
const MAIL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="1.5"/><path d="M3.5 6l8.5 7 8.5-7"/></svg>';
const ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M7 17L17 7M9 7h8v8"/></svg>';
const CHECK = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M3 8.5l3 3 7-7"/></svg>';
const LAYER1_TAGS = [
  "Domestic & Intimate Partner Violence",
  "Sexual Violence & Rape Crisis",
  "Child Sexual Abuse & Exploitation (CSAE)",
  "Tech-Facilitated GBV (TFGBV)",
  "Sexual Harassment",
  "Conflict-Related Sexual Violence (CRSV)",
  "Harmful Practices (FGM & Child Marriage)",
  "Trafficking & Sexual Exploitation",
  "Femicide",
  "GBV (Cross-cutting)"
];
const LAYER2_TAGS = [
  "Crisis Helpline",
  "Shelter & Safe House",
  "Survivor Legal Aid",
  "Medical & Psychosocial (MHPSS)",
  "Prevention & Education",
  "Policy & Legal Reform",
  "Research & Data",
  "Funding & Grants"
];
const L1_SET = new Set(LAYER1_TAGS);
const PAGE = 60;

const state = {tab:"", q:"", region:"", type:"", lang:"", status:"", rel:"", tags:[], shown:PAGE};
const $ = s => document.querySelector(s);
const esc = s => String(s==null?"":s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const fmt = n => n>=1e6 ? (n/1e6).toFixed(n>=1e7?0:1).replace(/\.0$/,"")+"M" : n>=1e3 ? Math.round(n/1e3)+"K" : String(n);

[...new Set(DATA.flatMap(d=>d.languages))].sort().forEach(l=>$("#f-lang").insertAdjacentHTML("beforeend",`<option value="${esc(l)}">${esc(l.toUpperCase())}</option>`));
function typeOptions(){
  const pool=DATA.filter(d=>!state.tab||d.category_tab===state.tab);
  const types=[...new Set(pool.map(d=>d.platform_type))].sort();
  if(state.type && !types.includes(state.type)) state.type="";
  $("#f-type").innerHTML=`<option value="">All types</option>`+types.map(t=>`<option value="${esc(t)}"${t===state.type?" selected":""}>${esc(t)}</option>`).join("");
}

function kpis(){
  const total=DATA.length, kols=DATA.filter(d=>d.category_tab==="Activists & Advocates").length;
  const contact=DATA.filter(d=>d.contact_channel&&d.contact_channel!=="Unknown").length;
  const named=DATA.filter(d=>d.category_tab!=="Activists & Advocates"&&d.contact_person&&d.contact_person!=="Unknown").length;
  const regions=new Set(DATA.map(d=>d.region_id)).size;
  $("#kpis").innerHTML=[
    [total,"","Verified records",`across ${regions} of 11 regions`],
    [kols,"","Activists & advocates","GBV, sexual violence & CSAE"],
    [DATA.length-kols,"","Organisations and media",`${named} with a named contact`],
    [contact,"","Public contact","email or contact page found"],
  ].map(([v,s,k,n])=>`<div class="kpi"><div class="v">${v}<small>${s}</small></div><div class="k">${k}</div><div class="n">${n}</div></div>`).join("");
}

function match(d, skip){
  if(skip!=="tab" && state.tab && d.category_tab!==state.tab) return false;
  if(skip!=="region" && state.region && String(d.region_id)!==state.region) return false;
  if(skip!=="tags" && state.tags.length && !state.tags.every(t=>d.thematic_tags.includes(t))) return false;
  if(state.type && d.platform_type!==state.type) return false;
  if(state.lang && !d.languages.includes(state.lang)) return false;
  if(state.status && d.activity_status!==state.status) return false;
  if(state.rel && d.relevance_score!==state.rel) return false;
  if(state.q){
    const hay=[d.platform_name,d.country_or_scope,d.platform_type,d.category_tab,d.why_relevant,d.contact_channel,d.contact_person,d.ngo_affinity,
      d.thematic_tags.join(" "),d.languages.join(" "),Object.keys(d._social||{}).join(" ")].join(" ").toLowerCase();
    if(!state.q.toLowerCase().split(/\s+/).every(w=>hay.includes(w))) return false;
  }
  return true;
}

const CATEGORY_COLOR = {"Activists & Advocates":"#a43c12", "NGOs & Advocacy":"#176047", "Magazines & Media":"#384e9c", "Podcasts & Newsletters":"#783c86"};
function tabs(){
  const pool=DATA.filter(d=>match(d,"tab"));
  const cnt={}; pool.forEach(d=>cnt[d.category_tab]=(cnt[d.category_tab]||0)+1);
  $("#tabs").innerHTML=TABS.map(t=>`<button type="button" class="tab" role="tab" style="--category:${CATEGORY_COLOR[t.id]||'#222222'}" data-t="${esc(t.id)}" aria-selected="${state.tab===t.id}"><span class="category-dot" aria-hidden="true"></span>${esc(t.label)}<sup>${t.id?(cnt[t.id]||0):pool.length}</sup></button>`).join("");
  $("#tab-note").textContent=TABS.find(t=>t.id===state.tab).note;
}

function tagFilters(){
  const pool=DATA.filter(d=>match(d,"tags"));
  const cnt={};
  pool.forEach(d=>(d.thematic_tags||[]).forEach(t=>cnt[t]=(cnt[t]||0)+1));
  const mk=(t,isL1)=>{
    const on=state.tags.includes(t);
    const c=cnt[t]||0;
    return `<button type="button" class="tchip${isL1?" l1":""}${on?" on":""}${!c&&!on?" zero":""}" data-tag="${esc(t)}" aria-pressed="${on}">${esc(t)}<span class="tc">${c}</span></button>`;
  };
  $("#tags-l1").innerHTML=LAYER1_TAGS.map(t=>mk(t,true)).join("");
  $("#tags-l2").innerHTML=LAYER2_TAGS.map(t=>mk(t,false)).join("");
  const bar=$("#active-tags");
  if(!state.tags.length){bar.hidden=true; bar.innerHTML=""; return;}
  bar.hidden=false;
  bar.innerHTML=`<span class="ab-label">Active tags (AND):</span>`+state.tags.map(t=>`<button type="button" class="tchip on" data-tag="${esc(t)}" title="Remove tag">${esc(t)} ×</button>`).join("")+`<button type="button" class="linkbtn" id="clear-tags" style="min-height:28px;margin-left:6px"><span class="u">Clear tags</span></button>`;
  $("#clear-tags").onclick=()=>{state.tags=[]; refresh();};
}
function toggleTag(t){
  const i=state.tags.indexOf(t);
  if(i>=0) state.tags.splice(i,1); else state.tags.push(t);
  refresh();
}
function regionList(){
  const pool=DATA.filter(d=>match(d,"region"));
  const cnt={}; pool.forEach(d=>cnt[d.region_id]=(cnt[d.region_id]||0)+1);
  const item=(id,no,name,c)=>`<button type="button" class="rg${state.region===id?" on":""}${c?"":" zero"}" data-r="${id}" aria-pressed="${state.region===id}"><span class="no">${no}</span><span><span class="nm">${esc(name)}</span></span><span class="c">${c}</span></button>`;
  $("#region-list").innerHTML=item("","00","All regions",pool.length)+REGIONS.map(r=>item(String(r.id),String(r.id).padStart(2,"0"),r.name,cnt[r.id]||0)).join("");
}

function splitName(n){
  const m=/^(.*?)\s*\((@[^)]+)\)\s*$/.exec(n||"");
  return m?{name:m[1],handle:m[2]}:{name:n,handle:""};
}
function initials(n){
  const w=(n||"").replace(/[^\p{L}\p{N}\s]/gu," ").trim().split(/\s+/).filter(Boolean);
  return ((w[0]||"?")[0]+(w.length>1?w[w.length-1][0]:"")).toUpperCase();
}
function avatar(d, name){
  const isKol=d.category_tab==="Activists & Advocates";
  if(!isKol && !d.avatar_url) return "";
  const ini=esc(initials(name));
  const img=d.avatar_url?`<img src="${esc(d.avatar_url)}" alt="" width="44" height="44" loading="lazy" decoding="async" referrerpolicy="no-referrer" onerror="this.remove()">`:"";
  return `<span class="av" aria-hidden="true">${ini}${img?`<span style="position:absolute;inset:0">${img}</span>`:""}</span>`;
}

function channels(d){
  const s=Object.assign({}, d._social||{});
  const wk=hostKey(d.website_url);
  if(d.website_url){ if(wk){ if(!s[wk]) s[wk]=d.website_url; } else s.website=d.website_url; }
  const seen=new Set();
  const items=ORDER.filter(k=>s[k]&&!seen.has(s[k])&&seen.add(s[k])).map(k=>{
    const img=ICON[k]?`<img src="${ICON[k]}" alt="" width="19" height="19" loading="lazy">`:GLOBE;
    return `<a class="${k==="youtube"?"yt":""}" href="${esc(s[k])}" target="_blank" rel="noopener" title="${LABEL[k]}" aria-label="${esc(d.platform_name)} on ${LABEL[k]}">${img}</a>`;
  });
  return items.length?`<div class="ch">${items.join("")}</div>`:`<div class="ch"><span class="none">—</span></div>`;
}

function person(d, name){
  let p=(d.contact_person||"").trim();
  if(!p||p==="Unknown") return "";
  const selfy=/\bSelf\b/i.test(p);
  p=p.replace(/\s*\(?\bSelf\s*\(([^)]*)\)\)?\s*$/i,"").replace(/^Self\b.*$/i,"").trim();
  if(!p) return `<div class="cp">Direct<small>Self-managed profile</small></div>`;
  const [n,...r]=p.split(/\s+[—–]\s+/);
  if(n===name && !r.length) return `<div class="cp">Direct<small>Self-managed profile</small></div>`;
  const role=r.join(" — ")+(selfy?(r.length?" · ":"")+"self-managed":"");
  return `<div class="cp">${esc(n===name?"Direct":n)}${role?`<small>${esc(role)}</small>`:""}</div>`;
}
function contact(d, name){
  const c=(d.contact_channel||"Unknown").trim();
  const emails=c.match(/[^\s@/()]+@[^\s@/()]+\.[a-z]{2,}/gi)||[];
  const url=(c.match(/https?:\/\/[^\s)]+/i)||[])[0];
  const ig=/\bIG\b/.test(c), xx=/(^|\s|or\s)X\s*\(/.test(c);
  let link;
  if(c==="Unknown") link=`<span class="unk">No public contact</span>`;
  else if(emails.length) link=`<a class="u" href="mailto:${esc(emails[0])}" title="${esc(c)}">${MAIL}<span>Email${emails.length>1?` +${emails.length-1}`:""}</span></a>`;
  else if(url) link=`<a class="u" href="${esc(url)}" target="_blank" rel="noopener" title="${esc(c)}">${ARROW}<span>Contact</span></a>`;
  else if(ig||xx){
    const k=ig?"instagram":"x", h=(c.match(/@([\w.]+)/)||[])[1];
    const href=(d._social||{})[k]||(h?(k==="x"?"https://x.com/":"https://www.instagram.com/")+h:"");
    const lab=ig?"Instagram DM":"X DM";
    link=href?`<a class="u" href="${esc(href)}" target="_blank" rel="noopener" title="${esc(c)}">${ARROW}<span>${lab}</span></a>`:`<span title="${esc(c)}">${lab}</span>`;
  }
  else link=`<span>${esc(c)}</span>`;
  return person(d,name)+link;
}

function row(d){
  const {name,handle}=splitName(d.platform_name);
  const isKol=d.category_tab==="Activists & Advocates";
  const meta=`${isKol?"":`<span class="ty">${esc(d.platform_type)}</span><br>`}${esc(d.country_or_scope)} · ${d.languages.map(l=>esc(l.toUpperCase())).join(", ")}`;
  return `<tr>
    <td class="c-name"><div class="who">${avatar(d,name)}<div>
      <div class="category-label" style="--category:${CATEGORY_COLOR[d.category_tab]||'#222222'}"><span class="category-dot" aria-hidden="true"></span>${esc(d.category_tab)}</div><div class="pn">${esc(name)}</div>${handle?`<div class="handle">${esc(handle)}</div>`:""}
      <div class="pm">${meta}</div>
      ${d._followers?`<span class="fol">${fmt(d._followers)} followers</span>`:""}
    </div></div></td>
    <td class="c-rgn"><div class="rgn"><span class="no">${String(d.region_id).padStart(2,"0")}</span>${esc((REGIONS.find(r=>r.id===d.region_id)||{}).name||d.region_name)}</div></td>
    <td class="c-fit"><div class="tags">${d.thematic_tags.map(t=>`<button type="button" class="tag-btn${L1_SET.has(t)?" l1":""}${state.tags.includes(t)?" on":""}" data-tag="${esc(t)}" title="Filter by ${esc(t)}">${esc(t)}</button>`).join("")}</div>
      <div class="rel${d.relevance_score==="High"?"":" m"}"><i></i>${esc(d.relevance_score)}</div></td>
    <td class="c-why"><div class="why">${esc(d.why_relevant)}</div>${d.ngo_affinity?`<div class="aff"><b>Affiliation</b> · ${esc(d.ngo_affinity)}</div>`:""}${(d.source_urls&&d.source_urls[0])?`<a class="u source-link" href="${esc(d.source_urls[0])}" target="_blank" rel="noopener">Source ↗</a>`:""}</td>
    <td class="c-ch">${channels(d)}</td>
    <td class="c-ct"><div class="ct">${contact(d,name)}</div></td>
    <td class="c-st"><span class="st${d.verification_label==="Verified"?"":" rep"}">${d.verification_label==="Verified"?CHECK:""}${esc(d.verification_label)}</span><div class="pm"><span style="white-space:nowrap">${esc(d.verified_at)}</span></div></td>
  </tr>`;
}

function sorted(rows){
  // Creators: biggest audience first; others keep the dataset order (region, then name).
  if(state.tab==="Activists & Advocates") return rows.slice().sort((a,b)=>b._followers-a._followers);
  return rows;
}

function render(){
  const rows=sorted(DATA.filter(d=>match(d)));
  const vis=rows.slice(0,state.shown);
  $("#count").innerHTML=`<b>${rows.length}</b> of ${DATA.length} records${rows.length>vis.length?` · showing ${vis.length}`:""}`;
  $("#empty").hidden=rows.length>0;
  $("#rows").innerHTML=vis.map(row).join("");
  $("#more").hidden=rows.length<=vis.length;
  $("#more-btn").textContent=`Show ${Math.min(PAGE,rows.length-vis.length)} more`;
  tabs(); regionList(); tagFilters();
}
function refresh(){state.shown=PAGE; render();}

function download(name,text,mime){
  const a=document.createElement("a"); a.href=URL.createObjectURL(new Blob([text],{type:mime})); a.download=name; a.click();
  setTimeout(()=>URL.revokeObjectURL(a.href),1500);
}
const strip=({_social,_followers,...r})=>r;
function exportCSV(){
  const rows=sorted(DATA.filter(d=>match(d)));
  const cols=["id","category_tab","region_id","region_name","continent","country_or_scope","platform_name","platform_type","contact_person","contact_channel",
    "followers_estimate","ngo_affinity","languages","website_url","facebook","instagram","x","youtube","linkedin",
    "relevance_score","thematic_tags","activity_status","verification_label","verified_at","why_relevant"];
  const q=v=>`"${String(v==null?"":v).replace(/"/g,'""')}"`;
  const val=(r,c)=>["facebook","instagram","x","youtube","linkedin"].includes(c)?(r._social||{})[c]||"":Array.isArray(r[c])?r[c].join(";"):r[c];
  download("platforms.csv","﻿"+[cols.join(",")].concat(rows.map(r=>cols.map(c=>q(val(r,c))).join(","))).join("\r\n"),"text/csv;charset=utf-8");
}
$("#csv").onclick=exportCSV; $("#csv-top").onclick=exportCSV;
$("#json").onclick=()=>download("platforms.json",JSON.stringify(sorted(DATA.filter(d=>match(d))).map(strip),null,2),"application/json");
function reset(){
  Object.assign(state,{q:"",region:"",type:"",lang:"",status:"",rel:"",tags:[]});
  ["#q","#f-lang","#f-status","#f-rel"].forEach(s=>$(s).value=""); typeOptions(); refresh();
}
$("#reset").onclick=reset; $("#reset2").onclick=reset;
$("#more-btn").onclick=()=>{state.shown+=PAGE; render();};
$("#q").oninput=e=>{state.q=e.target.value.trim();refresh();};
$("#f-type").onchange=e=>{state.type=e.target.value;refresh();};
$("#f-lang").onchange=e=>{state.lang=e.target.value;refresh();};
$("#f-status").onchange=e=>{state.status=e.target.value;refresh();};
$("#f-rel").onchange=e=>{state.rel=e.target.value;refresh();};
$("#tag-filters").onclick=e=>{const b=e.target.closest("[data-tag]"); if(b) toggleTag(b.dataset.tag);};
$("#rows").onclick=e=>{const b=e.target.closest(".tag-btn[data-tag]"); if(b) toggleTag(b.dataset.tag);};
function setTab(t){state.tab=t; typeOptions(); refresh();}
$("#tabs").onclick=e=>{const b=e.target.closest(".tab"); if(b) setTab(b.dataset.t);};
$("#tabs").onkeydown=e=>{
  if(!["ArrowLeft","ArrowRight"].includes(e.key)) return;
  const i=TABS.findIndex(t=>t.id===state.tab), n=(i+(e.key==="ArrowRight"?1:-1)+TABS.length)%TABS.length;
  setTab(TABS[n].id); $("#tabs").children[n].focus();
};
document.querySelectorAll("[data-jump]").forEach(a=>a.addEventListener("click",()=>setTab(a.dataset.jump)));
$("#region-list").onclick=e=>{const b=e.target.closest(".rg"); if(!b) return; state.region=b.dataset.r; refresh();};
const SLUG={activists:"Activists & Advocates",kol:"Activists & Advocates",ngo:"NGOs & Advocacy",media:"Magazines & Media",podcasts:"Podcasts & Newsletters"};
const qs=new URLSearchParams(location.search);
if(SLUG[qs.get("tab")]) state.tab=SLUG[qs.get("tab")];
if(/^\d+$/.test(qs.get("region")||"")) state.region=qs.get("region");
if(qs.get("tag")) state.tags=qs.get("tag").split(",").map(s=>s.trim()).filter(Boolean);
typeOptions(); kpis(); render(); $("#foot-count").textContent=DATA.length;
</script>
</body>
</html>
"""

regions = [
    {"id": 1, "name": "Europe"},
    {"id": 2, "name": "North America"},
    {"id": 3, "name": "South Asia"},
    {"id": 4, "name": "Southeast Asia"},
    {"id": 5, "name": "East Asia"},
    {"id": 6, "name": "Central Asia"},
    {"id": 7, "name": "Middle East and North Africa (MENA)"},
    {"id": 8, "name": "Sub-Saharan Africa"},
    {"id": 9, "name": "Latin America and the Caribbean"},
    {"id": 10, "name": "Oceania"},
    {"id": 11, "name": "International and Global Networks"},
]

verified = sum(1 for p in platforms if p.get("verification_label") == "Verified")
kols = sum(1 for p in platforms if p.get("category_tab") == "Activists & Advocates")
html = (HTML.replace("__DATA__", payload)
            .replace("__REGIONS__", json.dumps(regions, ensure_ascii=False))
            .replace("__TODAY__", today)
            .replace("__TOTAL__", str(len(platforms)))
            .replace("__KOLS__", str(kols))
            .replace("__VERIFIED__", str(verified)))

os.makedirs(SITE, exist_ok=True)
with open(os.path.join(SITE, "index.html"), "w") as fh:
    fh.write(html)
icons_out = os.path.join(SITE, "assets", "icons")
os.makedirs(icons_out, exist_ok=True)
for f in os.listdir(ICONS_SRC):
    shutil.copy(os.path.join(ICONS_SRC, f), icons_out)
# Keep the downloadable data files next to the page in step with data/.
for f in ("platforms.json", "platforms.csv"):
    src = os.path.join(ROOT, "data", f)
    if os.path.exists(src):
        shutil.copy(src, os.path.join(SITE, f))
print("wrote site/index.html", len(html), "bytes;", len(platforms), "records;", kols, "activists & advocates")
