import yaml
OUT="/home/claude/niche-sites/sites/menuprices/content/"
DATE="2026-12-28"
def page(slug,alt,title,lt,desc,cat,answer,faq,sources,body):
    fm={"image":f"/images/{slug}.webp","imageAlt":alt,"imageW":1200,"imageH":675,"title":title,"listTitle":lt,"description":desc,"category":cat,"answer":answer,
        "faq":[{"q":q,"a":a} for q,a in faq],"sources":[{"title":t,"url":u} for t,u in sources],"date":DATE}
    text="---\n"+yaml.safe_dump(fm,sort_keys=False,allow_unicode=True,width=10000)+"---\n\n"+body.strip()+"\n"
    assert "\u2014" not in text and "\u2013" not in text
    open(OUT+slug+".md","w").write(text)
    print(slug,"title",len(title),"desc",len(desc),"answer",len(answer.split()),"words",len(body.split()))

def table(rows,h=("Item","Price")):
    return "| %s | %s |\n| --- | --- |\n"%h+"\n".join("| %s | %s |"%r for r in rows)

MX_ABOUT=("MenuXP: how prices are checked (official prices are read from the restaurant's own site)","https://www.menuxp.com/about")
MX_HH=("MenuXP: Hungry Howie's Pizza menu, official prices from hungryhowies.com (checked Nov 17, 2026)","https://www.menuxp.com/hungry-howies-pizza-menu")
MCD_DEALS=("McDonald's: McValue and app deals page (checked Dec 27, 2026, via MenuXP)","https://www.mcdonalds.com/us/en-us/deals.html")
MX_MCD=("MenuXP: McDonald's value menu and McValue deals, deals page checked Dec 27, 2026","https://www.menuxp.com/blog/mcdonalds-value-menu")
MCD_PR=("McDonald's: Under $3 Menu and $4 Breakfast Meal Deal press release (Apr 2, 2026)","https://corporate.mcdonalds.com/corpmcd/our-stories/article/mcdolands-usa-introduces-mcvalue.html")
MX_NYD=("MenuXP: Fast food open on New Year's Day 2027 (updated Dec 25, 2026)","https://www.menuxp.com/blog/fast-food-open-new-years-day")
CFA_NYD=("Chick-fil-A: Are Chick-fil-A restaurants open on New Year's Day? (updated Oct 8, 2026)","https://www.chick-fil-a.com/customer-support/who-we-are/our-restaurants/are-chick-fil-a-restaurants-open-on-new-years-day")
TB_NYD=("Taco Bell help center: Is Taco Bell open on New Year's Eve/Day?","https://help.tacobell.com/s/faq/are-you-open-on-new-years-eve-or-new-years-day")
QSR_WS=("QSR Magazine: Wingstop to offer 30 wings for $30 on Christmas Eve and New Year's Eve (Dec 16, 2026)","https://www.qsrmagazine.com/news/wingstop-to-offer-30-wings-for-30-on-christmas-eve-and-new-years-eve/")
MX_HOL=("MenuXP: Fast food holiday menu items 2026, dates and prices (updated Dec 27, 2026)","https://www.menuxp.com/blog/holiday-menu-items")
MX_DOM=("MenuXP: Domino's deals today, read from dominos.com/deals (Dec 19, 2026)","https://www.menuxp.com/blog/dominos-deals")
MX_PH=("MenuXP: Pizza Hut deals read on pizzahut.com (Nov 22, 2026; home page checked Dec 19, 2026)","https://www.menuxp.com/blog/pizza-hut-deals")
LC_PR=("PR Newswire via Yahoo Finance: Little Caesars Cheesy Garlic Pepperoni (Nov 2026)","https://finance.yahoo.com/media-advertising/articles/little-caesars-takes-pepperoni-pizza-130000459.html")
LC_NB=("NoBull Economics: Little Caesars ignites pizza war (Jan 2026)","https://nobulleconomics.com/little-caesars-ignites-pizza-war/")
PJ_EDD=("Eat Drink Deals: Papa Johns specials and deals (Nov 2026)","https://www.eatdrinkdeals.com/papa-johns-specials-deals/")
DOM_LIG=("Living in Guatemala: Domino's menu prices in three US cities, from Domino's store menus (read Oct 23, 2026)","https://livinginguatemala.com/dominos-menu-prices-usa/")
PH_TB=("Pizza Hut: Throwback Value Menu","https://www.pizzahut.com/c/content/throwback-value-menu")

# ---------------- Hungry Howie's ----------------
page("hungry-howies-menu-prices",
"Hungry Howie's menu prices: a pepperoni pizza with a golden seasoned crust next to breadsticks and dipping sauce (illustrative photo)",
"Hungry Howie's Menu Prices 2026: Pizza, Subs, Wings and Bread",
"Hungry Howie's",
"Hungry Howie's menu prices from hungryhowies.com (Nov 2026): large cheese pizza $14.99, specialty pizzas $13.99, subs $7.49, Howie Bread $4.99 and wings.",
"Pizza chains",
"Hungry Howie's lists a small 10 inch cheese pizza at $10.99, a medium 12 inch at $12.99 and a large 14 inch at $14.99, specialty pizzas at $13.99, oven baked subs at $7.49, Howie Bread at $4.99 and 8 boneless wings at $8.59, from hungryhowies.com prices checked November 17, 2026. Prices and deals vary by store.",
[("How much is a large pizza at Hungry Howie's?","A large 14 inch cheese pizza was listed at $14.99 on hungryhowies.com in November 2026. Toppings and Flavored Crust choices can add to that, and many stores run coupons that cost less."),
 ("How much is Howie Bread?","Howie Bread and Cajun Bread were $4.99 and 3-Cheezer Bread $5.99. Dipping sauces such as garlic butter, ranch and pizza sauce were $1.19 each."),
 ("How much are Hungry Howie's subs?","All nine oven baked subs, from the Italian to the Chicken Bacon Ranch, were $7.49 each."),
 ("How much are wings at Hungry Howie's?","8 boneless wings were $8.59 and 8 bone-in wings $10.99. Buffalo, BBQ, ranch and blue cheese sauces were $1.19 each."),
 ("Are Hungry Howie's prices the same at every store?","No. Most Hungry Howie's stores are franchised and set their own prices and coupons, so check the store's online menu before you order.")],
[MX_HH,MX_ABOUT],
"""
Hungry Howie's is a pizza delivery and carryout chain known for its Flavored Crust. The prices below are the official prices from hungryhowies.com, read on November 17, 2026. No single store was named, so treat them as typical prices: your local store may charge more or less, and coupons are common.

## How much is a pizza at Hungry Howie's?

"""+table([("Cheese pizza, small 10 inch","$10.99"),("Cheese pizza, medium 12 inch","$12.99"),("Cheese pizza, large 14 inch","$14.99")],("Pizza","Price"))+"""

## Specialty pizzas

All eight specialty pizzas were listed at the same price. The list did not say which size this price is for, so check the size when you order.

"""+table([("Howie Special","$13.99"),("Meat Eaters","$13.99"),("Veggie","$13.99"),("Howie Maui","$13.99"),("BBQ Chicken","$13.99"),("Chicken Bacon Ranch","$13.99"),("Buffalo Chicken","$13.99"),("Bacon Cheddar Cheeseburger","$13.99")],("Specialty pizza","Price"))+"""

## Breads, wings and salads

"""+table([("Howie Bread","$4.99"),("Cajun Bread","$4.99"),("3-Cheezer Bread","$5.99"),("Boneless Wings (8)","$8.59"),("Bone In Wings (8)","$10.99"),("Garden salad","$7.59"),("Greek salad","$8.59"),("Chef salad","$8.59"),("Antipasto salad","$9.59"),("Chicken salad","$9.59")])+"""

## Oven baked subs

Every sub was $7.49: Deluxe Combination, Ham and Cheese, Veggie, Steak Cheese and Mushrooms, Italian, Turkey Club, Chicken Bacon Ranch, Meatball and Pizza Deluxe.

## Desserts, sauces and drinks

"""+table([("Cinna-mmm Bread","$4.99"),("Howie Cookie (8)","$6.99"),("Dipping sauce (ranch, BBQ, garlic butter, blue cheese, sweet white icing, pizza, marinara or Buffalo)","$1.19 each"),("20 oz soda or Aquafina","$2.19"),("2-liter soda","$3.59")])+"""

## What does a typical order cost?

| Order | Total before tax |
| --- | --- |
| Large cheese pizza and Howie Bread | $19.98 |
| Large cheese pizza, 8 boneless wings and a 2-liter | $27.17 |
| Two subs and two 20 oz sodas | $19.36 |

Totals are worked out from the listed prices. Delivery fees and tips are extra.

## How Hungry Howie's compares

A large cheese pizza at $14.99 is about $1 to $2 cheaper than Domino's regular large cheese price ($15.99 to $16.99 at three stores in October 2026), but both chains sell far below menu price with deals. See [cheapest pizza deals](/cheapest-pizza-deals/), [Domino's menu prices](/dominos-menu-prices/), [Pizza Hut menu prices](/pizza-hut-menu-prices/) and [Little Caesars menu prices](/little-caesars-menu-prices/).
""")

# ---------------- McDonald's deals ----------------
page("mcdonalds-deals",
"McDonald's deals: a burger, small fries, chicken nuggets and a soft drink on a tray (illustrative photo)",
"McDonald's Deals Today: $5 Meal Deal, $2 Breakfast and Free Fries",
"McDonald's deals",
"McDonald's deals for late December 2026: $5 McChicken and $6 McDouble Meal Deals, $4 breakfast, the Under $3 menu and app offers that now run to March 31, 2027.",
"Deals and comparisons",
"McDonald's current deals are the $5 McChicken Meal Deal, the $6 McDouble Meal Deal, the $4 Breakfast Meal Deal, a $5 Sausage McMuffin with Egg Meal and the Under $3 menu (mcdonalds.com, checked December 27, 2026). In the app, Rewards members get a $2 breakfast sandwich and free medium fries with a $1 purchase once a week through March 31, 2027.",
[("What is the McDonald's $5 Meal Deal?","In December 2026 it is the McChicken Meal Deal: a McChicken, 4-piece Chicken McNuggets, small fries and a small soft drink for $5. The McDouble version is $6. Both are limited time and can cost more at some restaurants."),
 ("Does McDonald's still have the free fries deal?","Yes. McDonald's deals page on December 27, 2026 showed free medium fries with any purchase of $1 or more for Rewards members, once a week, extended to March 31, 2027. First-time app users also get free large fries on a $1 purchase."),
 ("Is the $8 Big Mac Meal still available?","Not nationally. MenuXP found the $8 Big Mac Meal on McDonald's deals page on October 2, 2026 but not on November 2, and the $8 Quarter Pounder with Cheese Meal was there on November 26 but gone by December 4."),
 ("Do McDonald's deals work on delivery?","No. McDonald's says McValue meal deals and app offers are not valid on McDelivery, so order at the counter, drive thru or for pickup in the app."),
 ("What is on the McDonald's Under $3 menu?","At breakfast: Sausage McMuffin, Sausage Biscuit, Sausage Burrito, hash browns and a medium Premium Roast coffee. Later in the day: McDouble, McChicken, 4-piece McNuggets, small fries and a soft drink. Prices vary by store.")],
[MCD_DEALS,MX_MCD,MCD_PR],
"""
McDonald's runs its deals through the McValue menu and the McDonald's app. The list below is from McDonald's own deals page as checked on December 27, 2026, with dates from MenuXP's tracking of that page. McDonald's says prices and participation vary, and meal deals may cost more at some restaurants.

## McDonald's meal deals right now

"""+table([("McChicken Meal Deal: McChicken, 4-piece McNuggets, small fries, small drink","$5"),("McDouble Meal Deal: McDouble, 4-piece McNuggets, small fries, small drink","$6"),("Breakfast Meal Deal: Sausage McMuffin or Sausage Biscuit, hash browns, small Premium Roast coffee","$4"),("Sausage McMuffin with Egg Meal","$5"),("Under $3 Menu items","under $3 each")],("Deal","Price"))+"""

All five are limited time offers. The McChicken and McDouble Meal Deals were confirmed on the deals page on December 27, 2026, and the $5 Sausage McMuffin with Egg Meal was back on the page on December 13 after dropping off on December 4.

## McDonald's app deals

You need a McDonald's Rewards account in the app for these:

| App offer | Terms | Ends |
| --- | --- | --- |
| $2 breakfast sandwich | One listed sandwich, such as an Egg McMuffin or Sausage, Egg and Cheese McGriddles, once a week | March 31, 2027 |
| Free medium fries | With any purchase of $1 or more, once a week | March 31, 2027 |
| Free large fries for new app users | On your first app purchase of $1 or more, once | End of the month |

Both weekly offers were due to end on December 31, 2026 and were extended to March 31, 2027.

## Deals that have ended

| Deal | Last seen on McDonald's deals page |
| --- | --- |
| $8 Big Mac Meal | October 2, 2026 (gone by November 2) |
| $8 Quarter Pounder with Cheese Meal | November 26, 2026 (gone by December 4) |
| Free Snack Wrap for new app users | November 2026, replaced by free large fries |

## How to get the best McDonald's deal

1. **One person, lunch or dinner:** the $5 McChicken Meal Deal is the cheapest full meal.
2. **Breakfast:** the $2 app sandwich beats the $4 Breakfast Meal Deal if you only want a sandwich.
3. **Fries with anything:** use the weekly free medium fries with a $1 purchase.
4. **Skip delivery for deals:** McValue and app deals do not apply on McDelivery.

Regular prices for the Big Mac and other items are on our [McDonald's menu prices](/mcdonalds-menu-prices/) page. Comparing chains? See [Wendy's vs McDonald's prices](/wendys-vs-mcdonalds-prices/), [Burger King vs McDonald's prices](/burger-king-vs-mcdonalds-prices/), [McDonald's breakfast hours](/mcdonalds-breakfast-hours/) and this week's [fast food deals](/fast-food-deals-this-week/).
""")

# ---------------- Fast food open New Year's Day ----------------
page("fast-food-open-new-years-day",
"Fast food open on New Year's Day: a drive thru lane at dusk with lit menu boards and a car waiting (illustrative photo)",
"Fast Food Open on New Year's Day 2027: Chick-fil-A, McDonald's and More",
"Open New Year's Day",
"Which fast food places are open on New Year's Day 2027 (Friday, Jan 1) and New Year's Eve: Chick-fil-A, Taco Bell, McDonald's, Wingstop, Starbucks and others.",
"Deals and comparisons",
"Most fast food chains are open on New Year's Day, Friday January 1, 2027, but many stores open late or close early. Chick-fil-A says its US restaurants are open on New Year's Eve and New Year's Day unless the holiday is a Sunday, Wingstop keeps regular hours, and McDonald's, Taco Bell and Starbucks are open at most stores. Check your store's hours in the chain's app.",
[("Is Chick-fil-A open on New Year's Day 2027?","Yes. Chick-fil-A says US restaurants are open on New Year's Day and New Year's Eve unless the holiday falls on a Sunday, and January 1, 2027 is a Friday. Some restaurants may have limited hours, so check the Chick-fil-A app."),
 ("Is McDonald's open on New Year's Day?","Most McDonald's restaurants are open. A McDonald's spokesperson told USA Today on January 1, 2026 that restaurants are open on New Year's Day and hours vary by location. Most stores are franchised, so check the McDonald's app for yours."),
 ("Is Wingstop open on New Year's Eve and New Year's Day?","Yes. QSR Magazine reported on December 16, 2026 that Wingstop restaurants will keep regular hours on New Year's Eve and New Year's Day. Its 30 wings for $30 deal runs on December 31 and January 3."),
 ("Is Starbucks open on New Year's Day?","Starbucks says you'll usually find most of its coffeehouses open on New Year's Day, with hours that can differ from normal. Use the store locator in the Starbucks app."),
 ("Are fast food restaurants open on New Year's Eve?","Yes, the big chains are open on Thursday, December 31, 2026, but many stores close earlier than usual in the evening and some 24-hour stores close for part of the night.")],
[CFA_NYD,TB_NYD,QSR_WS,MX_NYD,MX_HOL],
"""
New Year's Day 2027 falls on a Friday and New Year's Eve on Thursday, December 31, 2026. Nearly every big fast food chain is open on both days, but almost all stores are franchised and set their own holiday hours. Here is what each chain has said, with the source for each line.

## Which fast food restaurants are open on New Year's Day 2027?

| Chain | New Year's Day, Jan 1 | Source |
| --- | --- | --- |
| Chick-fil-A | Open, may have limited hours | Chick-fil-A customer support page |
| Taco Bell | Open; hours vary by store | Taco Bell help center, as reported by MenuXP |
| Wingstop | Open, regular hours | QSR Magazine, Dec 16, 2026 |
| McDonald's | Open at most stores, hours vary | McDonald's spokesperson to USA Today, Jan 1, 2026 |
| Starbucks | Most stores open, hours vary | Starbucks holiday hours page, as reported by MenuXP |
| Wendy's, Burger King, Popeyes, KFC, Dairy Queen | Many stores open, set by each franchisee | No 2027 statement from the chain |

No major fast food chain has said it will close all its restaurants on January 1. If a chain has not published holiday hours, the safest check is the store page in the chain's app or locator, which shows special hours.

## Is Chick-fil-A open on New Year's Eve and New Year's Day?

Yes. Chick-fil-A's own support page says US restaurants "are open on New Year's Day and New Year's Eve (unless the holiday falls on a Sunday)" and that they may have limited operating hours. Because both days fall on weekdays this year, Chick-fil-A is open on both. Chick-fil-A's peppermint drinks are also due to stay on the menu through January 2, 2027, while supplies last.

## New Year's Eve hours

The big chains are open on Thursday, December 31, but expect earlier closing at many stores, often in the evening. Wingstop is one of the few chains with a published plan: regular hours on both days, with its **30 wings for $30** deal (classic or boneless, up to three flavors, $36 in Alaska and Hawaii) at participating US stores on December 31 and January 3, in store, for carryout and for delivery ordered on Wingstop.com or the app.

## New Year deals and holiday items ending soon

| Chain | Offer or item | Ends |
| --- | --- | --- |
| Wingstop | 30 wings for $30 | Thursdays and Sundays through January 3, 2027 |
| Chick-fil-A | Peppermint Chip Milkshake and Peppermint Cream Cold Brew | January 2, 2027 |
| Dairy Queen | Cookie Swap Blizzards | January 3, 2027 |
| Krispy Kreme | Holiday doughnuts | January 4, 2027 |
| McDonald's | Free medium fries and $2 breakfast sandwich in the app | March 31, 2027 |

Dates for Chick-fil-A, Dairy Queen and Krispy Kreme are from MenuXP's holiday menu tracker (updated December 27, 2026). McDonald's app offers are on [McDonald's deals](/mcdonalds-deals/).

## Tips for eating out on January 1

1. **Check the app, not the sign.** Holiday hours are posted in each chain's app and store locator.
2. **Expect a late start.** Breakfast may start later at some stores after a busy New Year's Eve.
3. **Use deals that work all week.** Taco Bell's Luxe Boxes and McDonald's Meal Deals are not tied to a weekday. See [fast food deals this week](/fast-food-deals-this-week/).

Planning a meal at home instead? Try these [New Year's Day dinner ideas](https://dinnerideas.click/new-years-day-dinner-ideas/). More on breakfast: [McDonald's breakfast hours](/mcdonalds-breakfast-hours/).
""")

# ---------------- Cheapest pizza deals ----------------
page("cheapest-pizza-deals",
"Cheapest pizza deals: several pizza boxes open on a table with pepperoni and cheese pizzas (illustrative photo)",
"Cheapest Pizza Deals: Domino's, Pizza Hut, Little Caesars Compared",
"Cheapest pizza deals",
"Cheapest pizza deals compared for late December 2026: Domino's $6.99 and $7.99 deals, Pizza Hut $7 menu, Little Caesars, Papa Johns and Hungry Howie's prices.",
"Deals and comparisons",
"The cheapest large pizza from a big chain is usually Little Caesars, with a Classic large pepperoni reported at $6.79 in 2026. Domino's is next with a $7.99 carryout large 1-topping pizza (dominos.com, December 19, 2026), then Papa Johns' $8.99 carryout large (reported November 2026). Pizza Hut's best value is the $7 Deal Lover's Menu. Prices vary by store.",
[("Which pizza chain is cheapest?","For a single large pizza, Little Caesars is usually cheapest: a Classic large pepperoni was reported at $6.79 in January 2026. With deals, Domino's $7.99 carryout large 1-topping is close behind."),
 ("What is the cheapest Domino's deal?","The $6.99 Mix and Match deal when you pick 2 or more eligible items (the list varies by store), from dominos.com/deals checked December 19, 2026. The $7.99 Weeklong Carryout deal gets a large 1-topping pizza."),
 ("What is the cheapest deal at Pizza Hut?","The $7 Deal Lover's Menu, where you pick 2 or more items for $7 each, and the My Hut Box from $6.99, both read on pizzahut.com. Prices can be higher in some areas."),
 ("Is delivery more expensive than carryout?","Usually yes. Domino's and Papa Johns' cheapest large pizza deals are for carryout, and delivery adds a fee and a tip. Pick up to get the deal price.")],
[MX_DOM,MX_PH,LC_PR,LC_NB,PJ_EDD,MX_HH,DOM_LIG,PH_TB],
"""
Pizza chains rarely charge menu price: almost everyone pays a deal price. Here are the cheapest national pizza deals from each big chain, with the source and date for every price. Deals change often, and franchised stores can charge more.

## Cheapest large pizza by chain

| Chain | Cheapest large pizza | Source and date |
| --- | --- | --- |
| Little Caesars | Classic large pepperoni, $6.79 | Reported, January 2026 |
| Domino's | Large 1-topping, carryout, $7.99 | dominos.com/deals, Dec 19, 2026 |
| Papa Johns | Large 1-topping, carryout, $8.99 | Eat Drink Deals, Nov 2026 |
| Hungry Howie's | Large 14 inch cheese, $14.99 menu price | hungryhowies.com, Nov 17, 2026 |
| Pizza Hut | No large pizza deal; medium Stuffed Crust 1-topping $10 on the Throwback Value Menu | pizzahut.com |

Little Caesars' limited-time Cheesy Garlic Pepperoni large at $6.99 ended on December 27, 2026, according to the company's November release.

## Best pizza deals for two or more people

| Deal | Price | What you get |
| --- | --- | --- |
| Domino's Mix and Match | $6.99 each, pick 2 or more | Eligible items, list varies by store |
| Domino's medium specialty pizzas | $9.99 each, 2 or more | Medium specialty pizzas |
| Domino's Perfect Combo | $19.99 | 2 medium 1-topping pizzas (or 2 Dominos) and 2 orders of 16-piece Bread Bites |
| Pizza Hut $7 Deal Lover's Menu | $7 each, pick 2 or more | Pizzas, wings, pasta and sides |
| Pizza Hut Big Dinner Box | from $19.99 | 2 medium 1-topping pizzas, 5 breadsticks, 8 boneless wings |

Pizza Hut's holiday Triple Treat Box from $21.99 was reported to end on December 28, 2026.

## Regular large pizza prices (without deals)

| Chain | Large cheese or 1-topping | Source and date |
| --- | --- | --- |
| Domino's | $15.99 to $16.99, cheese | Three store menus, Oct 2026 |
| Hungry Howie's | $14.99, cheese | hungryhowies.com, Nov 2026 |
| Pizza Hut | about $16.99, 1-topping | Our Pizza Hut page, Oct 2026 |

Deals save about half: a Domino's large 1-topping costs $7.99 on carryout against $15.99 or more for a large cheese at menu price.

## How to pay the least for pizza

1. **Carry out.** The cheapest large pizza deals at Domino's and Papa Johns are carryout only.
2. **Order two or more.** Mix and match deals at Domino's and Pizza Hut need at least two items.
3. **Check local coupons.** Hungry Howie's and Papa Johns stores run their own codes on top of national prices.
4. **Skip the extras.** Dipping sauces and 2-liters add $1 to $4 each.

Full menus: [Domino's deals](/dominos-deals/), [Pizza Hut deals](/pizza-hut-deals/), [Little Caesars menu prices](/little-caesars-menu-prices/), [Papa Johns menu prices](/papa-johns-menu-prices/), [Hungry Howie's menu prices](/hungry-howies-menu-prices/) and [Domino's vs Pizza Hut prices](/dominos-vs-pizza-hut-prices/).
""")
