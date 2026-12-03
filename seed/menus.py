import json, os
D='/home/claude/niche-sites/sites/menuprices/content/'
def tbl(head, rows):
    out='| '+' | '.join(head)+' |\n| '+' | '.join(['---']*len(head))+' |\n'
    for r in rows: out+='| '+' | '.join(r)+' |\n'
    return out
def page(slug,title,listTitle,desc,cat,answer,faq,sources,body):
    fm={'title':title,'listTitle':listTitle,'description':desc,'category':cat,'featured':False,'answer':answer,'faq':[{'q':q,'a':a} for q,a in faq],'sources':[{'title':t,'url':u} for t,u in sources],'date':'2026-12-02'}
    y='---\n'
    for k,v in fm.items():
        if k in ('faq','sources'):
            y+=k+':\n'
            for it in v:
                ks=list(it.keys()); y+=f'  - {ks[0]}: {json.dumps(it[ks[0]])}\n    {ks[1]}: {json.dumps(it[ks[1]])}\n'
        elif isinstance(v,bool): y+=f'{k}: {str(v).lower()}\n'
        elif k=='date': y+=f'{k}: {v}\n'
        else: y+=f'{k}: {json.dumps(v)}\n'
    y+='---\n\n'+body.strip()+'\n'
    open(D+slug+'.md','w').write(y)

# McDonald's
page('mcdonalds-menu-prices',"McDonald's Menu Prices 2026: Big Mac, McValue Deals and Meals","McDonald's",
"McDonald's menu prices in 2026: what a Big Mac and Big Mac Meal cost, the McValue Under $3 menu, the $5 Meal Deal and why the same burger costs more at some stores.",
'Burger chains',
"A Big Mac costs about $6.22 on average in the US (The Economist's Big Mac Index, July 2026), but single stores range from about $4.79 to $7.19. A Big Mac Meal runs about $8.99 to $10.79. McValue deals include an Under $3 menu, a $4 breakfast Meal Deal and lunch and dinner Meal Deals from $5.",
[("How much is a Big Mac in 2026?","About $6.22 on average in the US according to The Economist's Big Mac Index (July 2026). Individual stores we found ranged from $4.79 to $7.19."),
 ("How much is a Big Mac Meal?","$8.99 and $10.79 at two stores checked in 2026. McDonald's ran an $8 Big Mac Meal for a limited time in autumn 2026, but it had ended by late October."),
 ("Does McDonald's set one price for every store?","No. McDonald's says franchisees independently set their menu prices, so the same item can cost more two miles away."),
 ("What is on the McDonald's $5 Meal Deal?","A McDouble or McChicken with a 4-piece Chicken McNuggets, small fries and a small soft drink. McDonald's says these start at $5 and run for a limited time.")],
[("MenuXP: How much is a Big Mac? (Dec 2026)","https://www.menuxp.com/blog/big-mac-price"),
 ("MenuXP: McDonald's value menu, checked November 26, 2026","https://www.menuxp.com/blog/mcdonalds-value-menu"),
 ("McDonald's: How McDonald's sets prices (October 2026)","https://corporate.mcdonalds.com/corpmcd/our-stories/article/how-mcdonalds-sets-prices.html"),
 ("Mashed: What a Big Mac cost in 2000 compared to 2026","https://mashed.com/2192511/mcdonalds-big-mac-cost")],
f"""
McDonald's does not publish one national price list. Franchisees set their own prices, so the numbers below are real store prices and averages, with the source for each.

## Big Mac price

{tbl(['What','Price','Source'],[['US average Big Mac','$6.22','The Economist Big Mac Index, July 2026'],['Big Mac at one sample store','$4.79','MenuXP menu data, 2026'],['Big Mac at another store','$7.19','MenuXP, June 30, 2026'],['Big Mac Meal (medium fries and drink)','$8.99 to $10.79','Same two stores']])}
A Reuters check in September 2026 found a Big Mac at $5.69 at one company-run store in Fresno, California, and $6.89 at another two miles away.

## Popular items at one sample store

These are prices at one McDonald's in MenuXP's menu data. Many stores charge more.

{tbl(['Item','Price'],[['Hamburger','$1.99'],['Cheeseburger','$2.09'],['McDouble','$2.59'],['McChicken','$3.09'],['10-piece Chicken McNuggets','$4.89'],['Quarter Pounder with Cheese','$5.19'],['Egg McMuffin','$4.19'],['Medium fries','$3.59'],['Quarter Pounder with Cheese Meal','$8.59'],['Hamburger Happy Meal','$4.19']])}
## McValue deals

McDonald's value menu is called McValue. As of November 26, 2026 it had four parts:

- **Under $3 Menu.** Breakfast: Sausage McMuffin, Sausage Biscuit, Sausage Burrito, Hash Browns, medium coffee. Lunch and dinner: McDouble, McChicken, 4-piece McNuggets, small fries, medium soft drink.
- **$4 breakfast Meal Deal.** Sausage McMuffin or Sausage Biscuit with hash browns and a small coffee.
- **Meal Deals from $5.** McDouble or McChicken with 4 McNuggets, small fries and a small Coca-Cola.
- **App deals.** A $2 breakfast sandwich once a week and free medium fries with a $1 purchase, both through December 31, 2026, for Rewards members. An $8 Quarter Pounder with Cheese Meal was also listed in the app.

Each store sets its own price, even on the Under $3 menu, and McValue deals do not work with McDelivery.

## How to pay less at McDonald's

1. Order a Meal Deal instead of a regular combo. It adds nuggets and usually costs less.
2. Open the app once a week for the rotating deal.
3. Skip delivery apps. Their menu prices are higher than at the counter, and McValue deals are excluded.

Related: [Burger King menu prices](/burger-king-menu-prices/), [Wendy's menu prices](/wendys-menu-prices/) and [In-N-Out menu prices](/in-n-out-menu-prices/).
""")

# Burger King
page('burger-king-menu-prices',"Burger King Menu Prices 2026: Whopper, Meals and Cheapest Cities","Burger King",
"Burger King menu prices in 2026 from its own online menu in 60 US cities: Whopper, Double Whopper, Whopper Jr. and meal prices, plus where a Whopper is cheapest.",
'Burger chains',
"A Whopper costs $5.29 to $8.49 in the US and $6.19 at a typical store, based on Burger King's own online menu in 60 cities (November 2026). A medium Whopper meal is typically $10.99. Royal Perks members can get a Whopper for $3.98 on Wednesdays at participating stores.",
[("How much is a Whopper in 2026?","$5.29 to $8.49 depending on the store, and $6.19 at a typical store, from Burger King's online menu in 60 US cities."),
 ("Where is a Whopper cheapest?","In the sample, Tulsa, Oklahoma ($5.29), Shreveport, Louisiana and Raleigh, North Carolina ($5.59). San Jose, California was highest at $8.49."),
 ("How much is a Whopper meal?","Typically $9.99 small, $10.99 medium and $11.69 large. Across stores a medium runs $9.39 to $13.79."),
 ("What is Whopper Wednesday?","On Wednesdays, Royal Perks members can get a Whopper for $3.98 in the BK app at participating stores. Check the Offers tab before you order.")],
[("MenuXP: Whopper price and Whopper Wednesday (Dec 2026)","https://www.menuxp.com/blog/whopper-price"),
 ("Mashed: What a Whopper cost in 2000 vs 2026","https://www.mashed.com/2243596/burger-king-whopper-cost-2000-vs-2026/")],
f"""
Burger King stores set their own prices. These numbers come from Burger King's own online menu, read by MenuXP for one store in each of 60 US cities between August and November 16, 2026.

## Whopper prices

{tbl(['Item','Typical store','Range across 60 cities'],[['Whopper Jr.','$3.69','$2.89 to $4.79'],['Whopper','$6.19','$5.29 to $8.49'],['Impossible Whopper','$7.29','$6.49 to $9.29'],['Double Whopper','$7.99','$6.79 to $10.19'],['Texas Double Whopper','$9.36','$7.99 to $11.79']])}
## Whopper meal prices

A meal adds fries and a drink.

{tbl(['Meal size','Typical store','Range'],[['Small','$9.99','$8.69 to $12.99'],['Medium','$10.99','$9.39 to $13.79'],['Large','$11.69','$10.09 to $14.59']])}
## Cheapest and most expensive cities

{tbl(['City','Whopper','Medium Whopper meal'],[['Tulsa, OK','$5.29','$9.39'],['Shreveport, LA','$5.59','$10.39'],['Raleigh, NC','$5.59','$11.94'],['Chicago, IL','$6.19','$11.19'],['Houston, TX','$6.19','$10.29'],['Queens, NY','$7.89','$11.89'],['Los Angeles, CA','$7.99','$12.49'],['San Jose, CA','$8.49','$13.79']])}
## Ways to pay less

- **Whopper Wednesday:** $3.98 Whopper for Royal Perks members at participating stores.
- **$5 Duo:** two items from a list that includes the Whopper Jr., about $5 to $6 depending on the store.
- **Skip the large:** going from a medium to a large meal adds about 70 cents at a typical store.

Related: [McDonald's menu prices](/mcdonalds-menu-prices/) and [Wendy's menu prices](/wendys-menu-prices/).
""")

# Wendy's
page('wendys-menu-prices',"Wendy's Menu Prices 2026: Baconator, Dave's Single and Combos","Wendy's",
"Wendy's menu prices in 2026 from its own online ordering menu in 14 cities: Baconator, Son of Baconator, combos, Baconator Fries and Breakfast Baconator, plus current deals.",
'Burger chains',
"A Baconator costs $7.79 to $9.99 and $8.49 at a typical Wendy's, and a Baconator Combo $11.99 to $14.99, based on Wendy's online menu in 14 cities (November 2026). Wendy's also ran a $7.99 Dave's Single combo for a limited time from October 19, 2026.",
[("How much is a Baconator?","$7.79 to $9.99 at the 14 stores checked in November 2026, and $8.49 at a typical store. Houston was cheapest and New York City most expensive."),
 ("How much is a Baconator Combo?","$11.99 to $14.99. The combo adds $4 to $5 to the sandwich depending on the store."),
 ("Is there a $7.99 Dave's Single combo?","Yes, for a limited time from October 19, 2026: a Dave's Single, small fries and a small drink for $7.99 at participating US restaurants."),
 ("How much is a Breakfast Baconator?","$4.49 to $5.99, and $5.19 at a typical store, in November 2026.")],
[("MenuXP: Wendy's Baconator price and combo cost (Dec 2026)","https://www.menuxp.com/blog/wendys-baconator-price"),
 ("Wendy's: $7.99 Dave's Single Combo press release (Oct 19, 2026)","https://www.franchising.com/news/20261019_fresh_beef_fresh_deal_wendys_debuts_the_799_daves_single_combo_meal.html"),
 ("Wendy's: Biggie Deals menu","https://www.irwendys.com/news/news-details/2026/Wendys-Introduces-New-Biggie-Deals-Menu-starting-at-4/")],
f"""
Wendy's prices differ by store. The prices below come from Wendy's own online ordering menu, read for one store in each of 14 cities on November 2, 2026.

## Baconator prices

{tbl(['Item','Typical store','Range'],[['Baconator','$8.49','$7.79 to $9.99'],['Baconator Combo','','$11.99 to $14.99'],['Son of Baconator','$6.49','$5.99 to $7.59'],['Son of Baconator Combo','','$9.89 to $11.99'],['Baconator Fries','$4.19','$3.59 to $5.29'],['Breakfast Baconator','$5.19','$4.49 to $5.99']])}
## Baconator price by city

{tbl(['City','Baconator','Baconator Combo','Son of Baconator'],[['Houston','$7.79','$12.69','$5.99'],['Columbus','$7.89','$11.99','$5.99'],['Atlanta','$7.99','$11.99','$6.19'],['Chicago','$7.99','$11.99','$6.49'],['Las Vegas','$8.49','$13.49','$6.49'],['Seattle','$8.49','$12.99','$7.29'],['Philadelphia','$9.09','$13.39','$7.59'],['San Diego','$9.59','$14.19','$7.39'],['New York City','$9.99','$14.99','$6.89']])}
## Current deals

- **$7.99 Dave's Single Combo:** a Dave's Single, small Hot & Crispy fries and a small drink, for a limited time from October 19, 2026.
- **Biggie Deals:** Wendy's value bundles start at $4. Prices may be higher in Alaska, California, Hawaii and on delivery apps.

Related: [Burger King menu prices](/burger-king-menu-prices/) and [McDonald's menu prices](/mcdonalds-menu-prices/).
""")

# KFC
page('kfc-menu-prices',"KFC Menu Prices 2026: Bucket Prices for 8, 12 and 16 Pieces","KFC",
"KFC menu prices in 2026 from its own online menu in 60 US cities: 8, 12 and 16 piece bucket prices, meals, tenders, the $11 drumstick bucket and the $10 Bucket of the Day.",
'Chicken chains',
"An 8-piece KFC bucket costs $17.99 to $27.49 and $20.99 at a typical store, a 12-piece typically $28.99 and a 16-piece typically $36.49, based on KFC's online menu in 60 US cities (October 2026). The 8-piece Drumstick & Thigh Bucket is $11 everywhere it is sold.",
[("How much is an 8-piece bucket at KFC?","Typically $20.99, with a range of $17.99 in Wichita, Kansas to $27.49 in San Francisco."),
 ("How much is a 16-piece bucket?","Typically $36.49 for chicken only, and $30.99 to $42.99 across stores. A 16-piece meal is typically $49.49."),
 ("What is the cheapest KFC bucket?","The 8-piece Drumstick & Thigh Bucket at $11, or the 10-piece Wings Only and Popcorn Chicken Bucket from $10."),
 ("Is the 16-piece bucket better value?","Per piece, yes: about $2.28 a piece versus $2.62 for an 8-piece at a typical store. It only saves money if you will eat all 16.")],
[("MenuXP: KFC bucket prices by size (Dec 2026)","https://www.menuxp.com/blog/kfc-bucket-prices"),
 ("MenuXP: KFC $10 Bucket of the Day","https://www.menuxp.com/blog/kfc-bucket-of-the-day"),
 ("Chowhound: What a KFC bucket cost in the 1960s vs 2026","https://www.chowhound.com/2182175/how-much-kfc-chicken-cost-1960s-vs-2026/")],
f"""
KFC has no single bucket price. These numbers come from KFC's own online menu, read by MenuXP for one store in each of 60 US cities on October 2, 2026.

## Bucket prices

{tbl(['Bucket','Typical store','Range'],[['8 pc. chicken only','$20.99','$17.99 to $27.49'],['12 pc. chicken only','$28.99','$23.99 to $35.99'],['16 pc. chicken only','$36.49','$30.99 to $42.99'],['8 pc. tenders only','','$15.99 to $26.99'],['12 pc. tenders only','','$23.99 to $34.99'],['16 pc. tenders only','','$30.99 to $42.99'],['8 pc. Drumstick & Thigh Bucket','$11.00','same everywhere'],['10 pc. wings only','','$10.00 to $15.00'],['Popcorn Chicken Bucket','','$10.00 to $14.99']])}
## Bucket meals

A meal adds sides and biscuits.

{tbl(['Meal','Typical store','Range'],[['8 pc. Chicken Meal','$29.99','$20.00 to $38.29'],['12 pc. Chicken Meal','$39.69','$35.29 to $52.19'],['16 pc. Chicken Meal','$49.49','$45.49 to $66.49'],['Build-A-Bucket (8 pc. with sides)','$20.00','$20.00 to $25.00']])}
## Cost per piece

{tbl(['Size','Typical per piece'],[['8 pieces','$2.62'],['12 pieces','$2.42'],['16 pieces','$2.28']])}
## Ways to pay less

- **$10 Bucket of the Day:** KFC runs a different $10 bucket each weekday. Check the app for today's.
- **Build-A-Bucket:** $20 at most stores and comes with sides, often less than an 8-piece chicken-only bucket.
- **Drumstick & Thigh Bucket:** $11 for 8 pieces of dark meat.

Related: [Popeyes menu prices](/popeyes-menu-prices/), [Chick-fil-A menu prices](/chick-fil-a-menu-prices/) and [Raising Cane's menu prices](/raising-canes-menu-prices/).
""")

# Popeyes
page('popeyes-menu-prices',"Popeyes Menu Prices 2026: Chicken Sandwich, Tenders and $5 Faves","Popeyes",
"Popeyes menu prices in 2026: the Classic and Spicy Chicken Sandwich, tenders, combos, the $5 Faves menu and the $20 Family Style Meal Deal.",
'Chicken chains',
"A Popeyes Classic or Spicy Chicken Sandwich costs about $4.99 to $6.23 in 2026, 3-piece tenders $4.99 to $7.49 and a 3-piece tenders combo $9.99 to $13.36. Popeyes also lists a $5 Faves menu and a $20 Family Style Meal Deal.",
[("How much is a Popeyes chicken sandwich?","About $4.99 to $6.23 for the Classic or Spicy sandwich in October 2026, depending on the store. A Classic Chicken Sandwich combo was $11.49 at one Los Angeles store."),
 ("What is on the Popeyes $5 Faves menu?","Honey Chicken Biscuit, 3-piece tenders, 2-piece signature chicken with a biscuit, or two regular sides, as listed on popeyes.com in December 2026."),
 ("What is the $20 Family Style Meal Deal?","5 pieces of signature chicken, 5 tenders, 1 large side and 4 biscuits, listed on popeyes.com in December 2026.")],
[("Fast Foods Menu: Popeyes menu prices USA (researched October 2026)","https://fastfoodsmenu.com/popeyes-menu-prices-usa/"),
 ("Popeyes official menu","https://www.popeyes.com/menu"),
 ("Tasting Table: Overpriced Popeyes menu items","https://www.tastingtable.com/2256505/popeyes-overpriced-menu-items-according-to-customers/")],
f"""
Most Popeyes restaurants are franchised, so prices vary. The ranges below were compiled from several menus in October 2026. Deal names come from popeyes.com, checked December 2, 2026.

## Sandwiches and tenders

{tbl(['Item','Price range'],[['Classic Chicken Sandwich','$4.99 to $6.23'],['Spicy Chicken Sandwich','$4.99 to $6.23'],['3 pc. Tenders','$4.99 to $7.49'],['5 pc. Tenders','$7.99 to $9.49']])}
## Combos

{tbl(['Combo','Price range'],[['3 pc. Tenders Combo','$9.99 to $13.36'],['5 pc. Tenders Combo','$11.99 to $15.73'],['2 pc. Chicken Combo','$8.99 to $12.73'],['3 pc. Chicken Combo','$9.99 to $14.23']])}
## Deals on the menu now

- **$5 Faves:** Honey Chicken Biscuit, 3-piece tenders, 2-piece signature chicken and a biscuit, or 2 regular sides.
- **$20 Family Style Meal Deal:** 5 pieces of signature chicken, 5 tenders, a large side and 4 biscuits.
- **Build Your Own Bundle:** pick 3 proteins and 2 regular sides for a set price.

Participation and prices vary by restaurant, so check the Popeyes app.

Related: [KFC bucket prices](/kfc-menu-prices/) and [Chick-fil-A menu prices](/chick-fil-a-menu-prices/).
""")

# Chick-fil-A
page('chick-fil-a-menu-prices',"Chick-fil-A Menu Prices 2026: Sandwiches, Nuggets and Breakfast","Chick-fil-A",
"Chick-fil-A menu prices in 2026: Chicken Sandwich, Spicy and Deluxe, nuggets, waffle fries, breakfast, Frosted Lemonade and milkshakes, with calories for the classics.",
'Chicken chains',
"A Chick-fil-A Chicken Sandwich costs about $5.79 to $8.79 in 2026 depending on the restaurant, an 8-count nuggets $5.95 to $8.85 and waffle fries $1.85 to $2.69. Chick-fil-A restaurants are closed on Sundays.",
[("How much is a Chick-fil-A sandwich in 2026?","About $5.79 to $8.79 for the original Chicken Sandwich, depending on the restaurant (ranges compiled in October 2026)."),
 ("How many calories are in a Chick-fil-A sandwich?","420 calories for the Chick-fil-A Chicken Sandwich and 450 for the Spicy Chicken Sandwich, per Chick-fil-A."),
 ("Is Chick-fil-A open on Sunday?","No. Chick-fil-A restaurants are closed every Sunday.")],
[("Fast Foods Menu: Chick-fil-A menu prices USA (researched October 2026)","https://fastfoodsmenu.com/chick-fil-a-menu-prices-usa/"),
 ("Chick-fil-A: catering entrees and calories","https://www.chick-fil-a.com/catering/entrees"),
 ("Mashed: Is Chick-fil-A overpriced?","https://www.mashed.com/2132321/fast-food-chicken-chain-overpriced-chick-fil-a")],
f"""
Chick-fil-A restaurants set their own prices, and they vary a lot by city. The ranges below were compiled from several menus in October 2026.

## Sandwiches and nuggets

{tbl(['Item','Calories','Price range'],[['Chick-fil-A Chicken Sandwich','420','$5.79 to $8.79'],['Spicy Chicken Sandwich','450','$6.09 to $9.09'],['Chick-fil-A Deluxe Sandwich','','$6.49 to $9.49'],['Grilled Chicken Sandwich','','$7.25 to $10.39'],['Nuggets (8 ct)','250','$5.95 to $8.85'],['Nuggets Meal (8 ct, fries, drink)','','about $11.65']])}
## Sides, drinks and treats

{tbl(['Item','Price range'],[['Waffle Potato Fries','$1.85 to $2.69'],['Mac & Cheese','about $4.95'],['Cobb Salad','$9.99 to $12.35'],['Frosted Lemonade','$5.39 to $5.85'],['Milkshake','$5.49 to $5.95'],['Chocolate Chunk Cookie','$1.89 to $2.15']])}
## Breakfast

Served until 10:30 a.m. at most restaurants.

{tbl(['Item','Price range'],[['Chick-n-Minis (4 ct)','$5.89 to $6.09'],['Chicken Biscuit','$4.79 to $4.85'],['Hash Browns','$1.85 to $2.15']])}
For the exact price at your restaurant, start an order in the Chick-fil-A app.

Related: [Popeyes menu prices](/popeyes-menu-prices/), [KFC bucket prices](/kfc-menu-prices/) and [Raising Cane's menu prices](/raising-canes-menu-prices/).
""")

# Domino's
page('dominos-menu-prices',"Domino's Menu Prices 2026: Pizza Sizes, Wings and Coupon Deals","Domino's",
"Domino's menu prices in 2026 from its own store menus in New York, Houston and Los Angeles: pizza by size, specialty pizzas, wings, sides and the coupon prices most people actually pay.",
'Pizza chains',
"A large hand-tossed cheese pizza at Domino's cost $15.99 to $16.99 and a large specialty pizza $19.99 to $25.99 at stores in New York, Houston and Los Angeles in October 2026. Coupons cut that sharply: carryout 1-topping pizzas were $7.99 each in New York and Houston.",
[("How much is a large pizza at Domino's?","$16.99 in New York and Los Angeles and $15.99 in Houston for a large hand-tossed cheese pizza at menu price (October 23, 2026). A large specialty pizza was $19.99 to $25.99."),
 ("Is the menu price what most people pay?","Usually not. Each store lists coupons, for example carryout 1-topping pizzas for $7.99 each in New York and Houston and any large specialty pizza for $14.99 to $16.99."),
 ("How much are Domino's wings?","8-piece wings were $9.99 to $11.99 and 16-piece $17.99 to $19.99 across the three stores.")],
[("Living in Guatemala: Domino's menu prices in three US cities (read Oct 23, 2026)","https://livinginguatemala.com/dominos-menu-prices-usa/"),
 ("Domino's investor news","https://ir.dominos.com/node/24111")],
f"""
Domino's stores set their own prices. These come from Domino's per-store menu system for one store each in New York (store 3693), Houston (store 6732) and Los Angeles (store 8385), read on October 23, 2026. Prices exclude tax.

## Pizza (menu price)

{tbl(['Pizza','New York','Houston','Los Angeles'],[['Small (10") cheese','$12.99','$10.99','$12.99'],['Medium (12") cheese','$14.99','$13.49','$14.99'],['Large (14") cheese','$16.99','$15.99','$16.99'],['Small specialty','$15.99','$14.99','$19.99'],['Medium specialty','$18.99','$17.99','$22.99'],['Large specialty','$21.99','$19.99','$25.99']])}
## Wings, sides and drinks

{tbl(['Item','New York','Houston','Los Angeles'],[['8-piece wings','$9.99','$10.99','$11.99'],['16-piece wings','$17.99','$17.99','$19.99'],['16-piece bread bites','$6.99','$4.99','$6.99'],['Stuffed Cheesy Bread','$9.49','$8.99','$9.99'],['Chicken Alfredo Pasta','$9.99','$7.99','$9.99'],['Oven-baked sandwich','$9.49','$7.99','$9.99'],['3 Lava Cakes','$8.99','$7.99','$9.99'],['2-liter Coke','$3.49','$3.59','$3.99']])}
## Coupon prices (what most people pay)

{tbl(['Deal','New York','Houston','Los Angeles'],[['Carryout: 1-topping pizza or 8-pc wings, each','$7.99','$7.99','$8.99'],['2+ medium 3-topping pizzas, each','$9.99','$8.99','$9.99'],['Any large specialty pizza','$16.99','$14.99','$16.99'],['2 large 2-topping pizzas, Stuffed Cheesy Bread, 2-liter','$26.99','$26.99','$26.99']])}
Coupons change often and each has its own conditions, so check your store's coupon page before ordering.

Related: [Pizza Hut menu prices](/pizza-hut-menu-prices/).
""")

# Pizza Hut
page('pizza-hut-menu-prices',"Pizza Hut Menu Prices 2026: Pizzas, Melts, Wings and Value Menu","Pizza Hut",
"Pizza Hut menu prices in 2026: large and specialty pizzas, Stuffed Crust, Melts, wings, pasta and sides, plus the Throwback Value Menu with $3 and $10 items.",
'Pizza chains',
"A large Pizza Hut Stuffed Crust pizza costs about $18.99 to $19.99 in 2026 and Lover's pizzas about $18.99 to $20.39. The Throwback Value Menu includes a $10 medium 1-topping Stuffed Crust, a $3 Personal Pan Pizza and $4 breadsticks.",
[("How much is a large pizza at Pizza Hut?","About $16.99 for a large 1-topping hand-tossed pizza and $18.99 to $19.99 for a large Stuffed Crust, from menus checked in October 2026."),
 ("What is on the Pizza Hut Throwback Value Menu?","A $10 medium 1-topping Stuffed Crust pizza, a $3 1-topping Personal Pan Pizza, $4 breadsticks, $4 cinnamon sticks and a $3 Pepsi 2-liter. Prices and participation vary."),
 ("How much is a Pizza Hut Melt?","About $6.99 to $8.39.")],
[("Fast Foods Menu: Pizza Hut menu prices USA (researched October 2026)","https://fastfoodsmenu.com/pizza-hut-menu-prices-usa/"),
 ("Pizza Hut: Throwback Value Menu","https://www.pizzahut.com/c/content/throwback-value-menu"),
 ("Dexerto: Pizza Hut launches Throwback Value Menu (July 2026)","https://www.dexerto.com/food/pizza-hut-launches-throwback-value-menu-with-stuffed-crust-pizza-deal-more-3387403/"),
 ("ThePricer: Pizza Hut menu prices (August 2026)","https://www.thepricer.org/pizza-hut-menu-prices/")],
f"""
Pizza Hut restaurants are franchised and run frequent deals, so prices vary. The ranges below were compiled from menus in October 2026.

## Pizza

{tbl(['Pizza','Price'],[['Medium hand-tossed, 1 topping','about $13.99'],['Large hand-tossed, 1 topping','about $16.99'],['Large Original Pan, 1 topping','about $17.99'],['Large Original Stuffed Crust','$18.99 to $19.99'],["Pepperoni Lover's",'$18.99 to $20.39'],["Meat Lover's",'$19.99 to $20.39'],['Supreme','$18.99 to $20.39']])}
## Melts, wings, pasta and sides

{tbl(['Item','Price range'],[['Melt (Pepperoni, Meat Lover’s, Buffalo Chicken, Chicken Bacon Parm)','$6.99 to $8.39'],['Bone-in wings (8 pc)','$9.99 to $11.29'],['Boneless wings (8 pc)','$9.49 to $11.29'],['Breadsticks','$5.99 to $8.39'],['Chicken Alfredo Pasta','$9.99 to $11.99'],['Cinnamon Sticks','$5.99 to $8.39'],['Pepsi 2-liter','$3.49 to $4.19']])}
## Throwback Value Menu

Launched July 14, 2026 for a limited time at participating locations:

{tbl(['Item','Price'],[['Medium 1-topping Stuffed Crust','$10'],['1-topping Personal Pan Pizza','$3'],['Breadsticks','$4'],['Cinnamon Sticks','$4'],['Pepsi 2-liter','$3']])}
Pizza Hut also runs a $7 Deal Lover's menu in the app and for carryout. Taxes, fees and delivery charges are extra.

Related: [Domino's menu prices](/dominos-menu-prices/).
""")

# Taco Bell
page('taco-bell-menu-prices',"Taco Bell Menu Prices 2026: Crunchwrap, Tacos, Burritos and Luxe Boxes","Taco Bell",
"Taco Bell menu prices in 2026 at one official store menu, plus the Crunchwrap Supreme price range across 8,000+ locations: tacos, burritos, quesadillas, combos and the Luxe Value Menu.",
'Mexican chains',
"A Taco Bell Crunchwrap Supreme costs $5.49 to $7.49 and typically $6.69 across US stores (October 2026). At one Kansas City store, a Crunchy Taco was $2.19, a Beefy 5-Layer Burrito $4.99 and a 3 Crunchy Tacos Combo $9.29.",
[("How much is a Crunchwrap Supreme?","$5.49 to $7.49 depending on the store and typically $6.69, from Taco Bell's own online menu (October 2026). It was $6.59 at a Kansas City store."),
 ("What is on the Luxe Value Menu?","Items around $3 or less, such as the Cheesy Roll Up ($1.69), Spicy Potato Soft Taco ($1.79) and Cheesy Bean and Rice Burrito ($1.99) at the Kansas City store."),
 ("Are Taco Bell prices the same everywhere?","No. Taco Bell says prices and participation vary by restaurant, and delivery prices are higher.")],
[("ThePricer: Taco Bell menu prices, Kansas City store (Sept 2026)","https://www.thepricer.org/taco-bell-menu-prices/"),
 ("MenuXP: Crunchwrap Supreme price (Nov 2026)","https://www.menuxp.com/blog/taco-bell-crunchwrap-supreme-price")],
f"""
There is no single national Taco Bell price list. The table below is one official store menu, Taco Bell at 4101 Broadway Blvd., Kansas City, Missouri (2026 snapshot), so every price is from the same restaurant.

## Luxe Value Menu

{tbl(['Item','Price'],[['Cheesy Roll Up','$1.69'],['Spicy Potato Soft Taco','$1.79'],['Cheesy Bean and Rice Burrito','$1.99'],['Mini Taco Salad','$2.99'],['Beefy Potato Loaded Griller','$2.99']])}
## Tacos and burritos

{tbl(['Item','Price'],[['Crunchy Taco','$2.19'],['Soft Taco','$2.19'],['Nacho Cheese Doritos Locos Taco','$2.99'],['Crunchy Taco Supreme','$3.29'],['Chalupa Supreme','$5.49'],['Cheesy Gordita Crunch','$5.99'],['Bean Burrito','$2.69'],['Beefy 5-Layer Burrito','$4.99'],['Burrito Supreme','$5.99']])}
## Specialties, boxes and combos

{tbl(['Item','Price'],[['Crunchwrap Supreme','$6.59'],['Mexican Pizza','$6.49'],['Chicken Quesadilla','$6.59'],['Nachos BellGrande','$6.99'],['Classic Luxe Box','$6.99'],['Build Your Own Luxe Cravings Box','$8.99'],['3 Crunchy Tacos Combo','$9.29'],['Crunchwrap Supreme Combo','$10.79'],['Large fountain drink','$3.49']])}
## Crunchwrap Supreme across the US

From Taco Bell's own online menu across more than 8,000 locations (October 2026), a Crunchwrap Supreme costs $5.49 to $7.49, typically $6.69. A combo adds about $3.80.

Related: [Chipotle menu prices](/chipotle-menu-prices/).
""")

# Chipotle
page('chipotle-menu-prices',"Chipotle Menu Prices 2026: Burrito and Bowl Prices in Four Cities","Chipotle",
"Chipotle menu prices in 2026 from its own ordering system in Chicago, Houston, Los Angeles and New York: burritos, bowls, tacos, quesadillas, sides and family meals.",
'Mexican chains',
"A Chipotle chicken burrito or bowl cost $9.35 in Chicago, $9.50 in Houston, $10.50 in Los Angeles and $11.50 in New York in October 2026 (pickup price). Steak or barbacoa cost $2 more. A burrito, bowl, three tacos or salad cost the same for the same protein.",
[("How much is a Chipotle bowl?","The same as a burrito: $9.35 to $11.50 with chicken and $11.35 to $13.50 with steak across Chicago, Houston, Los Angeles and New York in October 2026."),
 ("Is a bowl cheaper than a burrito at Chipotle?","No. Chipotle's ordering system prices the burrito, bowl, three tacos and salad the same for a given protein."),
 ("How much is guacamole?","A side of guacamole was $2.95 in all four cities. Chips & guacamole was $4.90 to $5.25."),
 ("Is delivery more expensive?","Yes. In Los Angeles a chicken burrito was $10.50 for pickup and $13.65 on delivery.")],
[("Living in Guatemala: Chipotle menu prices in four US cities (read Oct 23, 2026)","https://livinginguatemala.com/chipotle-menu-prices-usa/"),
 ("MarketWatch: Chipotle CEO on pricing (Feb 2026)","https://www.morningstar.com/news/marketwatch/20260211604/chipotle-ceo-dont-come-to-us-for-dollar-menus")],
f"""
Chipotle prices vary by city. These pickup prices come from Chipotle's ordering system for four restaurants, read on October 23, 2026: Chicago (Jackson), Houston (Theater District), Los Angeles (Bunker Hill) and New York (Fulton Street). Prices exclude tax.

## Burrito, bowl, tacos or salad

The price is the same whichever you choose.

{tbl(['Protein','Chicago','Houston','Los Angeles','New York'],[['Chicken','$9.35','$9.50','$10.50','$11.50'],['Sofritas or Veggie','$9.35','$9.50','$10.50','$11.50'],['Pollo Asado','$9.95','$10.10','$11.10','$12.10'],['Carnitas','$10.10','$10.25','$11.25','$12.25'],['Steak or Barbacoa','$11.35','$11.50','$12.50','$13.50']])}
## Quesadillas and kids

{tbl(['Item','Chicago','Houston','Los Angeles','New York'],[['Chicken Quesadilla','$9.90','$10.05','$11.05','$12.05'],['Steak Quesadilla','$11.90','$12.05','$13.05','$14.05'],['Chicken Kids Quesadilla','$5.15','$5.20','$5.75','$5.80']])}
## Sides and drinks

{tbl(['Item','Chicago','Houston','Los Angeles','New York'],[['Chips','$1.95','$1.95','$2.20','$2.30'],['Chips & Guacamole','$4.90','$4.90','$5.15','$5.25'],['Side of Guacamole','$2.95','$2.95','$2.95','$2.95'],['Single chicken taco','$3.50','$3.50','$3.50','$3.95'],['22 oz soda or iced tea','$3.15','$3.15','$3.20','$3.30']])}
## Family meals

{tbl(['Family meal','Chicago','Houston','Los Angeles','New York'],[['Chicken','$50','$52','$58','$59'],['Steak or Barbacoa','$61','$63','$69','$70']])}
Delivery costs more: in Los Angeles a chicken burrito was $10.50 for pickup and $13.65 on delivery.

Related: [Taco Bell menu prices](/taco-bell-menu-prices/).
""")

# Subway
page('subway-menu-prices',"Subway Menu Prices 2026: Footlong and 6-Inch Prices, Value Menu","Subway",
"Subway menu prices in 2026: 6-inch and Footlong prices for the Italian B.M.T., Turkey, Meatball Marinara, Steak & Cheese and more, plus the Fresh Value Menu with entrees under $5.",
'Sandwich chains',
"A Subway Footlong costs about $8 to $14 in 2026 depending on the sub and the store. A Footlong Italian B.M.T. runs about $9.49 to $10.99. Subway's Fresh Value Menu, launched April 28, 2026, has 15 entrees under $5.",
[("How much is a Footlong at Subway?","Roughly $8 to $14 depending on the sandwich and store. An Italian B.M.T. Footlong is about $9.49 to $10.99, a Turkey Breast Footlong $8.49 to $10.99."),
 ("Does Subway have a value menu?","Yes. The Fresh Value Menu launched nationwide on April 28, 2026 with 15 entrees under $5. Participation may vary."),
 ("Why do Subway prices vary so much?","Subway restaurants are independently owned franchises and set their own prices.")],
[("Fast Foods Menu: Subway menu prices USA (researched October 2026)","https://fastfoodsmenu.com/subway-menu-prices-usa/"),
 ("Subway newsroom: Fresh Value Menu (April 28, 2026)","https://newsroom.subway.com/2026-04-28-Subway-R-Introduces-Its-First-Ever-Value-Menu-with-15-Entrees-Under-5"),
 ("Tasting Table: The sandwich chain that costs too much now","https://www.tastingtable.com/2110506/sandwich-chain-costs-too-much-subway")],
f"""
Subway prices depend heavily on location because every restaurant is a franchise. The ranges below were compiled from menus in October 2026.

## Classic subs

{tbl(['Sub','6-inch','Footlong'],[['Italian B.M.T.','$6.99','$9.49 to $10.99'],['Turkey Breast','$5.99 to $6.99','$8.49 to $10.99'],['Meatball Marinara','$5.99 to $8.89','$8.49 to $13.99'],['Spicy Italian','$6.99','about $9.49'],['Tuna','$6.49','about $8.99'],['Veggie Delite','$5.49','about $7.99'],['Steak & Cheese','$7.49','$9.99 to $12.49'],['Subway Club','$7.99','about $12.99'],['Chicken & Bacon Ranch','$8.49','about $13.99']])}
Tasting Table found a Footlong Italian B.M.T. at $9.40 to $11 across US locations.

## Fresh Value Menu

Launched nationwide on April 28, 2026 with 15 entrees under $5. Participation and prices may vary by restaurant.

## Ways to pay less

- Check the Sub of the Day in the app.
- Use Subway MVP Rewards for points on every order.
- Order pickup in the app rather than through a delivery service.
""")

# Starbucks
page('starbucks-menu-prices',"Starbucks Menu Prices 2026: Latte, Cold Brew and Drink Sizes","Starbucks",
"Starbucks prices in 2026: what a grande latte, cold brew and Pumpkin Spice Latte cost, how Tall, Grande, Venti and Trenta compare, and why Starbucks prices differ by store.",
'Coffee and donuts',
"A grande Starbucks cold brew or iced coffee costs about $4.95 in 2026, and a hot grande Pumpkin Spice Latte about $6.66 on average across US cities. Prices vary by store, and Starbucks shows exact prices only in its app.",
[("How much is a grande at Starbucks?","It depends on the drink. A grande cold brew or iced coffee is about $4.95, and a grande Pumpkin Spice Latte averaged $6.66 in 2026."),
 ("What are the Starbucks cup sizes?","Short 8 oz, Tall 12 oz, Grande 16 oz, Venti 20 oz hot or 24 oz cold, and Trenta 30 oz for some cold drinks."),
 ("Why are Starbucks prices not on its website?","Starbucks sets prices by store and region and shows them in the app once you pick a store.")],
[("Money: Pumpkin Spice Latte price in 2026","https://money.com/pumpkin-spice-latte-cost-increase"),
 ("Chowhound: Starbucks drinks for $5 or less in 2026","https://www.chowhound.com/2177489/starbucks-drinks-five-under/")],
f"""
Starbucks does not list prices on its website. They are set by store and shown in the Starbucks app after you choose a location, so we only list prices we could source.

## Drink prices we could confirm

{tbl(['Drink (grande)','Price','Source'],[['Cold Brew','about $4.95','Chowhound, 2026'],['Iced Coffee','about $4.95','Chowhound, 2026'],['Pumpkin Spice Latte (hot)','$6.66 average','Money, 2026 (up from $6.50 in 2025)']])}
## Cup sizes

{tbl(['Size','Ounces'],[['Short','8 oz (hot only)'],['Tall','12 oz'],['Grande','16 oz'],['Venti hot','20 oz'],['Venti cold','24 oz'],['Trenta','30 oz (selected cold drinks)']])}
## Why your price may be different

- Airport, hotel and licensed stores (inside Target or grocery stores) often charge more.
- Milk swaps, extra shots, syrups and cold foam each add to the price.
- Delivery apps charge more than ordering ahead in the Starbucks app.

To see your exact price, open the Starbucks app, choose your store and add the drink to your order.

Related: [Dunkin' menu prices](/dunkin-menu-prices/).
""")

# Dunkin
page('dunkin-menu-prices',"Dunkin' Menu Prices 2026: Coffee, Donuts and Breakfast Sandwiches","Dunkin'",
"Dunkin' menu prices in 2026: hot and iced coffee by size, lattes, cold brew, Refreshers, donuts, Munchkins and breakfast sandwiches, plus the $6 Meal Deal.",
'Coffee and donuts',
"A medium Dunkin' iced coffee costs about $3.29 to $3.81 in 2026 and a medium hot coffee about $2.69 to $3.02. A dozen donuts runs about $12.99 to $16.49, and Dunkin' has a $6 Meal Deal.",
[("How much is a medium iced coffee at Dunkin'?","About $3.29 to $3.81 before tax in November 2026, depending on the store."),
 ("How much is a dozen donuts at Dunkin'?","About $12.99 to $16.49. A half dozen is about $7.99 to $9.99."),
 ("Does Dunkin' list prices online?","No. Dunkin' publishes no prices on its website, so prices come from store menus and price trackers.")],
[("Fast Foods Menu: Dunkin' menu prices USA (researched November 2026)","https://fastfoodsmenu.com/dunkin-menu-prices-usa/"),
 ("ThePricer: Dunkin' menu prices","https://www.thepricer.org/dunkin-donuts-menu-prices/")],
f"""
Dunkin' does not publish prices on its website. These ranges come from per-store menus and price trackers in November 2026, before tax.

## Coffee

{tbl(['Drink','Small','Medium','Large'],[['Original Blend hot coffee','$2.29 to $2.69','$2.69 to $3.02','$2.99 to $3.36'],['Iced coffee','$2.99 to $3.48','$3.29 to $3.81','$3.69 to $4.15'],['Cold Brew','$3.29 to $4.03','$3.69 to $4.37','$4.09 to $4.70'],['Latte','$3.49 to $3.99','$3.99 to $4.49','$4.49 to $5.04'],['Signature Latte','$4.49 to $4.99','$4.99 to $5.49','$5.49 to $5.99'],['Americano','$2.79 to $3.29','$3.19 to $3.79','$3.59 to $4.19']])}
## Refreshers and frozen drinks

{tbl(['Drink','Small','Medium','Large'],[['Strawberry Dragonfruit or Mango Pineapple Refresher','$3.79 to $4.09','$4.19 to $4.69','$4.79 to $4.99'],['Coolatta','$3.99 to $4.27','$4.49 to $4.59','$4.99 to $5.34']])}
## Donuts and Munchkins

{tbl(['Item','Price'],[['Classic donut','$1.09 to $2.29'],['Half dozen donuts','$7.99 to $9.99'],['Dozen donuts','$12.99 to $16.49'],['10 Munchkins','$3.49 to $4.29'],['25 Munchkins','$6.99 to $8.99'],['50 Munchkins','$12.99 to $15.99']])}
## Breakfast

{tbl(['Item','Price'],[['Egg & Cheese Sandwich','$3.99 to $4.84'],['Bacon, Egg & Cheese Sandwich','$4.99 to $6.04'],['Wake-Up Wrap, Bacon, Egg & Cheese','$2.99 to $3.13'],['Hash Browns','$1.41 to $1.99'],['Bagel with cream cheese','$2.49 to $4.29']])}
## Deals

- **$6 Meal Deal** at participating stores.
- **Free Donut Fridays** with any drink for Dunkin' Rewards members.

Related: [Starbucks menu prices](/starbucks-menu-prices/).
""")
print('ok')
