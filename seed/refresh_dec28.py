import re, html
R="/home/claude/niche-sites/sites/"
def edit(path, pairs):
    p=R+path; s=open(p).read()
    for a,b in pairs:
        assert s.count(a)==1, (path, a[:70], s.count(a))
        s=s.replace(a,b)
    assert "\u2014" not in s and "\u2013" not in s
    open(p,"w").write(s); print("ok",path)

# ---------- menuprices: weekly deals ----------
edit("menuprices/content/fast-food-deals-this-week.md",[
("title: 'Fast Food Deals This Week: Dec 26 to Jan 1, 2027 (Updated)'","title: 'Fast Food Deals This Week: Dec 28 to Jan 3, 2027 (Updated)'"),
("description: 'Fast food deals this week (Dec 26, 2026 to Jan 1, 2027): Popeyes 12 for $12, Taco Bell $5 Luxe Box, Wendy''s $7.99 combo, KFC $10 buckets and more.'",
 "description: 'Fast food deals this week (Dec 28, 2026 to Jan 3, 2027): Wingstop 30 wings for $30, McDonald''s $5 meal, Popeyes 12 for $12, Taco Bell $5 box and more.'"),
("answer: The best fast food deals this week (Dec 26, 2026 to Jan 1, 2027) are Popeyes' 12 wings or tenders for $12 online, McDonald's $5 McChicken Meal Deal,",
 "answer: The best fast food deals this week (Dec 28, 2026 to Jan 3, 2027) are Wingstop's 30 wings for $30 on Dec 31 and Jan 3, Popeyes' 12 wings or tenders for $12 online, McDonald's $5 McChicken Meal Deal,"),
("Taco Bell's $5 Classic Luxe Box, KFC's weekday $10 Bucket of the Day and Pizza Hut's $7 Deal Lover's Menu. Hours may be shorter on January 1.",
 "Taco Bell's $5 Classic Luxe Box and KFC's weekday $10 Bucket of the Day. Hours may be shorter on January 1."),
("  a: Most big chains open on January 1, 2027, but each restaurant sets its own holiday hours and some open late or close early. Check your store's hours in the chain's app before you go.",
 "  a: Most big chains open on Friday, January 1, 2027. Chick-fil-A says its US restaurants are open on New Year's Eve and New Year's Day unless the holiday is a Sunday, and Wingstop keeps regular hours. Each restaurant sets its own hours, so check the chain's app."),
("  a: Church's Texas 3 pc Feast and Shake Shack's Sunday Chicken Shack offer were reported to end on December 27, and Pizza Hut's Triple Treat Box on December 28. Popeyes' free Monday wings for Rewards members run through January 4, 2027, and Wendy's $2 off Biggie Bag delivery through January 3.",
 "  a: Pizza Hut's Triple Treat Box was reported to end on December 28. Subway's and Panera's gift card bonuses end December 31, Wingstop's 30 wings for $30 and Wendy's $2 off Biggie Bag delivery end January 3, and Popeyes' free Monday wings for Rewards members run through January 4, 2027.\n- q: Do McDonald's free fries still work in 2027?\n  a: Yes. McDonald's deals page on December 27, 2026 showed the weekly free medium fries with a $1 purchase and the $2 breakfast sandwich for Rewards members extended to March 31, 2027."),
("- title: 'McDonald''s: McValue and app deals page (checked Dec 20, 2026)'","- title: 'McDonald''s: McValue and app deals page (checked Dec 27, 2026, via MenuXP)'"),
("- title: 'Timeless Dishes via NewsBreak: Church''s deals through Dec 27 (Dec 4, 2026)'\n  url: https://www.newsbreak.com/timeless-dishes-377396610/5047643488464-church-s-texas-chicken-sells-a-3-piece-feast-for-4-49-and-6-wings-for-5-99-through-dec-27\n",
 "- title: 'QSR Magazine: Wingstop 30 wings for $30 on Christmas Eve and New Year''s Eve (Dec 16, 2026)'\n  url: https://www.qsrmagazine.com/news/wingstop-to-offer-30-wings-for-30-on-christmas-eve-and-new-years-eve/\n- title: 'Chick-fil-A: Are Chick-fil-A restaurants open on New Year''s Day? (updated Oct 8, 2026)'\n  url: https://www.chick-fil-a.com/customer-support/who-we-are/our-restaurants/are-chick-fil-a-restaurants-open-on-new-years-day\n- title: 'MenuXP: McDonald''s value menu, deals page checked Dec 27, 2026'\n  url: https://www.menuxp.com/blog/mcdonalds-value-menu\n"),
("updated: '2026-12-26'","updated: '2026-12-28'"),
("These are the fast food deals running in the week of December 26, 2026 to January 1, 2027, refreshed on December 26. Some restaurants keep shorter hours on New Year's Eve and New Year's Day, so check your store's hours in its app.",
 "These are the fast food deals running in the week of December 28, 2026 to January 3, 2027, refreshed on December 28. Many restaurants keep shorter hours on New Year's Eve and New Year's Day: see [which fast food places are open on New Year's Day](/fast-food-open-new-years-day/)."),
("| KFC | $10 Bucket of the Day (different bucket each weekday) |",
 "| Wingstop | 30 classic or boneless wings, up to 3 flavors, Dec 31 and Jan 3 | $30 ($36 in AK and HI) | Reported by QSR, Dec 16 |\n| KFC | $10 Bucket of the Day (different bucket each weekday) |"),
("| Church's | Texas 3 pc Feast | $4.49 | Reported, last day Dec 27 |\n",""),
("| Shake Shack | Free Chicken Shack with a $10+ kiosk or app order, Sundays | Free | Reported, through Dec 27 |\n",""),
("| McDonald's | McChicken Meal Deal | $5 | Confirmed |","| McDonald's | McChicken Meal Deal | $5 | Confirmed Dec 27 |"),
("From McDonald's deals page, checked December 20, 2026:","From McDonald's deals page, checked December 27, 2026 (more on [McDonald's deals](/mcdonalds-deals/)):"),
("## KFC and Church's deals","## KFC deals"),
("- **Church's Texas Chicken (reported, through Dec 27):** Texas 3 pc Feast for $4.49, 6 wings from $5.99 and a 10 piece Family Meal from $19.99. Full menu: [Church's Texas Chicken menu prices](/churchs-texas-chicken-menu-prices/).\n",""),
("| Pizza Hut | Holiday Triple Treat Box: 2 medium 1-topping pizzas, 5 breadsticks, 10 cinnamon sticks | $21.99 | Reported through Dec 28 |\n",""),
("Which chain is cheaper? See [Domino's vs Pizza Hut prices](/dominos-vs-pizza-hut-prices/).",
 "Which chain is cheaper? See [Domino's vs Pizza Hut prices](/dominos-vs-pizza-hut-prices/) and [cheapest pizza deals](/cheapest-pizza-deals/)."),
("## Other deals this week (reported)\n",
 "## Wingstop deal (reported)\n\nWingstop's **30 wings for $30** runs every Thursday and Sunday through January 3, 2027, so the last two days are December 31 and January 3. Choose classic or boneless wings in up to three flavors at participating US stores, in store, for carryout or for delivery ordered on Wingstop.com or the app; it is $36 in Alaska and Hawaii. QSR Magazine also reported that Wingstop keeps regular hours on New Year's Eve and New Year's Day. Regular prices: [Wingstop menu prices](/wingstop-menu-prices/).\n\n## Other deals this week (reported)\n"),
])

# ---------- sendwishes: birthday wishes for mom ----------
NEW=[
"Happy birthday, Mom. You taught me how to cook, how to apologise and how to keep going. I use all three every week.",
"Mom, you have a gift for making everyone feel looked after. Today it's our turn to look after you. Happy birthday.",
"Happy birthday to the first person I call with good news and bad news. Thank you for always picking up.",
"I hope your birthday is slow, sunny and full of people who adore you, starting with me.",
"Happy birthday, Mom. May God bless you with health, peace and many more birthdays with all of us around you.",
"Mom, I pray this year brings you rest, joy and every good thing you have asked for others. Happy birthday.",
"Happy birthday from far away, Mom. I'm sending the biggest hug the post office will allow.",
"Even across the miles, you're the voice that makes everything feel fine. Happy birthday, Mom. I'll call tonight.",
"Happy birthday, Mom. I finally understand why you always said to take a jacket. You were right about almost everything.",
"To my mom on her birthday: you are still the coolest person I know, and I'm not just saying that because you might read this.",
]
p=R+"sendwishes/content/birthday-wishes-for-mom.md"; s=open(p).read()
have={html.unescape(m).strip().lower() for f in __import__("glob").glob(R+"sendwishes/content/*.md") for m in re.findall(r'<div class="copy"><p>(.*?)</p>',open(f).read())}
for m in NEW: assert m.lower() not in have, m
blk=lambda ms:"\n".join(f'<div class="copy"><p>{html.escape(m)}</p><button type="button">Copy</button></div>' for m in ms)
edit("sendwishes/content/birthday-wishes-for-mom.md",[
('title: "Birthday Wishes for Mom: 40 Heartfelt, Funny and Short Messages"','title: "Birthday Wishes for Mom: 50 Heartfelt, Short and Funny Messages"'),
('description: "40 birthday wishes for mom you can copy and send: heartfelt messages, short texts, funny lines and wishes from a son or daughter."',
 'description: "50 birthday wishes for mom to copy: heartfelt card messages, short texts, funny lines, blessings, long-distance wishes and notes from a son or daughter."'),
("date: 2026-12-01\n","date: 2026-12-01\nupdated: 2026-12-28\n"),
('    a: "Add one memory only the two of you share, such as a trip, a recipe or a phrase she always says."',
 '    a: "Add one memory only the two of you share, such as a trip, a recipe or a phrase she always says."\n  - q: "What is a religious birthday blessing for mom?"\n    a: "Keep it simple and sincere, for example: May God bless you with health, peace and many more birthdays with all of us around you. Happy birthday, Mom."\n  - q: "What can I send my mom if I live far away?"\n    a: "Send a message in the morning so she wakes up to it, then call or video chat later. A line such as: Even across the miles, you are the voice that makes everything feel fine, works well with a photo of the two of you."\n  - q: "Should I write a long or short birthday message for mom?"\n    a: "Either works. A short text is perfect for the morning of her birthday, and a longer, more personal note fits a card or a post. What matters most is one specific memory or thank you."'),
("## How to write your own birthday message for mom",
 "## Birthday blessings for mom\n\n"+blk(NEW[4:6])+"\n\n## Long-distance birthday wishes for mom\n\n"+blk(NEW[6:8])+"\n\n## More heartfelt and funny wishes for mom\n\n"+blk(NEW[:4]+NEW[8:])+"\n\n## How to write your own birthday message for mom"),
("Writing more family cards? See [birthday wishes for daughter](/birthday-wishes-for-daughter/) and [birthday wishes for dad](/birthday-wishes-for-dad/).",
 "Writing more family cards? See [birthday wishes for daughter](/birthday-wishes-for-daughter/), [birthday wishes for son](/birthday-wishes-for-son/), [birthday wishes for dad](/birthday-wishes-for-dad/) and [birthday wishes for sister](/birthday-wishes-for-sister/). Planning ahead for spring? See our [Mother's Day messages](/mothers-day-messages/)."),
])
c=open(p).read().count('class="copy"'); assert c==50, c

# ---------- dinnerideas: air fryer chicken wings ----------
edit("dinnerideas/content/air-fryer-chicken-wings.md",[
("title: Crispy Air Fryer Chicken Wings in 25 Minutes","title: 'Air Fryer Chicken Wings: Extra Crispy in 25 Minutes at 400°F'"),
("description: Crispy air fryer chicken wings in about 25 minutes at 400°F (200°C), with a baking powder trick for crackly skin, times for fresh and frozen wings and 3 sauces.",
 "description: 'Air fryer chicken wings, extra crispy in 22 to 26 minutes at 400°F: the baking powder trick, fresh and frozen times, how many fit per batch and 3 easy sauces.'"),
("date: '2026-12-22'\n","date: '2026-12-22'\nupdated: '2026-12-28'\n"),
("  a: Refrigerate within 2 hours and eat within 3 to 4 days. Reheat in the air fryer at 375°F (190°C) for 5 to 7 minutes until hot all the way through; the skin crisps again.",
 "  a: Refrigerate within 2 hours and eat within 3 to 4 days. Reheat in the air fryer at 375°F (190°C) for 5 to 7 minutes until hot all the way through; the skin crisps again.\n- q: How many wings fit in an air fryer at once?\n  a: A 5 to 6 quart basket holds about 1 lb (450 g), roughly 10 to 12 wing pieces, in a single layer. For 2 lb, cook two batches and keep the first warm in a 200°F (95°C) oven.\n- q: Should I flip wings in the air fryer?\n  a: Yes. Turn them with tongs or shake the basket halfway through so both sides blister and brown evenly.\n- q: What temperature should chicken wings reach?\n  a: At least 165°F (74°C), the safe minimum for poultry on FoodSafety.gov's chart. Wings stay juicy well above that, so many cooks take them to 175 to 185°F (79 to 85°C)."),
("Planning a game-day spread? See our [Super Bowl dinner ideas](/super-bowl-dinner-ideas/).",
 "Planning a game-day spread? See our [Super Bowl dinner ideas](/super-bowl-dinner-ideas/) and add a platter of [air fryer steak bites](/air-fryer-steak-bites/). Cooking for a crowd on New Year's Eve? Wings fit right into our [New Year's Eve dinner ideas](/new-years-eve-dinner-ideas/)."),
("For a sticky glaze, try the sauce from our [honey garlic chicken](/honey-garlic-chicken/).",
 "For a sticky glaze, try the sauce from our [honey garlic chicken](/honey-garlic-chicken/), or roast a [whole chicken in the air fryer](/air-fryer-whole-chicken/) for a bigger meal."),
])
