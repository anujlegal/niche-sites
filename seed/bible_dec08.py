# Renders the 8 Dec 2026 biblereadingplan pages (Proverbs in 31 days, Romans in 16 days, peace verses).
# Reuses the renderer in bible_dec07.py: verse text, counts and minutes come from the
# public-domain KJV JSON (github.com/thiagobodruk/bible, en_kjv.json). Nothing is typed by hand.
# usage: python3 seed/bible_dec08.py /path/en_kjv.json file.md ...
import os, sys
exec(open(os.path.join(os.path.dirname(__file__), 'bible_dec07.py')).read().split("if __name__")[0])
for b in ('Proverbs', 'Romans'): print(b, stats(b))
for p in sys.argv[2:]: render(p)
