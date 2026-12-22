# Daily content playbook (niche .click sites)

## Retired and paused sites (read first)

Since 20 Dec 2026 daily work covers only three sites: menuprices.click, sendwishes.click and dinnerideas.click.

- **govguide.click is retired.** Its 36 articles moved to legaldesire.com (category Government Guides) and govguide.click 301-redirects every URL there from a redirect-only deploy. NEVER run `node build.js govguide` or `node build.js all`, never deploy govguide, never add or edit its content, or the redirects will be lost. See `sites/govguide/RETIRED.md`.
- **Paused:** schoolholidays, biblereadingplan, dailyanswers, everycalculator, freephotoeditor. Leave them live as they are: no new pages, no edits, no deploys. Build only the site you deploy (`node build.js <slug>`), never `all`.
- The backlogs for these six sites below are kept for reference only.

This repo builds 9 static sites with `node build.js <slug|all>` and deploys each to Netlify.
Every scheduled run follows this file exactly. Read it to the end before writing anything.

## 0. Setup (each fresh session)

1. Attach the repo with push access (`add_repo` owner `anujlegal`, repo `niche-sites`, access `push`), clone it to `/home/claude/niche-sites`, `cd` there, run `npm ci`.
2. Git identity for commits: `-c user.name="Anuj Kumar" -c user.email="anuj@legaldesire.com"`.
3. `proxies.txt` is not in git. Create it fresh (see Deploy).

## 1. What to publish

Publish **3 new pages per site** for the sites your run is assigned. Before choosing a topic:
- list `sites/<slug>/content/` so you never repeat a slug or near-duplicate an existing page;
- take topics from the backlog below, top first, skipping ones already published;
- seasonal topics jump the queue when they are 2 to 8 weeks away (Christmas, New Year, Easter, Ramadan, back to school, tax season, Thanksgiving).
If a backlog runs low, add 10 fresh topics to it in this file (people's real search phrasing).

## 2. Writing rules (SEO + AEO)

- English for a US/UK/UAE audience. Plain, human sentences. **No em-dashes anywhere** (use commas, colons, "to"). No filler intros, no "In today's world", no "delve", no hype.
- **Never invent facts, prices, dates, laws or statistics.** Research every factual page with WebSearch/WebFetch from primary sources (official sites, government pages, the brand's own menu or press release). Put every source in `sources:` with a clear title and date. If you cannot verify something, leave it out or say it varies.
- Prices: give the store/city/source and the month checked. Ranges are fine; guesses are not.
- Title: the main keyword first, then a benefit, under ~65 characters where possible (e.g. `Five Guys Menu Prices 2026: Burgers, Fries and Shakes`).
- `description`: 140 to 160 characters, contains the keyword, says what the reader gets.
- `answer:` 40 to 70 words that fully answer the main query on its own (this feeds the "In short" box and AI answers). Lead with the number or fact.
- Body: short intro (1 to 2 sentences), then H2s phrased the way people search ("How much is a Baconator?", "What time does breakfast end?"). Use tables for prices, dates and comparisons. 600 to 1,400 words for articles; recipes and wishes can be shorter if complete.
- `faq:` 3 to 5 real questions with direct 1 to 3 sentence answers that don't just repeat the body word for word.
- 2 to 4 internal links to related pages on the same site (`[text](/slug/)`).
- `listTitle`: short card label (brand name for menuprices, e.g. `Five Guys`).
- `category`: reuse an existing category of that site (see section 5). New category only if nothing fits.
- `date:` today's date (YYYY-MM-DD). When updating an old page add `updated:`.

Front matter template:

```yaml
---
image: "/images/<slug>.webp"
imageAlt: "<what the photo shows, with the keyword, no brand logos claimed>"
imageW: 1200
imageH: 675
title: "..."
listTitle: "..."
description: "..."
category: "..."
answer: "..."
faq:
  - q: "..."
    a: "..."
sources:
  - title: "Publisher: page title (Mon YYYY)"
    url: "https://..."
date: YYYY-MM-DD
---
```

Tool pages (everycalculator, freephotoeditor, dailyanswers helper) add `type: tool` and `appCategory`, and their body starts with the working tool (`<div class="tool">` plus inline `<script>`, no external libraries), then the explanation. Copy the structure of `sites/everycalculator/content/tip-calculator.md`. Test the maths in Node before publishing. Tool pages don't need images.

## 3. Images

- Every non-tool page gets one photo. Use Higgsfield `generate_image` with model **`z_image`** (the cheapest model, 0.15 credits). Never use another model. Use `generate_image_batch` (max 12 per batch) for the run's images, then `jobs_wait`.
- Prompt: realistic editorial photo of the subject, natural light, **no logos, no brand packaging, no readable text, no real people's faces as the focus**.
- Download, convert to WebP (quality 78, max width 1200) with Pillow, save to `sites/<slug>/static/images/<page-slug>.webp`, set `imageW`/`imageH` to the real size.
- Filename = page slug (keyword-named). Alt text = what is shown + keyword.

## 4. Build, check, deploy, push

1. `node build.js <slug>` must finish with no errors. Open `dist/<slug>/<page>/index.html` and check: answer box, FAQ, sources, image, no `—` characters (`grep -c "—"` on the new .md files must be 0).
2. Deploy: call the Netlify tool `netlify-deploy-services-updater` with operation `deploy-site` and the siteId from `sites.json`. Copy the `--proxy-path` URL from its answer into `proxies.txt` as `<slug> <url>`, then run `./d.sh <slug>` (timeout 6 min). Proxy URLs expire quickly: get a fresh one right before each deploy. A 401 means expired, fetch a new one.
3. Verify live: `curl -s https://<domain>/<page>/` returns 200 and contains the title; `curl -s https://<domain>/sitemap.xml` lists the new URLs.
4. Commit only `sites/`, `seed/`, `build.js`, `PLAYBOOK.md`, `LOG.md`, then `git -c push.negotiate=true push origin main`. End the commit message with:
   `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`
5. Append to `LOG.md`: date, site, the 3 URLs, and anything skipped and why.
6. Google: every site is verified in Search Console and has `sitemap.xml` submitted, so Google picks up new URLs from the sitemap by itself. Don't try to log into Google.

## 5. Sites, categories and backlogs

### menuprices.click (US fast food menus)
Categories: Burger chains, Chicken chains, Seafood chains (added 19 Dec 2026), Pizza chains, Mexican chains, Coffee and donuts, Sandwich chains. Slug pattern `<brand>-menu-prices`. `listTitle` = brand name exactly as the brand writes it. New brand pages appear automatically in the Menus row and the A to Z page; to place a big brand early in the row add its slug to `brandNav` in `site.json`.

**Logo for every new brand (required).** The homepage "Pick a restaurant" grid is built from every brand page, so a new menu page shows up there by itself, but its logo must be added in the same run: `python3 seed/fetch_logo.py <brand-key> <brand-domain> [Commons_File_logo.svg]` (brand-key = page slug without `-menu-prices`). It saves `sites/menuprices/static/logos/<brand-key>.webp`. Try the brand's Wikimedia Commons logo file first (e.g. `Subway_2016_logo.svg`), as favicons are often tiny. Open the saved file and check it is the brand's real, current logo and sharp; if no good logo is found the grid shows a monogram tile, which is fine, but note it in `LOG.md`. Commit the logo with the page.
Backlog: Five Guys, Whataburger, Arby's, Panda Express, Sonic, Jack in the Box, Culver's (done 22 Dec 2026, Sauk City WI prices from culvers.com via MenuXP), Dairy Queen, Wingstop, Papa John's, Little Caesars, Jersey Mike's, Jimmy John's, Panera Bread, Shake Shack, Carl's Jr., Hardee's (done), Zaxby's, Bojangles (done 22 Dec 2026) and El Pollo Loco (all three skipped 16 Dec 2026: brand releases and news give no current item prices, retry when they announce priced deals), Del Taco (done), Qdoba (searched 18 Dec 2026: only DoorDash starting prices for build-your-own items in four cities), Krispy Kreme (done), Tim Hortons (searched 18 Dec 2026: the 1, 2, 3 Menu release of 8 Jan 2026 and six featured DoorDash prices in Columbus OH), Dutch Bros (done), White Castle (done), Checkers (done), Firehouse Subs (done), Steak 'n Shake (done), Cava (done). Next (added 18 Dec 2026): Church's Texas Chicken (done 22 Dec 2026 as churchs-texas-chicken-menu-prices; searched 19 Dec 2026: the DoorDash general menu looks Canadian, with poutine and 500 mL bottles, and US stores showed only a few featured prices), Captain D's, Long John Silver's (done), Freddy's (done, combo prices only), Portillo's (done), Marco's Pizza (done 20 Dec 2026, DoorDash featured pizza prices in five cities plus 2026 deals; no Commons logo, monogram tile), Papa Murphy's (done), Auntie Anne's, Cinnabon, Sweetgreen (done; filed under Sandwich chains like Cava). Then comparison pages: "Fast food breakfast hours", "Cheapest fast food value meals" (done 21 Dec 2026 as cheapest-fast-food-value-menus), "Fast food kids meal prices". New chains searched 21 Dec 2026 with no chain-sourced prices: Zaxby's (zaxbys.com PDF has calories only), Culver's, Crumbl. Since 21 Dec 2026 menuprices also has the category "Deals and comparisons" (in the nav as Deals): fast-food-deals-this-week (refresh at least weekly: change the dates in the title, answer and intro, drop ended deals), cheapest-fast-food-value-menus, chick-fil-a-vs-popeyes-prices, dominos-vs-pizza-hut-prices. Fast food family meal prices done 22 Dec 2026 as fast-food-family-meal-prices. Source tip (22 Dec 2026): MenuXP chain pages labelled "Official prices" / "Prices from <chain>.com" are read from the chain's own ordering site (see menuxp.com/about); store pages labelled "Sample prices" are NOT store-specific, don't present them as a store's price. To fetch a MenuXP page, surface its URL with WebSearch (allowed_domains menuxp.com) first, or the fetch is refused. Zaxby's MenuXP page is an unchecked old listing, still skip. A Baconator price page was skipped 22 Dec 2026 as a near-duplicate of wendys-menu-prices (same 14-city data). Next comparison and item pages: McDonald's vs Burger King prices (done 23 Dec 2026 as burger-king-vs-mcdonalds-prices), Wendy's vs McDonald's prices (done 23 Dec 2026), KFC vs Popeyes prices (done 23 Dec 2026), Starbucks vs Dunkin prices (starbucks-menu-prices has only three sourced drink prices, so research Starbucks prices first), Taco Bell vs Chipotle prices (done 23 Dec 2026), Baconator price, Pizza Hut wings price, Starbucks drink sizes and prices, fast food kids meal prices, Chick-fil-A vs KFC prices, Subway vs Jersey Mike's prices. New chains checked 23 Dec 2026 on MenuXP and skipped: El Pollo Loco, Qdoba and Tim Hortons pages say "older listing we have not checked recently", with no store or date, so not usable. Pages in this category must NOT use a category containing "chains" or "donuts", or build.js puts them in the brand logo picker.

### dinnerideas.click (easy weeknight dinners)
Categories: 30-minute dinners, Air fryer, Sheet pan, Slow cooker, Vegetarian, Holiday dinners. Recipes need ingredients with amounts, numbered steps, times, servings, and a Recipe-friendly FAQ (storage, swaps, reheating).
Backlog: air fryer chicken breast, honey garlic chicken, beef stir fry, chicken alfredo, slow cooker chili, sheet pan sausage and vegetables, shrimp tacos, lemon pepper chicken, teriyaki salmon, black bean burgers, chicken fried rice, butter chicken, baked ziti, turkey meatballs (done), stuffed peppers (done), Christmas dinner ideas (seasonal), leftover turkey recipes. Next (added 8 Dec 2026): New Year's Eve dinner ideas (done), leftover ham recipes (done), chicken pot pie (done), New Year's Day dinner ideas (done), beef stroganoff (done), slow cooker pot roast (done), sheet pan gnocchi (done), chicken tortilla soup (done), air fryer pork chops (done), vegetable curry (done), Tuscan chicken. Next (added 18 Dec 2026): Valentine's Day dinner ideas (done), Super Bowl dinner ideas (done; Super Bowl LXI is 14 Feb 2027, the same day as Valentine's), Ramadan iftar dinner ideas (done 20 Dec 2026), Easter dinner ideas (seasonal), air fryer chicken drumsticks (done 21 Dec 2026), honey garlic shrimp (done 21 Dec 2026), air fryer chicken wings (done 22 Dec 2026), air fryer chicken tenders (done 22 Dec 2026), honey garlic salmon (done 23 Dec 2026), air fryer meatballs (done 23 Dec 2026), chicken parmesan, shepherd's pie, slow cooker pulled pork, air fryer meatballs, lentil soup, sheet pan chicken thighs and potatoes.

### sendwishes.click (wishes and messages)
Categories: Birthday wishes, Anniversary wishes, Holiday wishes Everyday messages (add Work messages, Sympathy when needed). Each page: 40+ original messages grouped by tone (short, funny, heartfelt, religious where fitting), with a copy-ready list. All original writing, never copied.
Backlog (seasonal first): Christmas wishes for family, Christmas wishes for friends, New Year wishes for family, Christmas messages for teachers, Christmas wishes for husband, Christmas wishes for wife, New Year wishes for coworkers, Christmas card messages for neighbours (done), happy New Year messages for boss (done), Christmas messages for coworkers and boss, New Year wishes for friends, happy holidays messages for clients, birthday wishes for dad, sister, brother, boss, husband; good morning messages (done); congratulations messages (done); retirement wishes (done); get well soon messages (done); thank you messages for teachers (done); Valentine's messages (done); thank you messages for Christmas gifts (done); sympathy messages (done 20 Dec 2026, new category Sympathy). Next (added 17 Dec 2026): Galentine's Day messages for friends (done), Ramadan Mubarak wishes 2027 (done), Eid Mubarak wishes (done), Mother's Day messages (done, UK 7 Mar and US 9 May 2027), Easter wishes (done, 28 Mar 2027), good night messages, birthday wishes for daughter (done 21 Dec 2026), Valentine's Day messages for husband (done 21 Dec 2026), Valentine's Day messages for wife (done 22 Dec 2026), Valentine's Day messages for boyfriend and girlfriend, Lunar New Year wishes (done 22 Dec 2026, 6 Feb 2027 from the Hong Kong Labour Department), birthday wishes for son (done 23 Dec 2026), Valentine's Day messages for boyfriend (done 23 Dec 2026; girlfriend version still to do), anniversary wishes for husband, farewell messages for a coworker.

### govguide.click (plain-English public service guides, US/UK/UAE)
Categories: US, UK, UAE. Only official sources (gov.uk, travel.state.gov, ssa.gov, dmv sites, u.ae, icp.gov.ae, rta.ae). State fees with the date checked.
Backlog: first US passport application, replace Social Security card, REAL ID requirements, renew UK driving licence, change address on UK driving licence, apply for UK provisional licence, UK passport fees, UAE residence visa renewal, check Emirates ID status, UAE driving licence renewal (Dubai done 7 Dec 2026; RTA fee table not verifiable, so no renewal fee amounts), apply for US ITIN, UK council tax bands, US passport fees (done 16 Dec 2026). Next: renew UK passport for a child (done 8 Dec 2026), UK child benefit claim (done 8 Dec 2026), apply for UK blue badge (done 15 Dec 2026), check UK MOT history (done 8 Dec 2026), US change of address with USPS (done 16 Dec 2026), apply for US Global Entry (done 15 Dec 2026), US replace lost passport (done 15 Dec 2026), Dubai Salik tag (skipped 17 Dec 2026: salik.ae pages could not be fetched and u.ae shows only a flat AED 4 toll), UAE golden visa eligibility (done 16 Dec 2026), Abu Dhabi driving licence renewal. Next (added 16 Dec 2026): renew US passport by mail (DS-82) (done 17 Dec 2026), US child passport under 16 (done 17 Dec 2026), TSA PreCheck (renewal page done 18 Dec 2026 as renew-tsa-precheck; new-enrollment fees not verified because tsa.gov/precheck could not be fetched), get a certified US birth certificate (done 19 Dec 2026; no state fees given because the CDC state pages are old and fees vary), UK driving licence replacement (done 17 Dec 2026), UK State Pension age and forecast (forecast page done 18 Dec 2026; the GOV.UK age checker is a calculator, so no age rise dates were verified),  UK free childcare hours (done 19 Dec 2026, England only), register to vote in the UK (done 18 Dec 2026), register to vote in the US (done 19 Dec 2026; vote.gov and EAC disagree on whether Wisconsin takes the national mail form, the page says so), UAE visit visa extension (Dubai GDRFA version done 20 Dec 2026 as extend-uae-visit-visa-dubai; ICP route for other emirates not checked). Next (added 20 Dec 2026): UK Self Assessment deadline (done 20 Dec 2026), IRS IP PIN (done 20 Dec 2026; IRS online tool offline until mid-January 2027, recheck then), register for UK Self Assessment and get a UTR, pay a UK Self Assessment bill, IRS Free File 2027 (when the IRS opens it in January), check US tax refund status (Where's My Refund), get an IRS tax transcript, apply for a UK National Insurance number, apply for a UK Disclosure and Barring Service (DBS) check, UAE family visa sponsorship (Dubai), renew a US green card (Form I-90), apply for UK Pension Credit.

### schoolholidays.click (term dates and public holidays)
Categories: US, UK, UAE (add India, Canada, Australia when used). Dates only from official calendars, with the source.
Backlog: UAE school holidays 2026-27, Ramadan 2027 dates, Eid al-Fitr 2027, Easter 2027 dates, UK school term dates 2026-27 (London boroughs then big councils one by one; Kent, Surrey, Swindon, Essex, Hertfordshire, Lancashire, Leeds, Nottinghamshire, Norfolk, Manchester, Cambridgeshire, Stockport and Somerset done; Warwickshire, Oxfordshire and Devon done 18 Dec 2026; Salford, Gloucestershire and West Sussex done 19 Dec 2026; Derbyshire, Suffolk and Bristol done 20 Dec 2026 (Derbyshire dates read from the shaded PDF calendar; Suffolk 2027-28 PDF has weekday errors, so not used); next Wiltshire (2026-27 PDF at wiltshire.gov.uk/media/15697 returned 403 and fetch blocked 20 Dec 2026; the cabinet decision CES-04-25 confirms Option 1 ending Fri 23 Jul 2027 but lists no dates), then Hampshire (hants.gov.uk page shows no October 2026 half term, checked again 16 Dec 2026); Birmingham page could not be fetched 6 and 15 Dec 2026), February half term 2027 (done 15 Dec 2026), NYC public school calendar 2026-27, India public holidays 2027, Canada statutory holidays 2027 (done 16 Dec 2026), Australia public holidays 2027, US federal holidays 2028.

### biblereadingplan.click (Bible reading plans)
Categories: Reading plan, Guides. Quote only public-domain translations (KJV, WEB) and name them.
Backlog: Advent reading plan, Christmas Bible verses (KJV), chronological Bible reading plan (done 16 Dec 2026), New Testament in 90 days, Psalms and Proverbs in a month, Gospels in 30 days, Lent reading plan 2027, how long it takes to read the Bible, how many books are in the Bible, Bible verses for New Year. Next (added 7 Dec 2026): Bible verses about hope (done), Gospel of John in 21 days (done), Acts in 28 days (done), Romans reading plan (done), Proverbs in 31 days (done), Bible verses about peace (KJV) (done), Bible verses about strength (KJV) (done), Paul's letters in 30 days (done), Genesis reading plan (done), Easter Bible reading plan 2027 (done), Bible verses for Valentine's Day (KJV) (done). Next (added 16 Dec 2026): Bible verses about faith (KJV) (done), Bible verses for anxiety and worry (KJV) (done), Psalms in 30 days (done), Gospel of Mark in 16 days (done), Gospel of Luke in 24 days (done), Isaiah reading plan (done 19 Dec 2026, 33 days), Bible reading plan for beginners (done), Bible verses for Mother's Day (KJV), Bible verses about healing (KJV) (done), Old Testament in a year (done 19 Dec 2026, dated 2027). Next (added 19 Dec 2026): Bible verses about love (KJV) (done 20 Dec 2026), Bible verses about forgiveness (KJV) (done 20 Dec 2026), Bible verses about grief and comfort (KJV) (done 20 Dec 2026), Bible verses for Easter (KJV), Jeremiah reading plan, Minor Prophets in 30 days, Wisdom books reading plan (Job to Song of Solomon), 1 and 2 Samuel reading plan, Hebrews reading plan, Sermon on the Mount reading plan.

### dailyanswers.click (word game help, tool site)
Categories: Word lists, Guides, Tools. Generate every word list from a real dictionary (install an npm word list package such as `an-array-of-english-words` and filter it in code), never type words from memory. Keep lists of common words first.
Backlog: 5-letter words ending in each common letter (E, Y, T, H, K, L, R, S: all done), 5-letter words with no vowels except Y (done), 5-letter words with double letters (done), 4-letter words starting with each letter (A to P and R done; next S, T, W; letters with under 40 common words also get a rarer-words section; use seed/words_double_and_four.mjs), 6-letter words starting with A to Z, Wordle hard mode tips, best second words in Wordle.

### everycalculator.click (calculator tools)
Categories: Money, Everyday, Work. Backlog: BMI calculator, compound interest, mortgage payment, discount, sales tax, UAE VAT 5% calculator, date difference, time duration, GPA, fuel cost (done), savings goal (done), overtime pay (done), salary after tax (UK) (done 16 Dec 2026; update the rates when the 2027-28 GOV.UK tables apply on 6 April 2027), inflation calculator (needs official CPI data). Next (added 15 Dec 2026): margin and markup (done), take-home pay split (50/30/20 budget) (done), credit card payoff (done), unit price comparison (done), calories burned walking (done), pregnancy due date (done), days until a date countdown (done), concrete volume (done), paint coverage (done), electricity cost of an appliance (done, uses the EIA US average residential price for Sep 2026: update the default when a newer month is out). Next (added 17 Dec 2026): steps to miles (done), percentage change (skipped 19 Dec 2026: already covered by percentage-calculator), average (mean, median, mode) (done), time card and work hours (done), square footage (done), tile and flooring, read time and words per minute, cooking unit converter, simple interest, rent affordability. Each tool has the formula explained and worked examples. Never write a literal table tag inside a tool's inline script: build.js wraps every table tag in a div and breaks the script, so split the string ("<tab"+"le>").

### freephotoeditor.click (browser photo tools)
Categories: Tools, Guides. Tools run fully in the browser with canvas, nothing uploaded. Backlog: PNG to JPG converter, WebP to JPG converter, image to PDF, add text to photo, add border, round corners, passport photo size guide (US/UK/UAE), passport photo maker, add watermark, best image sizes for social media 2026 (skipped 6 Dec 2026: official platform help pages could not be fetched, retry), how to make a photo smaller for email (skipped 6 Dec 2026: near-duplicate of reduce-photo-file-size-guide; expand that page instead), blur part of an image (done), pixelate faces or number plates (done), JPG to PNG converter (done), HEIC to JPG guide (done), collage maker (2 to 4 photos) (done), meme generator (done), image colour picker (done), flip text mirror image (done), change image DPI for print (done), signature photo to transparent PNG (done). Next (added 16 Dec 2026): circle crop for profile pictures (done), black and white photo converter (done), change background colour of a transparent PNG (done), split image into a grid for Instagram (done 18 Dec 2026; no Instagram crop ratio claims because the Sprout Social guide could not be fetched), SVG to PNG converter (done), sharpen a photo (done), brightness and contrast editor (skipped 19 Dec 2026: photo-filters already has these sliders), remove photo location data (EXIF) (done as remove-exif-data), make a photo exactly 100 KB or 50 KB (done as compress-image-to-100kb), straighten a tilted photo, add a caption below a photo, photo to sketch, combine two photos side by side, invert image colours, how to scan a document with your phone (guide).

## 6. Report

At the end, send the user one short message: sites updated, the new page titles with URLs, credits used for images, and anything that failed. No em-dashes.
