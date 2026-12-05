# Builds tables and KJV quotes for three biblereadingplan pages (6 Dec 2026):
# how-many-books-in-the-bible, how-long-does-it-take-to-read-the-bible, lent-reading-plan-2027.
# All counts, word totals and verse text come from the public-domain KJV JSON
# (github.com/thiagobodruk/bible, en_kjv.json). Nothing is typed by hand.
# usage: python3 seed/bible_guides_dec06.py /path/en_kjv.json  (renders placeholders in the 3 .md files)
import json, re, sys, datetime as dt
B = json.load(open(sys.argv[1], encoding='utf-8-sig'))
NAMES = [b['name'] for b in B]
clean = lambda s: re.sub(r'\s+', ' ', re.sub(r'[{}]', '', s)).strip()
bk = lambda n: B[NAMES.index(n)]
def verse(n, c, v): return clean(bk(n)['chapters'][c-1][v-1])
def chw(n, c): return sum(len(clean(x).split()) for x in bk(n)['chapters'][c-1])
def bw(b): return sum(len(clean(v).split()) for c in b['chapters'] for v in c)
OT, NT = B[:39], B[39:]
def stats(g): return dict(books=len(g), ch=sum(len(b['chapters']) for b in g), vs=sum(len(c) for b in g for c in b['chapters']), w=sum(bw(b) for b in g))
S = {'all': stats(B), 'ot': stats(OT), 'nt': stats(NT)}
f = lambda n: f"{n:,}"

def counts_table():
    t = "| | Books | Chapters | Verses | Words (KJV) |\n| --- | --- | --- | --- | --- |\n"
    for k, lab in (('ot', 'Old Testament'), ('nt', 'New Testament'), ('all', 'Whole Bible')):
        s = S[k]; t += f"| {lab} | {s['books']} | {f(s['ch'])} | {f(s['vs'])} | {f(s['w'])} |\n"
    return t

def extremes_table():
    r = sorted(B, key=bw)
    t = "| Longest books (words) | Shortest books (words) |\n| --- | --- |\n"
    for a, b in zip(reversed(r[-5:]), r[:5]):
        t += f"| {a['name']}: {f(bw(a))} | {b['name']}: {f(bw(b))} |\n"
    return t

def hm(mins):
    h, m = divmod(round(mins), 60); return f"{h} h {m} min" if h else f"{m} min"

def time_table():
    t = "| Section | Words | At 200 wpm | At 250 wpm | At 300 wpm |\n| --- | --- | --- | --- | --- |\n"
    for k, lab in (('all', 'Whole Bible'), ('ot', 'Old Testament'), ('nt', 'New Testament')):
        w = S[k]['w']; t += f"| {lab} | {f(w)} | {hm(w/200)} | {hm(w/250)} | {hm(w/300)} |\n"
    for n in ('Psalms', 'Genesis', 'Matthew', 'John', 'Romans'):
        w = bw(bk(n)); t += f"| {n} | {f(w)} | {hm(w/200)} | {hm(w/250)} | {hm(w/300)} |\n"
    return t

def pace_table():
    w = S['all']['w']; t = "| Daily reading time | Days to finish (at 225 wpm) | About |\n| --- | --- | --- |\n"
    for m in (10, 15, 20, 30, 45, 60):
        d = -(-w // (225*m)); t += f"| {m} minutes | {d} days | {round(d/30.4,1)} months |\n"
    return t

def lent_rows():
    sundays = {dt.date(2027,2,14): [('Psalms',32)], dt.date(2027,2,21): [('Psalms',103)], dt.date(2027,2,28): [('Psalms',23)],
               dt.date(2027,3,7): [('Psalms',130)], dt.date(2027,3,14): [('Psalms',139)], dt.date(2027,3,21): [('Psalms',118)]}
    seq = [('Luke', c) for c in range(1, 25)] + [('John', c) for c in range(1, 14)]
    rows = [(dt.date(2027,2,10), 'Ash Wednesday', [('Psalms',51), ('Joel',2)])]
    d = dt.date(2027,2,11); i = 0
    while d <= dt.date(2027,3,25):
        if d in sundays: rows.append((d, 'Palm Sunday' if d == dt.date(2027,3,21) else 'Sunday', sundays[d]))
        else: rows.append((d, 'Maundy Thursday' if d == dt.date(2027,3,25) else '', [seq[i]])); i += 1
        d += dt.timedelta(days=1)
    assert i == len(seq), i
    rows += [(dt.date(2027,3,26), 'Good Friday', [('John',18), ('John',19)]), (dt.date(2027,3,27), 'Holy Saturday', [('Isaiah',53)]),
             (dt.date(2027,3,28), 'Easter Sunday', [('John',20)])]
    return rows

def lent_table():
    t = '<table class="left plan"><tr><th></th><th>Date</th><th>Read</th><th>Minutes</th></tr>\n'
    for d, note, chs in lent_rows():
        lab = '; '.join(f"{n} {c}" for n, c in chs)
        if len(chs) == 2 and chs[0][0] == chs[1][0]: lab = f"{chs[0][0]} {chs[0][1]}–{chs[1][1]}"
        mins = max(1, round(sum(chw(n, c) for n, c in chs) / 200))
        day = d.strftime('%a %-d %b') + (f" ({note})" if note else '')
        t += f'<tr><td><input type="checkbox" aria-label="{d.isoformat()} done"></td><td>{day}</td><td>{lab}</td><td>{mins}</td></tr>\n'
    return t + '</table>'

VALS = {}
def val(k):
    if k == 'LENT_DAYS': return str(len(lent_rows()))
    if k == 'LENT_MIN': return hm(sum(sum(chw(n, c) for n, c in chs) for _, _, chs in lent_rows()) / 200)
    if k.startswith('S_'):
        _, sec, fld = k.split('_'); return f(S[sec][fld])
    if k.startswith('H_'):
        _, sec, wpm = k.split('_'); return hm(S[sec]['w'] / int(wpm))
    raise KeyError(k)
T = {'COUNTS': counts_table, 'EXTREMES': extremes_table, 'TIME': time_table, 'PACE': pace_table, 'LENT': lent_table}

def render(path):
    s = open(path).read()
    s = re.sub(r'\{\{TABLE:(\w+)\}\}', lambda m: T[m.group(1)](), s)
    s = re.sub(r'\{\{V:([^|]+)\|(\d+)\|(\d+)\}\}', lambda m: verse(m.group(1), int(m.group(2)), int(m.group(3))), s)
    s = re.sub(r'\{\{N:(\w+)\}\}', lambda m: val(m.group(1)), s)
    open(path, 'w').write(s)

if __name__ == '__main__':
    import os
    base = os.path.join(os.path.dirname(__file__), '..', 'sites', 'biblereadingplan', 'content')
    for p in ('how-many-books-in-the-bible', 'how-long-does-it-take-to-read-the-bible', 'lent-reading-plan-2027'):
        render(os.path.join(base, p + '.md'))
