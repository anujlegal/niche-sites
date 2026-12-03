# Holiday sites (thechristmas.click, happynewyear.click, thethanksgiving.click)

Python static generator. `python3 build.py christmas newyear` writes `dist/<key>/`.

- Content: `content/<key>-lists.json` (wish pages), `-articles.json` (guides), `-gifts.json` (Amazon gift guides, tag flj0a-20).
- `static/<key>/` holds favicons, og.png, the web manifest and the live robots.txt.
- Netlify site IDs: christmas 362ce498-1061-4900-8fba-e6a55f23078a, newyear 306f29ce-01af-428c-9533-452ff7a5268f, thanksgiving 680c14fc-b67f-475c-946a-fc9c8b4e86a6 (Thanksgiving is paused: do not change or deploy it).
- Deploy: get a proxy path from the Netlify connector (deploy-site), then inside `dist/<key>/` run `npx -y @netlify/mcp@latest --site-id <id> --proxy-path "<url>"`.
- Search Console for these three sites is under Google account /u/3/ in Chrome (not /u/1/).

## Content rules

- List pages need `section, nav, title, meta, h1, intro, groups[{heading, items}], faqs`, plus an optional `how {h2, html}` section.
- The number in a title must equal the real number of items on the page.
- No em dashes. Original writing only.
- Never invent dates, laws, times or Bible text (quote the KJV only, with references).
- New gift guides only with ASINs checked live on amazon.com.
- Every new page needs 3 to 5 FAQs and 2 to 4 internal links to existing pages.
