# Renders the 7 Dec 2026 biblereadingplan pages (hope verses, John in 21 days, Acts in 28 days).
# Verse text, verse counts and reading times come from the public-domain KJV JSON
# (github.com/thiagobodruk/bible, en_kjv.json). Nothing is typed by hand.
# usage: python3 seed/bible_dec07.py /path/en_kjv.json
import json, re, sys
B = json.load(open(sys.argv[1], encoding='utf-8-sig'))
NAMES = [b['name'] for b in B]
def clean(s): return re.sub(r'\s+([,.;:?!])', r'\1', re.sub(r'\s+', ' ', re.sub(r'[{}]', '', s))).strip()
def ch(book, c): return B[NAMES.index(book)]['chapters'][c-1]
def verse(book, c, v): return clean(ch(book, c)[v-1])
def words(book, c): return sum(len(clean(x).split()) for x in ch(book, c))
def mins(book, c): return max(1, round(words(book, c)/200))

def plan(book):
    n = len(B[NAMES.index(book)]['chapters'])
    t = '<table class="left plan"><tr><th></th><th>Day</th><th>Read</th><th>Verses</th><th>Minutes</th></tr>\n'
    for c in range(1, n+1):
        t += (f'<tr><td><input type="checkbox" aria-label="Day {c} done"></td><td>Day {c}</td>'
              f'<td>{book} {c}</td><td>{len(ch(book, c))}</td><td>{mins(book, c)}</td></tr>\n')
    return t + '</table>'

def stats(book):
    n = len(B[NAMES.index(book)]['chapters'])
    vs = sum(len(ch(book, c)) for c in range(1, n+1))
    w = sum(words(book, c) for c in range(1, n+1))
    m = [mins(book, c) for c in range(1, n+1)]
    return dict(chapters=n, verses=vs, words=w, total=round(w/200), lo=min(m), hi=max(m),
                longest=max(range(1, n+1), key=lambda c: words(book, c)))

def render(path):
    s = open(path).read()
    s = re.sub(r'\{\{PLAN:([^}]+)\}\}', lambda m: plan(m.group(1)), s)
    s = re.sub(r'\{\{V:([^|]+)\|(\d+)\|(\d+)\}\}', lambda m: verse(m.group(1), int(m.group(2)), int(m.group(3))), s)
    s = re.sub(r'\{\{S:([^|]+)\|(\w+)\}\}', lambda m: str(stats(m.group(1))[m.group(2)]), s)
    open(path, 'w').write(s)

if __name__ == '__main__':
    for b in ('John', 'Acts'): print(b, stats(b))
    if len(sys.argv) > 2:
        for p in sys.argv[2:]: render(p)
