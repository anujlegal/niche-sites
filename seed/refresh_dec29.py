import re, html, glob
R="/home/claude/niche-sites/sites/"
def edit(path, pairs):
    p=R+path; s=open(p).read()
    for a,b in pairs:
        assert s.count(a)==1, (path, a[:70], s.count(a))
        s=s.replace(a,b)
    assert "\u2014" not in s and "\u2013" not in s
    open(p,"w").write(s); print("ok",path)

# ---------- menuprices: Chick-fil-A ----------
edit("menuprices/content/chick-fil-a-menu-prices.md",[
('title: "Chick-fil-A Menu Prices 2026: Sandwiches, Nuggets and Breakfast"','title: "Chick-fil-A Menu Prices 2026: Sandwich, Nuggets, Meals and Hours"'),
('description: "Chick-fil-A menu prices in 2026: Chicken Sandwich, Spicy and Deluxe, nuggets, waffle fries, breakfast, Frosted Lemonade and milkshakes, with calories for the classics."',
 'description: "Chick-fil-A prices in 2026: Chicken Sandwich $5.79 to $8.79, 8 ct nuggets, meals, waffle fries, breakfast and shakes, plus New Year and Sunday hours."'),
('restaurant, an 8-count nuggets $5.95 to $8.85 and waffle fries $1.85 to $2.69. Chick-fil-A restaurants are closed on Sundays."',
 'restaurant, an 8-count nuggets $5.95 to $8.85, an 8-count meal about $11.65 and waffle fries $1.85 to $2.69 (menus compared in October 2026). Prices are set by each restaurant. Chick-fil-A is closed on Sundays but open on New Year\'s Day 2027, a Friday."'),
('  - q: "Is Chick-fil-A open on Sunday?"\n    a: "No. Chick-fil-A restaurants are closed every Sunday."',
 '  - q: "Is Chick-fil-A open on Sunday?"\n    a: "No. Chick-fil-A restaurants are closed every Sunday."\n  - q: "Is Chick-fil-A open on New Year\'s Day 2027?"\n    a: "Yes. Chick-fil-A says its US restaurants are open on New Year\'s Eve and New Year\'s Day unless the holiday is a Sunday, and January 1, 2027 is a Friday. Hours can be shorter, so check the app."\n  - q: "What is the cheapest thing at Chick-fil-A?"\n    a: "Among the items compared, a Chocolate Chunk Cookie ($1.89 to $2.15) and Waffle Potato Fries or Hash Browns ($1.85 to $2.69) cost least. The cheapest entree is a Chicken Biscuit at about $4.79 to $4.85 at breakfast."\n  - q: "Is Chick-fil-A more expensive than other chicken chains?"\n    a: "Usually. Its Chicken Sandwich range of about $5.79 to $8.79 is above Popeyes (about $4.99 to $6.23) and far above Church\'s $2.49 Classic Chicken Sandwich. See our chicken sandwich price comparison for nine chains."'),
('  - title: "Mashed: Is Chick-fil-A overpriced?"\n    url: "https://www.mashed.com/2132321/fast-food-chicken-chain-overpriced-chick-fil-a"\ndate: 2026-12-02',
 '  - title: "Mashed: Is Chick-fil-A overpriced?"\n    url: "https://www.mashed.com/2132321/fast-food-chicken-chain-overpriced-chick-fil-a"\n  - title: "Chick-fil-A: Are Chick-fil-A restaurants open on New Year\'s Day? (updated Oct 8, 2026)"\n    url: "https://www.chick-fil-a.com/customer-support/who-we-are/our-restaurants/are-chick-fil-a-restaurants-open-on-new-years-day"\ndate: 2026-12-02\nupdated: 2026-12-29'),
("Chick-fil-A restaurants set their own prices, and they vary a lot by city. The ranges below were compiled from several menus in October 2026.",
 "Chick-fil-A restaurants set their own prices, and they vary a lot by city. The ranges below were compiled from several menus in October 2026 and reviewed on December 29, 2026; Chick-fil-A does not publish a national price list, so start an order in the app for your restaurant's exact price."),
("Related: [Chick-fil-A vs Popeyes prices](/chick-fil-a-vs-popeyes-prices/),",
 "## How do Chick-fil-A prices compare?\n\nChick-fil-A sits at the top of the chicken sandwich price range. Our [fast food chicken sandwich prices](/fast-food-chicken-sandwich-prices/) table compares it with eight chains, and [fast food nugget prices](/fast-food-nugget-prices/) works out the cost per nugget, where Chick-fil-A's 8-count comes out at about 74 cents to $1.11 a piece.\n\nRelated: [Chick-fil-A vs Popeyes prices](/chick-fil-a-vs-popeyes-prices/), [Popeyes vs Church's prices](/popeyes-vs-churchs-prices/),"),
])

# ---------- sendwishes: Valentine's for husband ----------
existing=set()
for f in glob.glob(R+"sendwishes/content/*.md"):
    for m in re.findall(r'<div class="copy"><p>(.*?)</p>',open(f).read()): existing.add(html.unescape(m).strip().lower())
NEW=[
"After all these years, you're still my favourite person to come home to. Happy Valentine's Day.",
"We've been through a lot together, and I'd do every bit of it again with you.",
"Happy Valentine's Day to my husband, my teammate and my best decision.",
"You've loved me through every version of me. Thank you, and happy Valentine's Day.",
"Our love isn't flashy, it's steady and real, and that's my favourite kind.",
"Grey hairs, school runs and late-night chats: I'd choose this life with you every time.",
"Happy Valentine's Day to the man who still opens the jar and steals the last fry.",
"Years in, and you still make me laugh harder than anyone. That's love.",
"From the kids and me: we love you, Daddy. Happy Valentine's Day!",
"Happy Valentine's Day to the best husband and the best dad our family could ask for."]
for m in NEW: assert m.lower() not in existing, m
sec="## Valentine's messages for husband after many years\n\n"+"\n".join(f'<div class="copy"><p>{html.escape(m)}</p><button type="button">Copy</button></div>' for m in NEW[:8])+"\n\n## Valentine's messages for husband from the kids\n\n"+"\n".join(f'<div class="copy"><p>{html.escape(m)}</p><button type="button">Copy</button></div>' for m in NEW[8:])+"\n\n## When is Valentine's Day 2027?"
edit("sendwishes/content/valentines-day-messages-for-husband.md",[
("title: 'Valentine''s Day Messages for Husband: 42 Sweet and Funny Notes'","title: 'Valentine''s Day Messages for Husband 2027: 52 Romantic Notes'"),
("description: '42 Valentine''s Day messages for your husband: short card lines, romantic notes, funny messages, texts for when you''re apart and words for new husbands.'",
 "description: '52 Valentine''s Day messages for your husband for Feb 14, 2027: short card lines, romantic and funny notes, long-married messages and lines from the kids.'"),
("  a: 'Keep it short and warm: Happy Valentine''s Day. I miss you more than usual today and I can''t wait to see you. Add a photo of the two of you if you have one.'\ndate: '2026-12-21'",
 "  a: 'Keep it short and warm: Happy Valentine''s Day. I miss you more than usual today and I can''t wait to see you. Add a photo of the two of you if you have one.'\n- q: What do I write to my husband after many years of marriage?\n  a: Thank him for something the years have shown you, like how he shows up on hard days, and look ahead to the next chapter. A line such as After all these years, you're still my favourite person to come home to says a lot in a few words.\n- q: What can the kids write in a Valentine's card for dad?\n  a: Keep it short so they can write it themselves, for example We love you, Daddy, or a drawing with their name. Add your own line underneath for your husband.\ndate: '2026-12-21'\nupdated: '2026-12-29'"),
("## When is Valentine's Day 2027?",sec),
("Celebrating your wedding day too? See [anniversary wishes for husband](/anniversary-wishes-for-husband/).",
 "Celebrating your wedding day too? See [anniversary wishes for husband](/anniversary-wishes-for-husband/). Writing to the rest of the family? Try [Valentine's Day messages for mom](/valentines-day-messages-for-mom/) and [birthday wishes for dad](/birthday-wishes-for-dad/). Planning dinner at home? See [Valentine's Day dinner ideas](https://dinnerideas.click/valentines-day-dinner-ideas/) on our sister site."),
])

# ---------- dinnerideas: chicken alfredo ----------
edit("dinnerideas/content/chicken-alfredo.md",[
('title: "Easy Chicken Alfredo in 30 Minutes from Scratch"','title: "Easy Chicken Alfredo: Creamy Homemade Recipe in 30 Minutes"'),
('description: "Easy homemade chicken alfredo in 30 minutes: golden pan-seared chicken and fettuccine in a creamy garlic parmesan sauce, no jar needed. Serves 4."',
 'description: "Easy chicken alfredo from scratch in 30 minutes: seared chicken breast and fettuccine in a garlic parmesan cream sauce, plus milk swap, air fryer tip and storage."'),
('date: 2026-12-05','date: 2026-12-05\nupdated: 2026-12-29'),
('  - title: "FoodSafety.gov: Safe minimum internal temperatures chart (checked Dec 2026)"\n    url: "https://www.foodsafety.gov/food-safety-charts/safe-minimum-internal-temperatures"\nfaq:',
 '  - title: "FoodSafety.gov: Safe minimum internal temperatures chart (checked Dec 2026)"\n    url: "https://www.foodsafety.gov/food-safety-charts/safe-minimum-internal-temperatures"\n  - title: "FoodSafety.gov: Cold food storage chart (checked Dec 2026)"\n    url: "https://www.foodsafety.gov/food-safety-charts/cold-food-storage-charts"\n  - title: "USDA FSIS: Leftovers and food safety (checked Dec 2026)"\n    url: "https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/food-safety-basics/leftovers-and-food-safety"\nfaq:'),
('    a: "Steamed broccoli is the classic. Peas, spinach and sauteed mushrooms can be stirred straight into the sauce."',
 '    a: "Steamed broccoli is the classic. Peas, spinach and sauteed mushrooms can be stirred straight into the sauce."\n  - q: "Can I use chicken thighs or leftover chicken?"\n    a: "Yes. Boneless thighs need about 6 to 7 minutes per side to reach 165°F (74°C). Cooked leftover chicken or turkey can go straight into the finished sauce to warm through."\n  - q: "Can I freeze chicken alfredo?"\n    a: "Cream sauces can split when frozen and thawed, so it is best eaten fresh or within 3 to 4 days from the fridge. If you do freeze it, reheat slowly with milk and stir well."'),
("Try the [one-pot creamy tomato pasta](/one-pot-creamy-tomato-pasta/) or [honey garlic chicken](/honey-garlic-chicken/).",
 "Try the [one-pot creamy tomato pasta](/one-pot-creamy-tomato-pasta/), [baked ziti](/baked-ziti/), [honey garlic chicken breast](/honey-garlic-chicken-breast/) or [garlic butter chicken bites](/garlic-butter-chicken-bites/)."),
])
