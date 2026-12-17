#!/usr/bin/env python3
"""Fetch a restaurant logo for the menuprices homepage picker.

Usage: python3 seed/fetch_logo.py <brand-key> <brand-domain> [commons-file.svg]
  brand-key = page slug without "-menu-prices" (e.g. five-guys)
Saves sites/menuprices/static/logos/<brand-key>.webp (fitted into 192x112, transparent).
Tries the Wikimedia Commons file first (if given), then the brand site's icon via
Google and DuckDuckGo icon services, and keeps the largest result.
If nothing is found, the homepage shows a monogram tile automatically.
"""
import io, sys, subprocess, os
from PIL import Image

key, domain = sys.argv[1], sys.argv[2]
commons = sys.argv[3] if len(sys.argv) > 3 else None
UA = 'NicheSitesLogoFetch/1.0 (https://menuprices.click; anuj@legaldesire.com)'
urls = []
if commons:
    urls.append(f'https://commons.wikimedia.org/wiki/Special:FilePath/{commons}?width=256')
urls += [f'https://www.google.com/s2/favicons?domain={domain}&sz=256',
         f'https://icon.horse/icon/{domain}',
         f'https://icons.duckduckgo.com/ip3/{domain}.ico']
best = None
for u in urls:
    data = subprocess.run(['curl', '-s', '-L', '-m', '15', '-A', UA, u], capture_output=True).stdout
    try:
        im = Image.open(io.BytesIO(data)).convert('RGBA')
    except Exception:
        continue
    if commons and u.startswith('https://commons') :
        best = im; break
    if best is None or im.size[0] > best.size[0]:
        best = im
if best is None or best.size[0] < 40:
    sys.exit(f'{key}: no usable logo found (homepage will show a monogram)')
bb = best.getbbox()
if bb: best = best.crop(bb)
r = min(192 / best.size[0], 112 / best.size[1])
best = best.resize((max(1, round(best.size[0] * r)), max(1, round(best.size[1] * r))), Image.LANCZOS)
out = os.path.join(os.path.dirname(__file__), '..', 'sites', 'menuprices', 'static', 'logos', key + '.webp')
best.save(out, 'WEBP', quality=88)
print(f'{key}: saved {out} {best.size}')
