import re, html, glob
R="/home/claude/niche-sites/sites/"
def edit(path, pairs):
    p=R+path; s=open(p).read()
    for a,b in pairs:
        assert s.count(a)==1, (path, a[:70], s.count(a))
        s=s.replace(a,b)
    assert "\u2014" not in s and "\u2013" not in s
    open(p,"w").write(s); print("ok",path)

# ---------- menuprices: Papa Johns ----------
PJ_TABLES = """Papa Johns does not publish one national price list, and every store sets its own prices. The first tables below are the official prices on papajohns.com for one store, 877 W Eisenhower Pkwy, Ann Arbor, Michigan, read on October 30, 2026. The deal prices further down are offers Papa Johns promoted in 2026, with the source and month for each.

## How much is a pizza at Papa Johns?

| Pizza | Small 10" | Medium 12" | Large 14" | Extra large 16" |
| --- | --- | --- | --- | --- |
| Cheese | not listed | $15.99 | $18.24 | $18.99 |
| Pepperoni or sausage | $12.49 | $15.99 | $18.24 | $18.99 |
| Create Your Own (base price) | $12.49 | $15.99 | $18.24 | not listed |
| Specialty (The Works, The Meats, Garden Fresh, Ultimate Pepperoni and more) | $15.99 | $18.99 | $21.99 | $24.99 |

The extra large 16 inch cheese pizza costs only 75 cents more than the large at this store, so it is the best value per slice.

## How much are Papa Johns wings?

| Wings | Price |
| --- | --- |
| 6 piece bone-in, any sauce | $8.99 |
| 8 piece bone-in | $11.99 |
| 16 piece bone-in | $22.99 |
| 24 piece bone-in | $32.99 |
| 10 boneless | $9.99 |
| 15 boneless | $13.99 |
| 30 boneless | $25.99 |

Sauces are BBQ, Buffalo, Garlic Parmesan and Honey Chipotle, or unsauced.

## Sides, desserts and drinks

| Item | Price |
| --- | --- |
| Garlic Knots or Cheesy Garlic Bread | $6.99 |
| Original Breadsticks | $7.99 |
| Garlic Parmesan Breadsticks | $8.49 |
| Cheesesticks, 10 inch / 12 inch | $8.99 / $10.99 |
| Create Your Own Papa Bowl | $8.99 |
| Oven-toasted sandwich (Chicken Bacon Ranch, Philly Cheesesteak, Steak and Mushroom) | $9.99 |
| Chocolate Chip Cookie, Brownie or Cinnamon Pull Aparts | $8.99 |
| Dipping sauce (Special Garlic $0.89) | $0.89 to $0.99 |
| 20 oz soda | $2.99 |
| 2-liter soda | $3.99 |

## Papa Johns deal prices in 2026

Most customers pay less than menu price by using a deal."""

edit("menuprices/content/papa-johns-menu-prices.md",[
('title: "Papa Johns Menu Prices 2026: $8.99 Large, Pan Pizza and Deals"','title: "Papa Johns Menu Prices 2026: Large Pizza $18.24, Wings, Deals"'),
('description: "Papa Johns menu prices for 2026: the $8.99 carryout large, $11.99 pan pizza, $6.99 Papa Pairings, The Works deal prices and how to pay less."',
 'description: "Papa Johns menu prices from papajohns.com: large pizza $18.24, specialty $21.99, 16 inch XL $18.99, wings from $8.99, sides, plus the $8.99 carryout deal."'),
('answer: "In November 2026 Papa Johns was offering a large 1-topping pizza for $8.99 on carryout and Papa Pairings at $6.99 each when you choose two or more items, both for a limited time. Its pan pizza launched in 2026 at $11.99. The Works specialty deal ran at $10.99 for a medium and $13.99 for a large until November 8, 2026. Prices vary by store."',
 'answer: "At a Papa Johns in Ann Arbor, Michigan, papajohns.com listed a large 14 inch cheese or pepperoni pizza at $18.24, a large specialty at $21.99, a 16 inch extra large cheese at $18.99 and 8 bone-in wings at $11.99 (October 30, 2026). Deals cut that sharply: a carryout large 1-topping was reported at $8.99 in November 2026. Prices vary by store."'),
('  - q: "How much is a large pizza at Papa Johns?"\n    a: "A large 1-topping pizza was $8.99 for carryout as a limited-time deal in November 2026. Delivery and regular menu prices are higher and set by each store, so check the app for your local price."',
 '  - q: "How much is a large pizza at Papa Johns?"\n    a: "At menu price, a large 14 inch cheese, pepperoni or sausage pizza was $18.24 and a large specialty $21.99 at the Ann Arbor store on papajohns.com in October 2026. With the carryout deal reported in November 2026, a large 1-topping was $8.99."\n  - q: "How much is an extra large pizza at Papa Johns?"\n    a: "A 16 inch extra large cheese, pepperoni or sausage pizza was $18.99 and an extra large specialty $24.99 at the Ann Arbor store, only 75 cents more than a large cheese."\n  - q: "How much are Papa Johns wings?"\n    a: "Bone-in wings were $8.99 for 6, $11.99 for 8, $22.99 for 16 and $32.99 for 24. Boneless wings were $9.99 for 10, $13.99 for 15 and $25.99 for 30 at the Ann Arbor store."'),
('sources:\n  - title: "The Fast Food Post',
 'sources:\n  - title: "MenuXP: Papa John\'s Pizza menu with official prices from papajohns.com, 877 W Eisenhower Pkwy, Ann Arbor, MI (checked Oct 30, 2026)"\n    url: "https://www.menuxp.com/papa-johns-pizza-menu"\n  - title: "The Fast Food Post'),
("date: 2026-12-07\n---","date: 2026-12-07\nupdated: 2026-12-30\n---"),
("Papa Johns does not publish one national price list, and every store sets its own prices. These are the prices Papa Johns has promoted in 2026, with the source and month for each.\n\n## How much is a pizza at Papa Johns?",PJ_TABLES),
("- Compare other chains: [Domino's menu prices](/dominos-menu-prices/),",
 "- Compare other chains: [Domino's vs Papa Johns prices](/dominos-vs-papa-johns-prices/), [cheapest pizza deals](/cheapest-pizza-deals/), [MOD Pizza menu prices](/mod-pizza-menu-prices/), [Domino's menu prices](/dominos-menu-prices/),"),
])

# ---------- sendwishes: New Year wishes for family ----------
existing=set()
for f in glob.glob(R+"sendwishes/content/*.md"):
    for m in re.findall(r'<div class="copy"><p>(.*?)</p>',open(f).read()): existing.add(html.unescape(m).strip().lower())
NEW={"New Year wishes for siblings":[
"Happy New Year to my sibling, my first friend and my oldest rival.",
"Here's to another year of inside jokes nobody else in the family understands.",
"New year, same promise: I'll always have your back, even when you steal my fries.",
"Happy New Year! Thanks for sharing the childhood chaos and the grown-up wins.",
"May your new year be full of good news, and may you call me first with all of it."],
"New Year wishes for grandparents":[
"Happy New Year, Grandma and Grandpa. Your love is the root of this whole family.",
"Wishing you a gentle, healthy new year full of visits, phone calls and your favourite treats.",
"Thank you for every story, every recipe and every warm welcome. Happy New Year.",
"Here's to a new year of Sunday lunches and you beating us all at cards again."],
"New Year wishes for family far away":[
"Miles away but right there with you at midnight. Happy New Year, family.",
"Raising a glass to all of you from across the map. Let's make this the year we get together.",
"Happy New Year to my family back home. I'm counting down to our next visit."]}
add=""
for h,msgs in NEW.items():
    add+=f"## {h}\n\n"
    for m in msgs:
        k=m.lower(); assert k not in existing,m; existing.add(k)
        add+=f'<div class="copy"><p>{html.escape(m)}</p><button type="button">Copy</button></div>\n'
    add+="\n"
p="sendwishes/content/new-year-wishes-for-family.md"
n=open(R+p).read().count('<div class="copy">')+sum(len(v) for v in NEW.values())
edit(p,[
('title: "New Year Wishes for Family: 46 Short, Funny and Heartfelt"',f'title: "New Year Wishes for Family 2027: {n} Messages to Send at Midnight"'),
('description: "46 New Year wishes for family: short texts, heartfelt messages for parents and relatives, funny lines for the family group chat and religious blessings."',
 f'description: "{n} New Year wishes for family for 2027: short group chat texts, heartfelt notes for parents, siblings and grandparents, funny lines and blessings."'),
('    a: "Only if that fits your family. A blessing works well for relatives who share your faith; otherwise wishes for health, peace and time together suit everyone."\ndate: 2026-12-07',
 '    a: "Only if that fits your family. A blessing works well for relatives who share your faith; otherwise wishes for health, peace and time together suit everyone."\n  - q: "What do you write to grandparents for New Year?"\n    a: "Thank them for something they do for the family, wish them good health and a calm year, and promise a visit or a call. A handwritten card often means more to grandparents than a text."\n  - q: "When should I send New Year wishes to family?"\n    a: "Send them on New Year\'s Eve or at midnight on January 1, 2027. For relatives in other time zones, send before their midnight so the message arrives in time."\ndate: 2026-12-07\nupdated: 2026-12-30'),
("## How to write a New Year message for your family",add+"## How to write a New Year message for your family"),
("Celebrating in February too? See [Lunar New Year wishes](/lunar-new-year-wishes/) for 2027.",
 "Celebrating in February too? See [Lunar New Year wishes](/lunar-new-year-wishes/) for 2027. Writing to someone in particular? Try [birthday wishes for mom](/birthday-wishes-for-mom/), [birthday wishes for sister](/birthday-wishes-for-sister/) or [Valentine's Day messages for kids](/valentines-day-messages-for-kids/) for February."),
])

# ---------- dinnerideas: air fryer chicken tenders ----------
edit("dinnerideas/content/air-fryer-chicken-tenders.md",[
("title: 'Crispy Air Fryer Chicken Tenders: 20-Minute Dinner'","title: 'Air Fryer Chicken Tenders: Crispy in 10 to 12 Minutes at 400°F'"),
("description: 'Crispy breaded air fryer chicken tenders in 20 minutes: a panko and parmesan crust, air fried at 400°F (200°C) for 10 to 12 minutes, with dips and easy sides.'",
 "description: 'Air fryer chicken tenders with a crisp panko and parmesan crust: 10 to 12 minutes at 400°F (200°C), plus times for plain and frozen tenders and easy dips.'"),
("- q: How do I store and reheat leftover tenders?",
 "- q: What temperature do you air fry chicken tenders?\n  a: '400°F (200°C) gives the crispiest crust. If your air fryer runs hot and the crumbs brown before the chicken reaches 165°F (74°C), drop to 380°F (195°C) and add 2 minutes.'\n- q: Can I make chicken tenders from chicken breast?\n  a: Yes. Cut boneless breasts into strips about 3/4 inch (2 cm) thick so they cook in the same 10 to 12 minutes as store-bought tenderloins.\n- q: Do I need to flip chicken tenders in the air fryer?\n  a: Yes, once, halfway through. Spray the second side with oil after turning so both sides brown evenly.\n- q: How do I store and reheat leftover tenders?"),
("date: '2026-12-22'","date: '2026-12-22'\nupdated: '2026-12-30'"),
("Cooking from the freezer? See [air fryer frozen chicken breast](/air-fryer-frozen-chicken-breast/).",
 "Cooking from the freezer? See [air fryer frozen chicken breast](/air-fryer-frozen-chicken-breast/).\n\nMore easy chicken dinners: [air fryer stuffed chicken breast](/air-fryer-stuffed-chicken-breast/), [honey mustard chicken](/honey-mustard-chicken/) (great as a dip, too) and [garlic butter chicken bites](/garlic-butter-chicken-bites/)."),
])
