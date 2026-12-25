import yaml
OUT="/home/claude/niche-sites/sites/menuprices/content/"
DATE="2026-12-26"
def page(slug,alt,title,lt,desc,cat,answer,faq,sources,body):
    fm={"image":f"/images/{slug}.webp","imageAlt":alt,"imageW":1200,"imageH":675,"title":title,"listTitle":lt,"description":desc,"category":cat,"answer":answer,
        "faq":[{"q":q,"a":a} for q,a in faq],"sources":[{"title":t,"url":u} for t,u in sources],"date":DATE}
    text="---\n"+yaml.safe_dump(fm,sort_keys=False,allow_unicode=True,width=10000)+"---\n\n"+body.strip()+"\n"
    assert "\u2014" not in text and "\u2013" not in text
    open(OUT+slug+".md","w").write(text)
    print(slug,"title",len(title),"desc",len(desc),"answer",len(answer.split()),"words",len(body.split()))

MX_POP_DEALS=("MenuXP: Popeyes deals, offers checked on popeyes.com (updated Dec 19, 2026)","https://www.menuxp.com/blog/popeyes-deals")
MX_POP_MENU=("MenuXP: Popeyes prices from the Popeyes online menu, Louisville KY store (checked Oct 16, 2026)","https://www.menuxp.com/popeyes-louisiana-kitchen-menu")
NRN_POP=("Nation's Restaurant News: Popeyes adds a $20 family meal deal (Nov 17, 2026)","https://www.nrn.com/quick-service/popeyes-adds-a-20-family-meal-deal")
FFM_POP=("Fast Foods Menu: Popeyes menu prices USA (researched Oct 2026)","https://fastfoodsmenu.com/popeyes-menu-prices-usa/")

# ---------------- Popeyes deals ----------------
page("popeyes-deals",
"Popeyes deals: spicy fried chicken, tenders, cajun fries and a biscuit on a tray (illustrative photo)",
"Popeyes Deals Today: $5 Faves, 12 for $12 and $20 Family Meal",
"Popeyes deals",
"Popeyes deals for late December 2026 from popeyes.com: $5 Faves, 12 wings or tenders for $12 online, free wings on Mondays and the $20 Family Style Meal Deal.",
"Deals and comparisons",
"The best Popeyes deals in late December 2026 are 12 wings or tenders for $12 online, the $5 Faves menu (3 tenders, 2-piece chicken and a biscuit, or 2 sides), 25% off a 3-piece tenders combo, free 6-piece wings with a $10 app order on Mondays through January 4, 2027, and the $20 Family Style Meal Deal. Participation and prices vary by restaurant.",
[("Does Popeyes have a $5 deal?","Yes. The $5 Faves menu on popeyes.com, checked December 19, 2026, offers 3-piece tenders, a 2-piece Signature Chicken with a biscuit, or 2 regular sides for $5 each. Earlier in December it also listed a Honey Chicken Biscuit."),
 ("What is the Popeyes 12 for $12 deal?","A digital exclusive: 12 wings or 12 tenders for $12, in Classic, Spicy or Blackened, when you order online or in the app. Popeyes calls it a limited-time offer and has not posted an end date."),
 ("When is Popeyes Wing Monday?","On Mondays from September 28, 2026 to January 4, 2027, Popeyes Rewards members get 6 free bone-in wings with a purchase of $10 or more in the app or on popeyes.com. The last two Mondays are December 28 and January 4. It is not valid on third-party delivery or in Alaska and Hawaii."),
 ("What is in the Popeyes $20 family meal?","The $20 Family Style Meal Deal has 5 pieces of bone-in chicken, 5 tenders, a family-size side and 4 biscuits, according to Nation's Restaurant News. It rolled out nationwide on November 23, 2026."),
 ("Can I get Popeyes deals on DoorDash or Uber Eats?","Most app offers, including Wing Mondays, are for orders placed in the Popeyes app or on popeyes.com. Delivery apps usually charge more, so order direct for deal prices.")],
[MX_POP_DEALS,MX_POP_MENU,NRN_POP],
"""
These are the Popeyes deals running in the last week of December 2026. Offers were checked on popeyes.com on December 19, 2026, and regular prices come from the Popeyes online menu for one Louisville, KY restaurant on October 16, 2026 (both read by MenuXP). Popeyes restaurants set their own prices, so your total can differ.

## Popeyes deals at a glance

| Deal | Price | Where and when |
| --- | --- | --- |
| 12 wings or 12 tenders (Classic, Spicy or Blackened) | $12 | Online and app only, limited time |
| $5 Faves: 3 pc tenders, 2 pc chicken and biscuit, or 2 regular sides | $5 each | Participating restaurants |
| 25% off a 3 pc Tenders Combo | about $8.24 (regular $10.99) | Online offer |
| Free 6 pc wings with a $10+ order | Free | Rewards members, Mondays to Jan 4, 2027 |
| Family Style Meal Deal: 5 bone-in pieces, 5 tenders, family side, 4 biscuits | $20 | Nationwide since Nov 23, 2026 |
| 9 pc Signature Chicken Family Meal or 11 pc Tenders Family Meal | $20 | Limited time at the Louisville store |
| First app order: free 2 pc chicken, 3 pc tenders, 6 pc wings or chicken sandwich | Free with $10+ | New app users |
| Sign-up reward: free regular side, small drink or apple pie | Free with $5+ | New Rewards members |

## How much do you save with Popeyes deals?

| Item | Regular price (Louisville, Oct 2026) | Deal price | Saving |
| --- | --- | --- | --- |
| 3 pc tenders | $7.99 | $5 (Faves) | $2.99 |
| 3 pc Tenders Combo | $10.99 | about $8.24 (25% off) | about $2.75 |
| 12 pc bone-in wings | $14.99 | $12 (12 for $12) | $2.99 |
| 6 pc bone-in wings | $7.99 | free on Mondays with $10+ | $7.99 |

The 12 for $12 tenders are the best value per piece: $1 a tender, against about $2.20 a tender for the regular 5-piece ($10.99) at the same store. See every size in [Popeyes tenders price](/popeyes-tenders-price/).

## Popeyes $5 Faves menu

Pick any item for $5: 3-piece tenders, a 2-piece Signature Chicken with a biscuit, or 2 regular sides. For one person, the 2-piece with a biscuit is the cheapest bone-in chicken meal Popeyes offers, but it does not include a drink. Add a drink and you are close to the price of the discounted 3-piece tenders combo, which does.

## Popeyes family deals

- **$20 Family Style Meal Deal:** 10 pieces of chicken (5 bone-in, 5 tenders), a family-size side and 4 biscuits.
- **$20 family meals:** the Louisville store also listed a 9-piece Signature Chicken Family Meal and an 11-piece Tenders Family Meal at $20 each for a limited time.

Comparing with other chains? See [KFC vs Popeyes prices](/kfc-vs-popeyes-prices/) and [fast food family meal prices](/fast-food-family-meal-prices/).

## Tips to pay less at Popeyes

1. Join Popeyes Rewards before your first order: the welcome offer gives a free 2-piece chicken, 3 tenders, 6 wings or a chicken sandwich on a $10+ order.
2. Order in the app on Mondays until January 4 for the free 6 wings.
3. Use the 12 for $12 offer for groups that want tenders or wings: it beats the family meals on price per piece.
4. Skip delivery apps: their menus usually cost more and most Popeyes offers are app or website only.

Full regular prices: [Popeyes menu prices](/popeyes-menu-prices/). More deals across chains: [fast food deals this week](/fast-food-deals-this-week/) and [Chick-fil-A vs Popeyes prices](/chick-fil-a-vs-popeyes-prices/).
""")

# ---------------- Popeyes tenders price ----------------
page("popeyes-tenders-price",
"Popeyes tenders price: piles of fried chicken tenders and pieces with biscuits and mashed potatoes (illustrative photo)",
"Popeyes Tenders Price 2026: 3, 5 and 12 Piece, Combos and Deals",
"Popeyes tenders price",
"Popeyes tenders prices for December 2026: 3, 5, 8, 12 and 16 piece, combos, the $5 Faves 3-piece, 12 for $12 online and price per tender at each size.",
"Deals and comparisons",
"Popeyes 3-piece tenders cost $7.99 and 5-piece tenders $10.99 on the Popeyes online menu for a Louisville, KY store in October 2026; other menus showed $4.99 to $7.49 for 3 pieces. Deals cut that a lot: 3 tenders are $5 on the $5 Faves menu and 12 tenders are $12 online. A 3-piece tenders combo is $10.99. Prices vary by location.",
[("How much are 3 Popeyes tenders?","$7.99 at the Louisville, KY store on the Popeyes online menu in October 2026, and $4.99 to $7.49 on other menus compared that month. On the $5 Faves menu they are $5."),
 ("How much is a Popeyes 3-piece tenders combo?","$10.99 at the Louisville store, with a regular side, a biscuit and a regular drink. In December 2026 Popeyes offered 25% off this combo online, about $8.24. Other menus listed it at $9.99 to $13.36."),
 ("What flavors do Popeyes tenders come in?","Classic, Spicy and Blackened. Each flavor is the same price on the menus we checked."),
 ("What is the cheapest way to buy Popeyes tenders?","The online 12 for $12 deal, at $1 a tender. For a single meal, the $5 Faves 3-piece works out to about $1.67 a tender."),
 ("Are Popeyes tenders cheaper than KFC's?","Usually. At regular prices Popeyes tenders cost about $2.20 to $2.66 each, while an 8-piece KFC tenders bucket costs about $2.00 to $3.37 a tender. See our KFC vs Popeyes page for the full comparison.")],
[MX_POP_MENU,MX_POP_DEALS,FFM_POP,NRN_POP],
"""
Popeyes sells its chicken tenders in Classic, Spicy and Blackened, alone, in combos, in boxes and in family meals. Prices below come from the Popeyes online menu for one Louisville, KY restaurant, checked October 16, 2026, plus price ranges from other menus compiled the same month and deals listed on popeyes.com on December 19, 2026. Popeyes restaurants set their own prices, so check yours in the app.

## How much are Popeyes tenders?

| Tenders | Louisville, KY (Oct 2026) | Other menus (Oct 2026) | Price per tender (Louisville) |
| --- | --- | --- | --- |
| 3 pc tenders | $7.99 | $4.99 to $7.49 | $2.66 |
| 5 pc tenders | $10.99 | $7.99 to $9.49 | $2.20 |
| 8 pc Classic Tenders Box | $23.99 | n/a | $3.00 |
| 12 pc Classic Tenders Box | $28.99 | n/a | $2.42 |
| 16 pc Classic Tenders Box | $33.99 | n/a | $2.12 |

Boxes are priced as listed on the menu; open the item in the Popeyes app to see what your restaurant includes with it.

## Popeyes tenders combo prices

| Combo | Louisville, KY (Oct 2026) | Other menus (Oct 2026) |
| --- | --- | --- |
| 3 pc Tenders Combo (side, biscuit, regular drink) | $10.99 | $9.99 to $13.36 |
| 5 pc Tenders Combo | n/a | $11.99 to $15.73 |
| 11 pc Tenders Family Meal | $20 | n/a |

## Popeyes tenders deals right now

| Deal | Price | Price per tender |
| --- | --- | --- |
| 12 tenders for $12 (online and app, limited time) | $12 | $1.00 |
| $5 Faves 3 pc tenders | $5 | $1.67 |
| 25% off 3 pc Tenders Combo (online) | about $8.24 | about $2.75 with side, biscuit and drink |
| $20 Family Style Meal Deal (5 tenders plus 5 bone-in pieces, family side, 4 biscuits) | $20 | about $2 a piece of chicken |
| 11 pc Tenders Family Meal (Louisville) | $20 | about $1.82 |

Deal terms and dates are on our [Popeyes deals](/popeyes-deals/) page.

## Which size is the best value?

At regular prices, bigger orders cost less per tender: $2.66 each in a 3-piece, $2.20 in a 5-piece and $2.12 in the 16-piece box at the Louisville store. But the deals beat every regular size. If the 12 for $12 offer is live in your app, it is the cheapest way to feed two or three people. For one person, $5 for 3 tenders is hard to beat.

## Popeyes tenders vs other chains

Popeyes tenders usually cost less per piece than KFC's tenders bucket, and Chick-fil-A has no tender deal like $5 Faves. Compare them in [KFC vs Popeyes prices](/kfc-vs-popeyes-prices/) and [Chick-fil-A vs Popeyes prices](/chick-fil-a-vs-popeyes-prices/), or see the whole menu in [Popeyes menu prices](/popeyes-menu-prices/). Want strips from a chicken-finger specialist? See [Raising Cane's menu prices](/raising-canes-menu-prices/).
""")

# ---------------- Taco Bell deals ----------------
MX_TB=("MenuXP: Taco Bell specials, prices from Taco Bell's online ordering menu at 60 stores (table updated Dec 11, 2026)","https://www.menuxp.com/blog/taco-bell-deals")
MX_TBN=("MenuXP: Taco Bell new items and prices, online menu crawled Oct 16 and Dec 12, 2026","https://www.menuxp.com/blog/taco-bell-new-items")
TB_LVM=("Taco Bell newsroom: Luxe Value Menu changes from January 7, 2027 (Dec 21, 2026)","https://www.tacobell.com/newsroom/luxe-value-menu-experiences")
TB_NF=("Taco Bell newsroom: Nacho Fries become permanent (Dec 8, 2026)","https://www.tacobell.com/newsroom/taco-bell-makes-nacho-fries-permanent")
TB_BC=("Taco Bell newsroom: Butter Chicken Chalupa from the Global Taco Exchange (Dec 3, 2026)","https://www.tacobell.com/newsroom/global-taco-exchange-butter-chicken-chalupa")
TB_BOX=("Taco Bell: Discovery Luxe Box (checked Nov 2026)","https://www.tacobell.com/food/deals-and-combos/discovery-luxe-box")
page("taco-bell-deals",
"Taco Bell deals: a combo box with a beef burrito, crunchy taco, cinnamon twists and a fountain drink on a tray (illustrative photo)",
"Taco Bell Deals: $5 Luxe Box, Value Menu and New Jan 7 Items",
"Taco Bell deals",
"Taco Bell deals for December 2026: $5 to $9 Luxe Boxes, Meal for 2 and 4 prices, value items from $1, and the new $1.79 to $2.29 items coming January 7, 2027.",
"Deals and comparisons",
"Taco Bell's best deals right now are the $5 Classic Luxe Box ($5 to $5.99 at 60 stores checked), the Supreme box at $7 to $8.99 and value items from $1. On January 7, 2027 Taco Bell's Luxe Value Menu changes to 10 items from $1.29 to $2.99, adding a $1.79 Crunchwrap Dipper, $1.99 Chicken Crunchadilla and $2.29 Crispy Chicken Rollup. Prices vary by location.",
[("What is the cheapest meal at Taco Bell?","The $5 Classic Luxe Box: a Beefy 5-Layer Burrito, a Crunchy Taco, Cinnamon Twists and a medium drink. It was $5 at most of the 60 stores checked in December 2026 and $5.99 at the most expensive."),
 ("What is changing on Taco Bell's value menu in January 2027?","From January 7, 2027 the Luxe Value Menu has 10 items from $1.29 to $2.99, Taco Bell announced on December 21, 2026. Three are new: the Crunchwrap Dipper ($1.79), Chicken Crunchadilla ($1.99) and Crispy Chicken Rollup ($2.29). These are announced prices, so some stores may charge more."),
 ("How much is the Taco Bell Meal for 2?","$12.50 to $20.99 at the 60 stores checked in December 2026. It has two Crunchwrap Supremes, two Bean Burritos, two Soft Tacos and two Chips and Nacho Cheese. The Meal for 4 was $20.83 to $34.99."),
 ("Are Nacho Fries permanent at Taco Bell?","Yes. Taco Bell said on December 8, 2026 that Nacho Fries would stay on the menu for good from December 10. A regular order was $2.49 to $3.19 at the stores checked."),
 ("Does Taco Bell have a rewards deal?","New Taco Bell Rewards members get a free reward of their choice, valid for 14 days on app pickup orders. Other member offers change often, so check the Offers tab in the app.")],
[MX_TB,MX_TBN,TB_LVM,TB_NF,TB_BC,TB_BOX],
"""
Store prices on this page come from Taco Bell's own online ordering menu, read by MenuXP for one store in each of 60 US price groups (table updated December 11, 2026). Announcements come from the Taco Bell newsroom. Each Taco Bell sets its own prices, so the lowest and highest price we found is shown: your store will usually fall in between.

## Taco Bell deals at a glance

| Deal | What you get | Price at 60 stores |
| --- | --- | --- |
| Classic Luxe Box | Beefy 5-Layer Burrito, Crunchy Taco, Cinnamon Twists, medium drink | $5.00 to $5.99 |
| Supreme Luxe Box | Chicken Chalupa Supreme, Beefy 5-Layer Burrito, Crunchy Taco, Cinnamon Twists, medium drink | $7.00 to $8.99 |
| Discovery Luxe Box | Rotating items plus a medium drink | $9.00 to $10.99 |
| Meal for 2 | 2 Crunchwrap Supremes, 2 Bean Burritos, 2 Soft Tacos, 2 Chips and Nacho Cheese | $12.50 to $20.99 |
| Meal for 4 | 2 Crunchwrap Supremes, 2 Chicken Quesadillas, 4 Soft Tacos, 2 Chips and Nacho Cheese | $20.83 to $34.99 |
| 3 Crunchy Tacos Combo | 3 Crunchy Tacos, large drink | $6.99 to $11.84 |
| Crunchwrap Supreme Combo | Crunchwrap Supreme, Crunchy Taco, large drink | $8.69 to $12.39 |
| Taco Party Pack | Tacos for a group | $17.99 to $30.22 |
| Taco & Burrito Cravings Pack | Tacos and burritos for a group | $14.99 to $26.99 |

The Discovery box changes with each launch. In November 2026 tacobell.com listed it with a Flamin' Hot Grilled Cheese Burrito, a Chicken Chalupa Supreme, a Crunchy Taco, Chips and Nacho Cheese Sauce and a medium drink. For box contents and store prices see [Taco Bell Luxe Box prices](/taco-bell-luxe-box-prices/).

## Taco Bell value items: cheapest prices now

| Item | Price at 60 stores (Dec 2026) |
| --- | --- |
| Cinnamon Twists | $1.00 to $2.39 |
| Cheesy Roll Up | $1.29 to $2.07 |
| Spicy Potato Soft Taco | $1.29 to $2.49 |
| Cheesy Bean and Rice Burrito | $1.39 to $2.99 |
| Crunchy Taco | $1.79 to $2.84 |
| Bean Burrito | $1.89 to $3.03 |
| Chips and Nacho Cheese Sauce | $1.99 to $3.69 |
| Nacho Fries | $2.49 to $3.19 |
| Nacho Cheese Doritos Locos Tacos | $2.49 to $3.90 |
| Cheesy Double Beef Burrito | $2.79 to $3.29 |
| Cantina Chicken Crispy Taco | $2.99 to $4.00 |

## New Luxe Value Menu from January 7, 2027

Taco Bell announced on December 21, 2026 that its Luxe Value Menu changes on January 7, 2027. These are Taco Bell's announced prices:

| Item | Announced price |
| --- | --- |
| Cheesy Roll-Up | $1.29 |
| Spicy Potato Soft Taco | $1.39 |
| Cheesy Bean and Rice Burrito | $1.49 |
| Crunchwrap Dipper (new): seasoned beef, cheddar, Spicy Ranch and fiesta strips in a grilled tortilla, with nacho cheese dip | $1.79 |
| Chicken Crunchadilla (new): grilled chicken, three cheeses, sour cream and Creamy Jalapeño Sauce in a crispy shell | $1.99 |
| Crispy Chicken Rollup (new): crispy chicken, three cheeses and Avocado Ranch | $2.29 |
| Mini Taco Salad | $2.49 |
| Beefy Potato Loaded Griller | $2.79 |
| Cheesy Double Beef Burrito | $2.99 |
| Cheesy Fiesta Potatoes | $2.99 |

## Limited-time items worth knowing

- **Butter Chicken Chalupa:** on the menu since December 10, 2026 for a limited time after winning Taco Bell's Global Taco Exchange vote, $5.99 to $6.99 at the stores checked.
- **Nacho Fries are permanent:** Taco Bell said they stay on the menu from December 10, 2026. Large Nacho Fries were $3.49 to $4.39 and Supreme Nacho Fries $4.99 to $6.39.
- **Build Your Own Luxe Box:** $5.79 to $10.99, depending on what you pick and where.

## How to pay less at Taco Bell

1. For a full meal, the $5 Classic Luxe Box beats buying its items one by one at almost every store.
2. Feeding two? Compare the Meal for 2 with two Classic boxes: at stores that charge near $20.99 for the Meal for 2, two $5 boxes cost about half as much, with a drink each but less food.
3. Join Taco Bell Rewards for the free welcome reward and order pickup in the app.
4. From January 7, try the new value items: three of the ten are under $1.80 at announced prices.

Full menu: [Taco Bell menu prices](/taco-bell-menu-prices/). Comparing chains? See [Taco Bell vs Chipotle prices](/taco-bell-vs-chipotle-prices/), [cheapest fast food value menus](/cheapest-fast-food-value-menus/) and [fast food deals this week](/fast-food-deals-this-week/).
""")

# ---------------- Wendy's deals ----------------
MX_WD=("MenuXP: Wendy's deals, prices from Wendy's online ordering menu at 14 stores (read Nov 2, 2026), app offers checked on wendys.com (Nov 22 and Dec 19, 2026)","https://www.menuxp.com/blog/wendys-deals")
WEN_PR=("Wendy's: $9.99 Dave's Double Combo press release (Dec 17, 2026)","https://s1.q4cdn.com/202642389/files/doc_news/Wendys-Doubles-Down-on-Fresh-Beef-and-Exceptional-Value-with-New-9-99-Daves-Double-Combo-2026.pdf")
page("wendys-deals",
"Wendy's deals: two cheeseburger combo meals with fries and soft drinks side by side on a table (illustrative photo)",
"Wendy's Deals Today: $7.99 Dave's Combo, Biggie Bag and App Offers",
"Wendy's deals",
"Wendy's deals for late December 2026: $7.99 Dave's Single Combo, $9.99 Dave's Double Combo, $4, $6 and $8 Biggie deals, app offers and the Holiday Box.",
"Deals and comparisons",
"Wendy's best deals in late December 2026 are the $7.99 Dave's Single Combo, the $9.99 Dave's Double Combo, Biggie Bites (2 for $4), the 4 for $6 Biggie Bag and the $8 Biggie Bundle, plus app offers such as free 6-piece nuggets with a $5 purchase on Wednesdays. Biggie prices can be $2 higher in expensive areas. Prices vary by location.",
[("What is the Wendy's $7.99 deal?","The Dave's Single Combo: a Dave's Single, small fries and a small soft drink for $7.99. It was the same price at every store checked in November 2026 and Wendy's still listed it on its home page on December 19."),
 ("What is in a Wendy's Biggie Bag?","One sandwich (such as a Crispy Chicken Sandwich, Jr. Cheeseburger or Jr. Bacon Cheeseburger), 4-piece nuggets, a Jr. Fry and a small soft drink. It is $6 at most stores and was up to $8 at the most expensive of 14 stores checked."),
 ("What are the Wendy's app offers?","On November 22, 2026 the Wendy's app listed offers such as free 6-piece nuggets with a $5 purchase on Wednesdays, a free fry of any size with a $5 purchase on Fridays, a 99-cent soft drink and $3 off a $20 order. You can use one offer per order."),
 ("Does Wendy's have a delivery deal?","Yes. From November 29, 2026 to January 3, 2027 the Wendy's app takes $2 off a Biggie Bag on delivery orders for signed-in users. Delivery prices can still be higher than in the restaurant."),
 ("What is the Wendy's Holiday Box?","A limited-time box from $11.99 since November 16, 2026, with a Dave's Double or 10-piece nuggets, small fries, a small drink and a collectible knit hat, at participating restaurants.")],
[MX_WD,WEN_PR],
"""
These are the Wendy's deals running at the end of December 2026. Deal and app offer details were checked on wendys.com on November 22 and December 19, 2026, and price ranges come from Wendy's own online ordering menu at one store in each of 14 cities (Atlanta, Chicago, Columbus, Denver, Houston, Las Vegas, Memphis, Miami, New York City, Philadelphia, Phoenix, San Diego, Seattle and Wichita), read November 2, 2026 by MenuXP. Prices are before tax and vary by restaurant.

## Wendy's deals at a glance

| Deal | What you get | Price |
| --- | --- | --- |
| Dave's Single Combo | Dave's Single, small fries, small soft drink | $7.99 |
| Dave's Double Combo | Dave's Double, small fries, small soft drink | $9.99 (from Dec 17, 2026) |
| Biggie Bites, 2 for $4 | Two picks: Crispy Chicken Sandwich, Jr. Cheeseburger, Jr. Bacon Cheeseburger, 4 pc nuggets, Jr. Fry or small drink | $4 ($4 to $6 by store) |
| Biggie Bag, 4 for $6 | A sandwich, 4 pc nuggets, Jr. Fry, small soft drink | $6 ($6 to $8 by store) |
| Biggie Bundle | Two sandwiches, Jr. Fry, small soft drink | $8 ($8 to $10 by store) |
| Breakfast Biggie Bundles | Breakfast sandwich meal deals | $3 to $4 |
| Holiday Box | Dave's Double or 10 pc nuggets, small fries, small drink, knit hat | from $11.99 |
| $2 off a Biggie Bag on delivery | In the Wendy's app, signed in | Nov 29, 2026 to Jan 3, 2027 |

## Wendy's app offers

The Wendy's app lets you pick one offer per order. On November 22, 2026 it listed:

- **Wendy's Wednesday:** free 6-piece nuggets with a $5 purchase.
- **Fryday:** a free fry of any size with a $5 purchase on Fridays.
- Free small Chili with a $5 purchase.
- $1 off a Crispy Chicken Sandwich or 4-piece nuggets with a $5 purchase.
- A 99-cent soft drink, any size, with a qualifying purchase.
- $1 off a Premium Combo, or $3 off a $20+ order.

Offers rotate, so open the Offers tab before you order. The Dave's combos can't be combined with other offers.

## Wendy's value prices across 14 stores

| Item | Lowest to highest price (Nov 2026) |
| --- | --- |
| Jr. Hamburger | $1.59 to $2.79 |
| Jr. Cheeseburger | $1.99 to $3.29 |
| Crispy Chicken Sandwich | $2.19 to $3.39 |
| Double Stack | $2.99 to $4.69 |
| 4 pc nuggets | $2.09 to $3.39 |
| 10 pc nuggets | $4.89 to $6.19 |
| French fries | $1.79 to $2.59 |
| Classic Chocolate Frosty | $1.39 to $2.19 |
| 5 for $5 Cookie Bundle | $5.00 |
| Baconator Combo | $11.99 to $14.99 |
| Nuggs Party Pack | $14.99 to $22.99 |

## Which Wendy's deal is best?

- **Cheapest full meal:** the Biggie Bag. At $6 you get a sandwich, nuggets, fries and a drink, about $2 less than the Dave's Single Combo.
- **Best burger meal:** the $7.99 Dave's Single Combo. A Baconator Combo costs $11.99 to $14.99.
- **For two:** the $8 Biggie Bundle has two sandwiches but only one fry and drink, so two Biggie Bags often make more sense.
- **Frosty fans:** Wendy's sold $3 Frosty Key Tags this season that give a free Classic Jr. Frosty with any purchase through December 31, 2027.

See every regular price in [Wendy's menu prices](/wendys-menu-prices/), compare with McDonald's in [Wendy's vs McDonald's prices](/wendys-vs-mcdonalds-prices/), and find deals at other chains in [fast food deals this week](/fast-food-deals-this-week/) and [cheapest fast food value menus](/cheapest-fast-food-value-menus/).
""")
