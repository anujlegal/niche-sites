# Holiday sites content spec

Three sites: thechristmas.click (christmas), happynewyear.click (newyear), thethanksgiving.click (thanksgiving).
Audience: global English, US-first (US spelling). Owner wants maximum search traffic.

## Writing rules (strict)
- NEVER use em dashes or en dashes (no "—" or "–" anywhere). Use commas, full stops, colons or brackets.
- Human, warm, specific writing. Vary sentence length. No AI-slop phrases: "delve", "tapestry", "in today's fast-paced world", "whether you're... or...", "look no further", "elevate", "unleash", "magical journey", "embark", "testament to", "navigate the", "in conclusion".
- Wishes must be genuinely usable: mix short (one line), medium, and a few longer heartfelt ones. Specific details beat generic. No two wishes near-duplicates. Write original text (do not copy from other sites).
- Factual pages (history, dates, cooking temps) must be accurate. Verify with WebSearch where unsure. No invented statistics or quotes.
- Quotes pages: only real quotes with correct attribution (well-documented, short). If unsure of attribution, leave it out.
- No song lyrics except public domain (pre-1929, e.g. Auld Lang Syne by Burns 1788, Jingle Bells 1857).
- Do NOT mention prices or "under $X" (Amazon policy). Do NOT write any affiliate disclosure text in content (footer handles it).
- Every page gets 3 to 5 FAQs written as real questions people type into Google/ChatGPT, with direct 1 to 3 sentence answers (AEO). Answer first, then context.
- intro: 2 short paragraphs (HTML <p> tags), first sentence directly answers the search intent.

## Output: one JSON file per agent, valid JSON (UTF-8), written with Python json.dump to be safe.

### A) lists file: content/<site>-lists.json
{
  "lists": {
    "<slug>": {
      "section": "wishes" | "messages" | "captions" | "quotes" | "jokes" | "prayers" | "toasts" | "ideas",
      "title": "SEO title, <= 60 chars, include year 2026 (or 2027 for new year) where natural",
      "meta": "meta description 140-158 chars",
      "h1": "on-page H1",
      "nav": "short label for menus, 1-3 words e.g. 'For Friends'",
      "intro": "<p>..</p><p>..</p>",
      "groups": [ {"heading": "Short wishes for friends", "items": ["...", "..."]} ],
      "tip": "<p>one short paragraph on how to personalise or use these</p>",
      "faqs": [ {"q": "...", "a": "..."} ]
    }
  },
  "trivia": [ {"q": "...", "options": ["a","b","c","d"], "answer": 0, "fact": "one sentence fun fact"} ],   // 30 questions, accurate
  "scramble": ["WORD", ...],   // 30 themed single words, 4-10 letters, uppercase
  "memory": ["emoji", ...]     // 8 themed emoji for a memory match game
}
Item counts: general hub page ("happy-...-wishes" / "merry-christmas-wishes"): 45 items in 4-5 groups. Other pages: 24 to 30 items in 3-4 groups.

### B) gifts file: content/<site>-gifts.json
{
  "gifts": {
    "<slug>": {
      "title": "...", "meta": "...", "h1": "...", "nav": "For Him",
      "intro": "<p>..</p><p>..</p>",
      "picks": [ {"name": "Exact Amazon product name as listed (brand + model)", "asin": "B0XXXXXXXX", "category": "Tech|Home|Kitchen|Beauty|Books|Experience|Fashion|Toys|Games|Wellness|Outdoors|Food", "why": "1-2 specific sentences on why it suits this person"} ],
      "buying_tip": "<p>short paragraph of gifting advice for this recipient</p>",
      "faqs": [ {"q": "...", "a": "..."} ]
    }
  }
}
- 8 picks per gift page. Use REAL Amazon.com products with REAL ASINs. Find them with WebSearch (e.g. query "amazon.com Yeti Rambler 20 oz tumbler"), and take the 10-character ASIN from an amazon.com/dp/ASIN or /gp/product/ASIN URL in the results. Prefer well-known, long-running, high-rating listings from established brands (less likely to disappear). Never invent an ASIN. If you cannot find a real ASIN for a product, pick a different product.
- A product may appear on at most 2 gift pages per site.
- Mix categories; avoid all-tech lists.

## Page lists per site are given in each agent's brief.
