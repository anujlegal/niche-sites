import json, os, re, shutil, sys, html, datetime
from sites import SITES, TAG, CONTACT, BOOK, BOOK_SLUG_HINTS

ROOT = os.path.dirname(os.path.abspath(__file__))
TODAY = datetime.date.today().isoformat()
E = html.escape

def load(key, part):
    p = os.path.join(ROOT, "content", f"{key}-{part}.json")
    if not os.path.exists(p):
        return {}
    return json.load(open(p, encoding="utf-8"))

def cut(s, n):
    if len(s) <= n: return s
    s = s[:n].rsplit(" ", 1)[0].rstrip(",;:-")
    return s.rstrip(".") + "."

def nodash(s):
    return s.replace("—", ", ").replace("–", "-") if isinstance(s, str) else s

SECTION_LABEL = {"wishes": "Wishes", "messages": "Card messages", "captions": "Captions", "quotes": "Quotes",
                 "jokes": "Jokes", "prayers": "Prayers", "toasts": "Toasts", "ideas": "Ideas"}

def build(key):
    S = SITES[key]; D = S["domain"]; W = S["word"]; base = f"https://{D}"
    out = os.path.join(ROOT, "dist", key)
    if os.path.exists(out): shutil.rmtree(out)
    os.makedirs(out)
    L = load(key, "lists"); A = load(key, "articles"); Gf = load(key, "gifts")
    lists = L.get("lists", {}); arts = A.get("articles", {}); gifts = Gf.get("gifts", {})
    urls = []
    others = [v for k, v in SITES.items() if k != key]
    games = [
        (f"{key}-trivia-quiz" if key != "newyear" else "new-year-trivia-quiz", f"{W} Trivia Quiz", "Ten questions at a time, with a fun fact after every answer. New questions each round.", "trivia"),
        (f"{key}-memory-game" if key != "newyear" else "new-year-memory-game", f"{W} Memory Game", "Flip the cards and match the pairs in as few moves as you can.", "memory"),
        (f"{key}-word-scramble" if key != "newyear" else "new-year-word-scramble", f"{W} Word Scramble", "Unscramble festive words. Great for kids, families and office breaks.", "scramble"),
        (f"{key}-card-maker" if key != "newyear" else "new-year-card-maker", f"{W} Card Maker", "Turn any wish into a printable, shareable card image. Free, no sign-up.", "card"),
        (S["tool"][0], S["tool"][1], S["tool"][2], "tool"),
    ]
    card_path = f"/games/{games[3][0]}/"
    cd_slug = {"christmas": "how-many-days-until-christmas", "newyear": "how-many-days-until-new-year",
               "thanksgiving": "how-many-days-until-thanksgiving"}[key]

    def link(slug): return f"/{slug}/"

    def page(path, title, meta, body, crumbs=None, schema=None, h_extra=""):
        crumbs = crumbs or []; meta = cut(meta, 158)
        sch = [{"@context": "https://schema.org", "@type": "WebSite", "name": S["name"], "url": base + "/", "publisher": {"@id": base + "/#org"}},
               {"@context": "https://schema.org", "@type": "Organization", "@id": base + "/#org", "name": S["name"], "url": base + "/", "email": CONTACT, "logo": {"@type": "ImageObject", "url": base + "/icon-512.png", "width": 512, "height": 512}}] if path == "/" else []
        if crumbs:
            sch.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": n, "item": base + u} for i, (n, u) in enumerate([("Home", "/")] + crumbs)]})
        sch += schema or []
        cr = ""
        if crumbs:
            cr = '<nav class="crumb"><a href="/">Home</a>' + "".join(
                f' / <a href="{u}">{E(n)}</a>' if i < len(crumbs) - 1 else f" / {E(n)}" for i, (n, u) in enumerate(crumbs)) + "</nav>"
        nav = f'''<nav class="nav"><a href="/wishes/">Wishes</a><a href="/gifts/">Gift Ideas</a><a href="/ideas/">Ideas &amp; Guides</a><a href="/games/">Games</a><a href="/{cd_slug}/">Countdown</a></nav>'''
        sis = "".join(f'<a href="https://{o["domain"]}/">{E(o["name"])}</a>' for o in others)
        doc = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(meta)}"><link rel="canonical" href="{base}{path}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(meta)}"><meta property="og:url" content="{base}{path}"><meta property="og:type" content="website"><meta property="og:site_name" content="{E(S["name"])}"><meta name="twitter:card" content="summary_large_image">
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1"><meta name="theme-color" content="{S["accent"]}">
<meta property="og:image" content="{base}/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{E(S["name"])}"><meta name="twitter:image" content="{base}/og.png">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon-96x96.png" type="image/png" sizes="96x96"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest"><link rel="sitemap" type="application/xml" href="/sitemap_index.xml"><link rel="alternate" type="text/plain" title="LLM summary" href="/llms.txt">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="{S["font_url"]}" rel="stylesheet">
<link rel="stylesheet" href="/style.css"><style>:root{{--a:{S["accent"]};--a2:{S["accent2"]};--s:{S["soft"]};--hf:{S["head_css"]}}}</style>
{"".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in sch)}{h_extra}</head><body>
<header class="top"><div class="w"><a class="logo" href="/"><span>{S["mark"]}</span>{E(S["name"])}</a>{nav}<button class="mb" aria-label="Menu">Menu</button></div></header>
<main class="w">{cr}{body}</main>
<footer class="foot"><div class="w"><div class="fg">
<div><a class="logo" href="/" style="margin:0 0 8px"><span>{S["mark"]}</span>{E(S["name"])}</a><p>{E(S["tagline"])}. Written and updated for {S["year"]}.</p></div>
<div><h4>Explore</h4><a href="/wishes/">All wishes</a><a href="/gifts/">Gift guides</a><a href="/ideas/">Ideas &amp; guides</a><a href="/games/">Games &amp; tools</a></div>
<div><h4>Site</h4><a href="/sitemap/">Sitemap</a><a href="/about/">About</a><a href="/contact/">Contact &amp; advertise</a><a href="/privacy/">Privacy</a></div>
<div><h4>Sister sites</h4>{sis}</div></div>
<p class="disc">Affiliate disclosure: some links on this site are affiliate links, including links to Amazon. As an Amazon Associate we earn from qualifying purchases, at no extra cost to you. &copy; {datetime.date.today().year} {E(S["name"])} ({D}).</p></div></footer>
<script src="/site.js" defer></script></body></html>'''
        p = os.path.join(out, path.strip("/"), "index.html") if path != "/" else os.path.join(out, "index.html")
        if path.endswith(".html"): p = os.path.join(out, path.strip("/"))
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w", encoding="utf-8").write(nodash(doc))
        if not path.endswith(".html") and "noindex" not in h_extra: urls.append(path)

    def faqs_html(fq):
        if not fq: return "", []
        h = '<section class="faq"><h2>Frequently asked questions</h2>' + "".join(
            f"<details><summary>{E(f['q'])}</summary><p>{E(f['a'])}</p></details>" for f in fq) + "</section>"
        return h, [{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": f["a"]}} for f in fq]}]

    def related(cur, pool, n=6, label="Keep browsing"):
        items = [(s, d) for s, d in pool if s != cur][:n]
        if not items: return ""
        return f'<section class="rel"><h2>{label}</h2><ul class="idx">' + "".join(
            f'<li><a href="{link(s)}">{E(d.get("h1") or d["title"])}</a></li>' for s, d in items) + "</ul></section>"

    list_items = list(lists.items()); gift_items = list(gifts.items()); art_items = list(arts.items())

    # ---- list pages
    for slug, d in list_items:
        groups = d.get("groups", [])
        toc = '<div class="toc">' + "".join(f'<a href="#g{i}">{E(g["heading"])}</a>' for i, g in enumerate(groups)) + "</div>" if len(groups) > 1 else ""
        body = f'<header class="ph"><p class="kick">{SECTION_LABEL.get(d.get("section"), "Wishes")}</p><h1>{E(d["h1"])}</h1><div class="intro">{d.get("intro", "")}</div><p class="small" style="color:#777;font-size:.88rem">Updated {datetime.date.today().strftime("%B %Y")} · {sum(len(g["items"]) for g in groups)} messages</p></header>{toc}'
        n = 0
        for i, g in enumerate(groups):
            body += f'<h2 id="g{i}">{E(g["heading"])}</h2><ol class="wl" style="counter-reset:w {n}">'
            for it in g["items"]:
                body += f'<li><div class="tx">{E(it)}</div><div class="acts"><button data-copy>Copy</button><a data-wa target="_blank" rel="noopener">WhatsApp</a><a data-card="{card_path}">Make card</a></div></li>'
                n += 1
            body += "</ol>"
        if d.get("how"): body += f'<section class="art"><h2>{E(d["how"]["h2"])}</h2>{d["how"]["html"]}</section>'
        if d.get("tip"): body += f'<div class="tip">{d["tip"]}</div>'
        # gift cross link
        rec = slug.split("-for-")[-1] if "-for-" in slug else None
        gmatch = [(s, g) for s, g in gift_items if rec and rec in s]
        if gmatch:
            s, g = gmatch[0]
            body += f'<div class="tip"><p><strong>Need a gift too?</strong> See our <a href="{link(s)}">{E(g["h1"])}</a>.</p></div>'
        fh, fs = faqs_html(d.get("faqs"))
        body += fh + related(slug, [x for x in list_items if x[1].get("section") == d.get("section")] + list_items, 9, "More wishes and messages")
        page(link(slug), d["title"], d["meta"], body, [("Wishes", "/wishes/"), (d.get("nav") or d["h1"], link(slug))], fs)

    # ---- gift pages
    for slug, d in gift_items:
        picks = list(d.get("picks", []))
        feat = any(h in slug for h in BOOK_SLUG_HINTS)
        body = f'<header class="ph"><p class="kick">Gift guide</p><h1>{E(d["h1"])}</h1><div class="intro">{d.get("intro", "")}</div></header><div class="picks">'
        il = []
        n = 0
        if feat:
            n += 1
            body += f'<div class="pick feat"><div class="no">{n}</div><div><span class="cat">{BOOK["category"]}</span><span class="badge">Editor&#39;s pick</span><h3>{E(BOOK["name"])}</h3><p>{E(BOOK["why"])}</p></div><a class="btn go" href="{BOOK["url"]}" target="_blank" rel="sponsored nofollow noopener">View on Amazon</a></div>'
            il.append(BOOK["name"])
        for p in picks:
            n += 1
            u = f"https://www.amazon.com/dp/{p['asin']}?tag={TAG}"
            body += f'<div class="pick"><div class="no">{n}</div><div><span class="cat">{E(p.get("category", ""))}</span><h3>{E(p["name"])}</h3><p>{E(p["why"])}</p></div><a class="btn go" href="{u}" target="_blank" rel="sponsored nofollow noopener">View on Amazon</a></div>'
            il.append(p["name"])
        body += "</div>"
        if d.get("buying_tip"): body += f'<div class="tip">{d["buying_tip"]}</div>'
        rec = slug.split("-for-")[-1] if "-for-" in slug else None
        wm = [(s, w) for s, w in list_items if rec and s.endswith("for-" + rec)]
        if wm:
            body += f'<div class="tip"><p><strong>Add a message:</strong> pair your gift with one of our <a href="{link(wm[0][0])}">{E(wm[0][1]["h1"])}</a>.</p></div>'
        fh, fs = faqs_html(d.get("faqs"))
        body += fh + related(slug, gift_items, 9, "More gift guides")
        sch = fs + [{"@context": "https://schema.org", "@type": "ItemList", "name": d["h1"], "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": nm} for i, nm in enumerate(il)]}]
        page(link(slug), d["title"], d["meta"], body, [("Gift Ideas", "/gifts/"), (d.get("nav") or d["h1"], link(slug))], sch)

    # ---- articles
    for slug, d in art_items:
        secs = d.get("sections", [])
        toc = '<div class="toc">' + "".join(f'<a href="#s{i}">{E(s["h2"])}</a>' for i, s in enumerate(secs)) + "</div>" if len(secs) > 3 else ""
        body = f'<article class="art nr"><header class="ph"><p class="kick">Guide</p><h1>{E(d["h1"])}</h1><div class="intro">{d.get("intro", "")}</div><p class="small" style="color:#777;font-size:.88rem">Updated {datetime.date.today().strftime("%B %Y")}</p></header>{toc}'
        body += "".join(f'<h2 id="s{i}">{E(s["h2"])}</h2>{s["html"]}' for i, s in enumerate(secs))
        fh, fs = faqs_html(d.get("faqs"))
        body += fh + "</article>" + related(slug, art_items, 9, "More guides")
        sch = fs + [{"@context": "https://schema.org", "@type": "Article", "headline": d["h1"], "dateModified": TODAY,
                     "author": {"@type": "Organization", "name": S["name"]}, "publisher": {"@type": "Organization", "name": S["name"]},
                     "mainEntityOfPage": base + link(slug)}]
        page(link(slug), d["title"], d["meta"], body, [("Ideas & Guides", "/ideas/"), (d.get("nav") or d["h1"], link(slug))], sch)

    # ---- hubs
    def hub(path, h1, intro, items, crumb, title, meta, card=False):
        body = f'<header class="ph"><h1>{E(h1)}</h1><div class="intro"><p>{E(intro)}</p></div></header>'
        if card:
            body += '<div class="cards">' + "".join(f'<a class="card" href="{link(s)}"><span class="kick">{E(kick)}</span><h3>{E(d.get("h1") or d["title"])}</h3><p>{E(d["meta"][:120])}</p></a>' for s, d, kick in items) + "</div>"
        else:
            body += '<ul class="idx">' + "".join(f'<li><a href="{link(s)}">{E(d.get("h1") or d["title"])}</a><span>{E(kick)}</span></li>' for s, d, kick in items) + "</ul>"
        page(path, title, meta, body, [(crumb, path)])
    hub("/wishes/", f"{W} wishes, messages and quotes", f"Every collection on the site, sorted by who you are writing to. Copy any line, send it on WhatsApp, or turn it into a card.",
        [(s, d, SECTION_LABEL.get(d.get("section"), "")) for s, d in list_items], "Wishes",
        f"{W} Wishes, Messages and Quotes {S['year']} | {S['name']}", f"Browse every {W} wish, card message, caption and quote collection for friends, family, partners, colleagues and clients. Copy and share in one tap.")
    hub("/gifts/", f"{W} gift ideas", "Hand-picked gift guides for every person on your list, with picks you can order on Amazon.",
        [(s, d, "Gift guide") for s, d in gift_items], "Gift Ideas",
        f"{W} Gift Ideas {S['year']}: Guides for Everyone | {S['name']}", f"{W} gift ideas for him, her, partners, parents, friends, colleagues and more. Practical, thoughtful picks with quick links to buy.", card=True)
    hub("/ideas/", f"{W} ideas and guides", "History, traditions, party plans, menus and hosting checklists.",
        [(s, d, "Guide") for s, d in art_items], "Ideas & Guides",
        f"{W} Ideas, History and Party Guides | {S['name']}", f"The story of {W}, traditions around the world, party ideas, menus, games and hosting checklists, all in one place.", card=True)
    gbody = f'<header class="ph"><h1>{W} games and tools</h1><div class="intro"><p>Free to play in your browser, on phone or laptop. No sign-up, no downloads.</p></div></header><div class="cards">'
    gbody += "".join(f'<a class="card" href="/games/{g[0]}/"><span class="kick">{"Tool" if g[3] == "tool" else "Game"}</span><h3>{E(g[1])}</h3><p>{E(g[2])}</p></a>' for g in games)
    gbody += f'<a class="card" href="/{cd_slug}/"><span class="kick">Countdown</span><h3>How many days until {W}?</h3><p>A live countdown to {E(S["target_label"])}.</p></a></div>'
    page("/games/", f"Free {W} Games and Tools Online | {S['name']}", f"Play free {W} games online: trivia quiz, memory match, word scramble, a card maker and the {S['tool'][1]}. Works on any device.", gbody, [("Games", "/games/")])

    # ---- games
    hubw = lists.get(S["hub_wishes"], {})
    pool = [it for g in hubw.get("groups", []) for it in g["items"]][:60] or [f"Happy {W}!"]
    res = {}
    if key == "newyear":
        r = lists.get("new-year-resolution-ideas", {})
        res = {g["heading"]: g["items"] for g in r.get("groups", [])}
    gd = {"trivia": L.get("trivia", []), "memory": L.get("memory", []), "scramble": L.get("scramble", []), "wishes": pool,
          "res": res, "title": f"Happy {W}" if key != "christmas" else "Merry Christmas", "domain": D, "font": S["head_css"].split(",")[0]}
    gjs = f'<script type="application/json" id="gd">{json.dumps(gd, ensure_ascii=False)}</script>'
    themes = {"christmas": [("Pine", "#ffffff|#1f4d3a|#1b1b1b"), ("Cranberry", "#fbf3f2|#b3261e|#2a1a1a"), ("Night", "#14261e|#e6c66e|#f4f1e8")],
              "newyear": [("Gold on black", "#141414|#c9a548|#f3efe4"), ("Ivory", "#fbf8f1|#a8842c|#1b1b1b"), ("Midnight", "#121a33|#e7d49b|#eef0f7")],
              "thanksgiving": [("Harvest", "#faf5ef|#8a3b12|#2b1d12"), ("Cream", "#ffffff|#5b4a1f|#1b1b1b"), ("Maple", "#3a1f10|#f0b96b|#fbeedd")]}[key]
    for slug, name, desc, kind in games:
        intro = f'<header class="ph"><p class="kick">{"Free tool" if kind == "tool" else "Free game"}</p><h1>{E(name)}</h1><div class="intro"><p>{E(desc)}</p></div></header>'
        if kind == "trivia": g = '<div class="game" id="trivia"></div>'
        elif kind == "memory": g = '<div class="game" id="memory"></div>'
        elif kind == "scramble": g = '<div class="game" id="scramble"></div>'
        elif kind == "card":
            g = f'''<div class="game" id="cardmaker"><div class="row" style="align-items:start"><div><label><b>Your message</b></label><textarea id="cmsg"></textarea>
<p class="row" style="margin-top:10px"><input type="text" id="cfrom" placeholder="From (optional)"><select id="cth">{"".join(f'<option value="{v}">{n}</option>' for n, v in themes)}</select></p>
<p class="row"><button class="btn" id="cdl">Download card</button><button class="btn o" id="cnew">Random wish</button></p><p style="font-size:.9rem;color:#666">Tip: pick any wish on the site and tap "Make card" to bring it here.</p></div>
<div><canvas width="1080" height="1080"></canvas></div></div></div>'''
        elif slug == "secret-santa-generator":
            g = '<div class="game" id="santa"><label><b>Enter names</b> (one per line)</label><textarea id="ssn" placeholder="Ana&#10;Ben&#10;Chloe&#10;Dev"></textarea><p style="margin-top:12px"><button class="btn" id="ssgo">Draw names</button></p><div id="ssr"></div><p style="font-size:.9rem;color:#666">Names stay in your browser. Nothing is sent or stored.</p></div>'
        elif slug == "resolution-generator":
            g = '<div class="game" id="resgen"><div class="row"><select id="rcat"></select><button class="btn" id="rgo">Give me a resolution</button></div><div class="big" id="rout"></div><p><a href="/new-year-resolution-ideas/">See all resolution ideas</a> · <a href="/how-to-keep-new-year-resolutions/">How to keep them</a></p></div>'
        else:
            g = '<div class="game" id="potluck"><div class="row"><select id="pcat"></select><input type="text" id="pdish" placeholder="Dish, e.g. Mashed potatoes"><input type="text" id="pname" placeholder="Who is bringing it"><button class="btn" id="padd">Add</button></div><div id="plist"></div><p class="row" style="margin-top:14px"><button class="btn" id="pcopy">Copy list to share</button><button class="btn o" id="pclear">Start over</button></p><p style="font-size:.9rem;color:#666">Your list is saved in this browser only.</p></div>'
        more = '<section class="rel"><h2>More games</h2><ul class="idx">' + "".join(f'<li><a href="/games/{x[0]}/">{E(x[1])}</a></li>' for x in games if x[0] != slug) + "</ul></section>"
        hf = '<section class="faq"><h2>Frequently asked questions</h2>' + f"<details><summary>Is the {E(name)} free?</summary><p>Yes. It is completely free, runs in your browser and needs no sign-up or download.</p></details><details><summary>Does it work on phones?</summary><p>Yes. It works on any modern phone, tablet or computer.</p></details></section>"
        page(f"/games/{slug}/", f"{name}: Free Online | {S['name']}", f"{desc} Free {W} {('tool' if kind == 'tool' else 'game')} that works on any phone or computer."[:158], intro + g + hf + more, [("Games", "/games/"), (name, f"/games/{slug}/")], [], gjs)

    # ---- countdown
    cb = f'''<header class="ph"><p class="kick">Live countdown</p><h1>How many days until {W}?</h1><div class="intro"><p>{E(S["target_label"])}. The clock below updates every second, in your local time.</p></div></header>
<div class="cd" data-t="{S["target"]}"><div class="n"></div><p class="t">Counting down to {E(S["target_label"])}</p></div>'''
    when = [s for s in arts if s.startswith("when-is")]
    if when: cb += f'<div class="tip"><p>Want the full date details, holidays and related days? Read <a href="{link(when[0])}">{E(arts[when[0]]["h1"])}</a>.</p></div>'
    page(f"/{cd_slug}/", f"How Many Days Until {W}? Live Countdown {S['year']}", f"Live countdown to {S['target_label']}. See exactly how many days, hours, minutes and seconds are left.", cb, [(f"Days until {W}", f"/{cd_slug}/")])

    # ---- home
    hb = f'''<section class="hero"><div><p class="kick">{E(S["tagline"])}</p><h1>{E(S["hero"])}</h1><p class="l">Copy-ready wishes for everyone in your life, gift guides that skip the filler, and games for the whole table.</p>
<p class="ctas" style="display:flex;gap:10px;flex-wrap:wrap;margin-top:22px"><a class="btn" href="/{S["hub_wishes"]}/">Browse wishes</a><a class="btn o" href="/gifts/">Find a gift</a></p></div>
<a href="/{cd_slug}/" style="text-decoration:none;color:inherit"><div class="cd" data-t="{S["target"]}"><p class="kick">Countdown</p><div class="n"></div><p class="t">to {E(S["target_label"])}</p></div></a></section>'''
    wl = [(s, d) for s, d in list_items if d.get("section") == "wishes"]
    hb += '<section class="sec"><div class="sh"><h2>Wishes for everyone</h2><a href="/wishes/">All wishes</a></div><ul class="idx">' + "".join(f'<li><a href="{link(s)}">{E(d.get("h1"))}</a></li>' for s, d in wl[:18]) + "</ul></section>"
    hb += '<section class="sec"><div class="sh"><h2>Gift guides</h2><a href="/gifts/">All gift guides</a></div><div class="cards">' + "".join(f'<a class="card" href="{link(s)}"><span class="kick">Gift guide</span><h3>{E(d["h1"])}</h3></a>' for s, d in gift_items[:8]) + "</div></section>"
    ol = [(s, d) for s, d in list_items if d.get("section") != "wishes"]
    if ol: hb += '<section class="sec"><div class="sh"><h2>Messages, captions and more</h2></div><ul class="idx">' + "".join(f'<li><a href="{link(s)}">{E(d.get("h1"))}</a><span>{SECTION_LABEL.get(d.get("section"), "")}</span></li>' for s, d in ol) + "</ul></section>"
    hb += '<section class="sec"><div class="sh"><h2>Games and tools</h2><a href="/games/">All games</a></div><div class="cards">' + "".join(f'<a class="card" href="/games/{g[0]}/"><span class="kick">{"Tool" if g[3] == "tool" else "Game"}</span><h3>{E(g[1])}</h3><p>{E(g[2])}</p></a>' for g in games) + "</div></section>"
    hb += '<section class="sec" style="border:0"><div class="sh"><h2>Ideas and guides</h2><a href="/ideas/">All guides</a></div><ul class="idx">' + "".join(f'<li><a href="{link(s)}">{E(d["h1"])}</a></li>' for s, d in art_items) + "</ul></section>"
    page("/", S["home_title"], f"Copy-ready {W} {S['year']} wishes for family, friends, partners and colleagues, gift ideas for everyone, free games and a live countdown.", hb)

    # ---- static pages
    page("/about/", f"About {S['name']}", f"About {S['name']}, an independent guide to {W} wishes, gifts, traditions and games.",
         f'<article class="nr"><header class="ph"><h1>About {E(S["name"])}</h1></header><p>{E(S["name"])} is an independent site for everything {E(W)}: wishes and messages you can send in a tap, gift guides for every person on your list, the history and traditions behind the day, and free games for families, friends and offices.</p><p>Everything here is written by people, checked for accuracy and refreshed every season. Gift picks are chosen for usefulness and reviews, not paid placement. Some links are affiliate links, which help keep the site free.</p><p>Got a suggestion or spotted a mistake? <a href="/contact/">Get in touch</a>.</p></article>', [("About", "/about/")])
    page("/contact/", f"Contact and Advertise | {S['name']}", f"Contact {S['name']} for advertising, sponsored placements, partnerships, corrections or general questions.",
         f'''<article class="nr"><header class="ph"><h1>Contact and advertise</h1><div class="intro"><p>One inbox handles everything. We usually reply within two working days.</p></div></header>
<h2>Advertising and partnerships</h2><p>We offer sponsored gift-guide placements, featured listings, homepage banners and seasonal campaigns across {E(S["name"])} and our sister sites. Email us with your brand, product link and the dates you have in mind.</p>
<h2>General questions and corrections</h2><p>Found an error, want a wish category added, or have a question about a guide? We would love to hear it.</p>
<p class="big" style="font-size:1.5rem"><a href="mailto:{CONTACT}">{CONTACT}</a></p></article>''', [("Contact", "/contact/")])
    page("/privacy/", f"Privacy Policy | {S['name']}", f"How {S['name']} handles data, cookies and affiliate links.",
         f'<article class="nr"><header class="ph"><h1>Privacy policy</h1></header><p>We do not ask you to create an account and we do not collect personal information through our games or tools. Names typed into the Secret Santa generator, potluck planner or card maker stay in your browser and are never sent to us.</p><p>Our pages load fonts from Google Fonts. When you click an affiliate link (for example to Amazon), that retailer may set cookies to track the referral, under its own privacy policy.</p><p>Questions: <a href="mailto:{CONTACT}">{CONTACT}</a>.</p></article>', [("Privacy", "/privacy/")])
    page("/404.html", f"Page not found | {S['name']}", "Page not found.", f'<header class="ph"><h1>That page is not here</h1><div class="intro"><p>Try the <a href="/wishes/">wishes</a>, <a href="/gifts/">gift guides</a> or <a href="/">home page</a>.</p></div></header>', [], [], '<meta name="robots" content="noindex">')

    smb = f'<header class="ph"><h1>Sitemap</h1><div class="intro"><p>Every page on {E(S["name"])}, in one place.</p></div></header>'
    for lab, its in [("Wishes", [(link(s), d["h1"]) for s, d in list_items]), ("Gift guides", [(link(s), d["h1"]) for s, d in gift_items]),
                     ("Guides", [(link(s), d["h1"]) for s, d in art_items]), ("Games and tools", [(f"/games/{g[0]}/", g[1]) for g in games] + [(f"/{cd_slug}/", f"How many days until {W}?")])]:
        smb += f'<section class="sec"><h2>{lab}</h2><ul class="idx">' + "".join(f'<li><a href="{u}">{E(t)}</a></li>' for u, t in its) + "</ul></section>"
    page("/sitemap/", f"Sitemap | {S['name']}", f"All {W} wishes, gift guides, guides and games on {S['name']}.", smb, [("Sitemap", "/sitemap/")])
    shutil.copy(os.path.join(ROOT, "style.css"), out); shutil.copy(os.path.join(ROOT, "site.js"), out)
    sd = os.path.join(ROOT, "static", key)
    if os.path.isdir(sd):
        for f in os.listdir(sd):
            if not f.endswith(".live.txt"): shutil.copy(os.path.join(sd, f), out)
    sm = '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(
        f"<url><loc>{base}{u}</loc><lastmod>{TODAY}</lastmod></url>" for u in urls) + "</urlset>"
    open(os.path.join(out, "sitemap.xml"), "w").write(sm)
    open(os.path.join(out, "sitemap-pages.xml"), "w").write(sm)
    open(os.path.join(out, "sitemap_index.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?><sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><sitemap><loc>{base}/sitemap-pages.xml</loc><lastmod>{TODAY}</lastmod></sitemap></sitemapindex>')
    open(os.path.join(out, "googleed0187f3f86fb6be.html"), "w").write("google-site-verification: googleed0187f3f86fb6be.html")
    rl = os.path.join(sd, "robots.live.txt")
    open(os.path.join(out, "robots.txt"), "w").write(open(rl).read() if os.path.exists(rl) else f"User-agent: *\nAllow: /\nSitemap: {base}/sitemap_index.xml\nSitemap: {base}/sitemap.xml\n")
    llm = f"# {S['name']}\n\n> {S['tagline']}.\n\n## Wishes\n" + "".join(f"- [{d['h1']}]({base}{link(s)})\n" for s, d in list_items) + \
          "\n## Gift guides\n" + "".join(f"- [{d['h1']}]({base}{link(s)})\n" for s, d in gift_items) + \
          "\n## Guides\n" + "".join(f"- [{d['h1']}]({base}{link(s)})\n" for s, d in art_items) + \
          "\n## Games\n" + "".join(f"- [{g[1]}]({base}/games/{g[0]}/)\n" for g in games)
    open(os.path.join(out, "llms.txt"), "w").write(nodash(llm))
    open(os.path.join(out, "_headers"), "w").write("/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n/style.css\n  Cache-Control: public, max-age=86400\n/site.js\n  Cache-Control: public, max-age=86400\n")
    open(os.path.join(out, "netlify.toml"), "w").write('[build]\n  publish = "."\n\n[[redirects]]\n  from = "/*"\n  to = "/404.html"\n  status = 404\n')
    print(key, "pages:", len(urls), "lists", len(lists), "gifts", len(gifts), "articles", len(arts))

if __name__ == "__main__":
    for k in (sys.argv[1:] or ["christmas", "newyear"]): build(k)
