# menuprices pages for 31 Dec 2026. All prices reused from the brand pages' sourced data (chain-sourced unless marked reported).
import yaml
OUT="/home/claude/niche-sites/sites/menuprices/content/"
S={
"bojangles":("MenuXP: Bojangles menu with prices, read from bojangles.com (checked Oct 30, 2026)","https://www.menuxp.com/bojangles-menu"),
"bojangles_inc":("Bojangles: menu, what each dinner, kids' meal and family meal includes (checked Dec 2026)","https://www.bojangles.com/menu"),
"captainds":("MenuXP: Captain D's menu with prices, read from captainds.com for the Tucker, GA store (checked Dec 11, 2026)","https://www.menuxp.com/captain-ds-seafood-menu"),
"culvers":("MenuXP: Culver's menu with prices, read from culvers.com for the Sauk City, WI store (checked Oct 30, 2026)","https://www.menuxp.com/culvers-menu"),
"slim":("MenuXP: Slim Chickens menu with prices from slimchickens.com, Fayetteville, AR store (checked Oct 30, 2026)","https://www.menuxp.com/slim-chickens-menu"),
"tacojohns":("MenuXP: Taco John's menu with prices from tacojohns.com, Cheyenne, WY store (checked Oct 30, 2026)","https://www.menuxp.com/taco-johns-menu"),
"mod":("MenuXP: MOD Pizza menu with official prices from modpizza.com (checked Nov 17, 2026)","https://www.menuxp.com/mod-pizza-menu"),
"chipotle":("Living in Guatemala: Chipotle menu prices from Chipotle's ordering system in four US cities (read Oct 23, 2026)","https://livinginguatemala.com/chipotle-menu-prices-usa/"),
"canes":("Raising Cane's: official menu (what the Kids Combo includes)","https://www.raisingcanes.com/menu/"),
"canes_ga":("Savannah Morning News via Yahoo News: Raising Cane's opens first south Georgia restaurant, with prices (Feb 2026)","https://www.yahoo.com/news/articles/raising-canes-opens-first-south-180320941.html"),
"menuxp_about":("MenuXP: how prices are checked (official prices are read from the restaurant's own site)","https://www.menuxp.com/about"),
"papajohns":("MenuXP: Papa John's Pizza menu with official prices from papajohns.com, Ann Arbor, MI (checked Oct 30, 2026)","https://www.menuxp.com/papa-johns-pizza-menu"),
"dominos":("Living in Guatemala: Domino's menu prices in three US cities from Domino's store menus (read Oct 23, 2026)","https://livinginguatemala.com/dominos-menu-prices-usa/"),
"dominos_deals":("MenuXP: Domino's deals today, read from dominos.com/deals (Dec 19, 2026)","https://www.menuxp.com/blog/dominos-deals"),
"howies":("MenuXP: Hungry Howie's Pizza menu, official prices from hungryhowies.com (checked Nov 17, 2026)","https://www.menuxp.com/hungry-howies-pizza-menu"),
"pizzahut":("Fast Foods Menu: Pizza Hut menu prices USA (researched October 2026)","https://fastfoodsmenu.com/pizza-hut-menu-prices-usa/"),
"kfc_deals":("MenuXP: KFC specials, offers checked on kfc.com for a Louisville, KY store (updated Dec 27, 2026)","https://www.menuxp.com/blog/kfc-deals"),
"kfc_pr":("KFC via PR Newswire: KFC expands $10 Tuesday into a weekday bucket lineup (May 4, 2026)","https://www.prnewswire.com/news-releases/kfc-expands-10-tuesday-into-a-weekday-bucket-lineup-introduces-two-new-sauces-302761613.html"),
"popeyes":("MenuXP: Popeyes prices from the Popeyes online menu, Louisville KY store (checked Oct 16, 2026)","https://www.menuxp.com/popeyes-louisiana-kitchen-menu"),
"popeyes_deals":("MenuXP: Popeyes deals, offers checked on popeyes.com (updated Dec 19, 2026)","https://www.menuxp.com/blog/popeyes-deals"),
"popeyes_ffm":("Fast Foods Menu: Popeyes menu prices USA (researched October 2026)","https://fastfoodsmenu.com/popeyes-menu-prices-usa/"),
"popeyes_nrn":("Nation's Restaurant News: Popeyes adds a $20 family meal deal (Nov 17, 2026)","https://www.nrn.com/quick-service/popeyes-adds-a-20-family-meal-deal"),
"wingstop_qsr":("QSR Magazine: Wingstop 30 wings for $30 on Christmas Eve and New Year's Eve (Dec 16, 2026)","https://www.qsrmagazine.com/news/wingstop-to-offer-30-wings-for-30-on-christmas-eve-and-new-years-eve/"),
"wingstop_ts":("TheStreet: Wingstop leans on a $7-a-person game day deal (Oct 2026)","https://www.thestreet.com/restaurants/wingstop-7-dollar-deal-morgan-stanley"),
"ljs_pr":("PR Newswire: Long John Silver's commits to $6 baskets through 2026 (16 Feb 2026)","https://www.prnewswire.com/news-releases/long-john-silvers-commits-to-6-baskets-through-2026-302688100.html"),
"ljs_dd":("DoorDash: Long John Silver's menu, estimated prices (checked Dec 2026)","https://www.doordash.com/business/long-john-silver's-146197/menu"),
"ljs_qsr":("QSR Web: Long John Silver's details fall menu strategy (21 Aug 2026)","https://www.qsrweb.com/articles/long-john-silvers-details-fall-menu-strategy-following-strong-sales-growth/"),
}
def page(slug,title,lt,desc,answer,faq,srcs,body,alt):
    fm={"image":f"/images/{slug}.webp","imageAlt":alt,"imageW":1200,"imageH":675,"title":title,"listTitle":lt,"description":desc,
        "category":"Deals and comparisons","answer":answer,"faq":[{"q":q,"a":a} for q,a in faq],
        "sources":[{"title":S[k][0],"url":S[k][1]} for k in srcs],"date":"2026-12-31"}
    t="---\n"+yaml.safe_dump(fm,sort_keys=False,allow_unicode=True,width=10000)+"---\n\n"+body.strip()+"\n"
    assert "—" not in t and "–" not in t
    open(OUT+slug+".md","w").write(t)
    print(slug,"title",len(title),"desc",len(desc),"ans",len(answer.split()),"words",len(body.split()))

# ---------------- Kids meals ----------------
page("fast-food-kids-meal-prices",
"Fast Food Kids Meal Prices 2026: Cheapest Kids Meals Compared","Fast food kids meal prices",
"Fast food kids meal prices compared for 2026: Taco John's from $4.49, Slim Chickens, Captain D's, Bojangles, Culver's, Raising Cane's, Chipotle and MOD Pizza.",
"The cheapest fast food kids meals we found on chain menus were Taco John's at $4.49 (quesadilla or taco), Slim Chickens' Kids Mac at $4.99, McDonald's Hamburger Happy Meal at about $4.19 at one store, and Captain D's at $5.79. Most kids meals cost $5.79 to $6.99, and MOD Pizza's was the priciest at $10.29. Prices vary by location.",
[("What is the cheapest kids meal at a fast food chain?","On the chain menus we compared, Taco John's kids meal at $4.49 (Cheyenne, WY, October 2026) was the cheapest, followed by Slim Chickens' Kids Mac at $4.99. A McDonald's Hamburger Happy Meal was $4.19 at one store in MenuXP's data, but McDonald's doesn't publish a price and many stores charge more."),
("Do kids meals include a drink?","Usually, but not always. Bojangles' kids meals come with a milk, Raising Cane's Kids Combo includes a 12 oz kids drink and MOD Pizza's includes a kids drink. Check the menu if a drink matters, since some add-ons cost extra."),
("Is a kids meal cheaper than ordering off the menu?","Normally yes, because the drink and side are bundled. At Raising Cane's, the Kids Combo ($6.69 in Georgia) has 2 fingers, fries and a drink, about $3 less than the 3 Finger Combo."),
("Can adults order kids meals?","Most chains don't stop adults ordering them, but some say kids meals are for children 12 and under. It depends on the restaurant, so ask at the counter.")],
["tacojohns","slim","captainds","bojangles","bojangles_inc","culvers","canes","canes_ga","chipotle","mod","menuxp_about"],
"""
Kids meals are one of the cheapest ways to feed a small appetite at a fast food chain. We compared kids meal prices from the chains' own online menus where we could, with the store and the month checked. Prices are set by each restaurant, so yours may be higher or lower.

## Fast food kids meal prices compared

| Chain | Kids meal | Price | Store and date |
| --- | --- | --- | --- |
| Taco John's | Kids meal (quesadilla, softshell or crispy taco) | $4.49 | Cheyenne, WY, Oct 2026 |
| Taco John's | Kids Crispy Chicken Tenders | $4.99 | Cheyenne, WY, Oct 2026 |
| Slim Chickens | Kids Mac | $4.99 | Fayetteville, AR, Oct 2026 |
| Slim Chickens | Kids Tender Bite Meal | $5.99 | Fayetteville, AR, Oct 2026 |
| Slim Chickens | Kids Tender Meal | $6.19 | Fayetteville, AR, Oct 2026 |
| Captain D's | Kid's Batter Dipped Fish or Chicken Tenders Meal | $5.79 | Tucker, GA, Dec 2026 |
| Captain D's | Kid's Popcorn Shrimp Meal | $5.99 | Tucker, GA, Dec 2026 |
| Bojangles | Mac n' Cheese Kids' Meal | $5.99 | bojangles.com, Oct 2026 |
| Bojangles | Bo Bites, Supremes or Chicken Leg Kids' Meal | $6.69 | bojangles.com, Oct 2026 |
| Culver's | ButterBurger, Grilled Cheese or Corn Dog Kids' Meal | $6.59 | Sauk City, WI, Oct 2026 |
| Culver's | ButterBurger Cheese or 2 pc Tenders Kids' Meal | $6.99 | Sauk City, WI, Oct 2026 |
| Raising Cane's | Kids Combo | $6.69 | Georgia, Feb 2026 (reported) |
| Chipotle | Chicken Kids Quesadilla | $5.15 to $5.80 | Chicago, Houston, LA, NYC, Oct 2026 |
| MOD Pizza | Kids Meal (small 1-topping pizza and kids drink) | $10.29 | modpizza.com, Nov 2026 |

McDonald's doesn't publish national prices. One store in MenuXP's menu data charged $4.19 for a Hamburger Happy Meal; see [McDonald's menu prices](/mcdonalds-menu-prices/) for how much prices differ between stores.

## What comes in each kids meal?

- **Taco John's:** a kids quesadilla, softshell or crispy taco, or crispy chicken tenders. See [Taco John's menu prices](/taco-johns-menu-prices/).
- **Bojangles:** every kids' meal comes with a biscuit, a fixin' (side) and a milk. Full menu: [Bojangles menu prices](/bojangles-menu-prices/).
- **Raising Cane's:** 2 chicken fingers, fries, Cane's Sauce and a 12 oz kids drink.
- **MOD Pizza:** a 6 inch one topping pizza and a kids drink, with no substitutions. See [MOD Pizza menu prices](/mod-pizza-menu-prices/).
- **Culver's:** ButterBurger, grilled cheese, corn dog or 2-piece tenders kids' meals. See [Culver's menu prices](/culvers-menu-prices/).

## Cheapest kids meal by type of food

| If your child wants | Cheapest option we found | Price |
| --- | --- | --- |
| Tacos or a quesadilla | Taco John's kids meal | $4.49 |
| Mac and cheese | Slim Chickens Kids Mac | $4.99 |
| Chicken tenders | Taco John's Kids Crispy Chicken Tenders | $4.99 |
| Fish | Captain D's Kid's Batter Dipped Fish Meal | $5.79 |
| A burger | Culver's ButterBurger Kids' Meal | $6.59 |
| Pizza | MOD Pizza Kids Meal | $10.29 |

## How to save on kids meals

- **Check the app.** Many chains put kids meal deals and free sides in their apps rather than on the menu board.
- **Split a family meal.** For two or more kids, a family meal is often cheaper per child. Compare them in [fast food family meal prices](/fast-food-family-meal-prices/).
- **Look at the value menu.** A single item from a value menu plus water can beat a kids meal. See [cheapest fast food value menus](/cheapest-fast-food-value-menus/).

Prices here are from each chain's online menu for one store and change over time. Delivery apps usually charge more.
""","Fast food kids meal prices: chicken tenders, a small burger, fries and apple slices on a kids tray (generic photo)")

# ---------------- Wings ----------------
page("fast-food-wings-prices",
"Fast Food Wings Prices 2026: Domino's, Pizza Hut, Papa Johns, KFC","Fast food wings prices",
"Fast food wings prices compared: Domino's 8 wings $9.99 to $11.99, Papa Johns, Pizza Hut, Hungry Howie's, KFC and Popeyes, with price per wing and deals.",
"Bone-in wings at the big chains cost about $1.25 to $1.50 each at menu price. Domino's 8 wings were $9.99 to $11.99, Papa Johns $11.99 and Hungry Howie's $10.99 in late 2026. Deals bring it to about $1 a wing: KFC's 10 wings for $10, Popeyes' 12 for $12 online and Domino's $7.99 carryout wings. Prices vary by location.",
[("Who has the cheapest wings in fast food?","At menu price, boneless wings were cheapest per piece: Papa Johns' 30 boneless wings for $25.99 work out to about 87 cents each. For bone-in wings, deals win: KFC's 10 wings for $10 on wing day, Popeyes' 12 for $12 online and Domino's $7.99 carryout 8 wings all cost about $1 a wing."),
("How much are Domino's wings?","8-piece wings were $9.99 in New York, $10.99 in Houston and $11.99 in Los Angeles in October 2026, and 16 pieces $17.99 to $19.99. Domino's carryout deal on dominos.com takes 8 wings to $7.99 ($8.99 in some areas)."),
("How much are Pizza Hut wings?","Third-party price trackers reported 8 bone-in wings at $9.99 to $11.29 and 8 boneless wings at $9.49 to $11.29 in October 2026. We could not check these on Pizza Hut's own menu, so confirm in the app."),
("Are boneless wings cheaper than bone-in?","Usually. At the Papa Johns store we checked, 10 boneless wings were $9.99 while 8 bone-in wings were $11.99, and Hungry Howie's charged $8.59 for 8 boneless against $10.99 for 8 bone-in."),
("Is Wingstop more expensive than pizza chains?","Wingstop sells mostly bundles. Its 30 wings for $30 deal, reported for December 31, 2026 and January 3, 2027, matches the $1-a-wing deals at KFC and Popeyes. Everyday prices vary by store.")],
["dominos","dominos_deals","papajohns","howies","pizzahut","kfc_deals","kfc_pr","popeyes","popeyes_deals","wingstop_qsr","wingstop_ts","menuxp_about"],
"""
Wings are now on almost every pizza and chicken chain's menu, and the price per wing varies more than you might expect. We compared wing prices from each chain's own menu where possible, worked out the price per wing, and listed the deals that bring the cost down.

## Wings prices by chain

| Chain | Wings | Price | Per wing | Source |
| --- | --- | --- | --- | --- |
| Domino's | 8 bone-in | $9.99 to $11.99 | $1.25 to $1.50 | Store menus, NYC, Houston, LA, Oct 2026 |
| Domino's | 16 bone-in | $17.99 to $19.99 | $1.12 to $1.25 | Store menus, Oct 2026 |
| Papa Johns | 6 bone-in | $8.99 | $1.50 | papajohns.com, Ann Arbor, MI, Oct 2026 |
| Papa Johns | 8 bone-in | $11.99 | $1.50 | papajohns.com, Ann Arbor, MI |
| Papa Johns | 16 bone-in | $22.99 | $1.44 | papajohns.com, Ann Arbor, MI |
| Papa Johns | 24 bone-in | $32.99 | $1.37 | papajohns.com, Ann Arbor, MI |
| Papa Johns | 10 boneless | $9.99 | $1.00 | papajohns.com, Ann Arbor, MI |
| Papa Johns | 30 boneless | $25.99 | $0.87 | papajohns.com, Ann Arbor, MI |
| Hungry Howie's | 8 bone-in | $10.99 | $1.37 | hungryhowies.com, Nov 2026 |
| Hungry Howie's | 8 boneless | $8.59 | $1.07 | hungryhowies.com, Nov 2026 |
| Pizza Hut | 8 bone-in | $9.99 to $11.29 | $1.25 to $1.41 | Reported, Oct 2026 |
| Pizza Hut | 8 boneless | $9.49 to $11.29 | $1.19 to $1.41 | Reported, Oct 2026 |
| KFC | 10 hot wings (wing day bucket) | $10, up to $15 | $1.00 at $10 | kfc.com via MenuXP, Dec 2026 |
| Popeyes | 6 bone-in | $7.99 | $1.33 | Popeyes online menu, Louisville, KY, Oct 2026 |
| Popeyes | 12 bone-in | $14.99 | $1.25 | Popeyes online menu, Louisville, KY |

Per-wing figures are our own maths from the listed price. Pizza Hut prices come from a third-party tracker, not Pizza Hut's menu.

## Wing deals that cost about $1 a wing

| Deal | Price | Per wing | Details |
| --- | --- | --- | --- |
| KFC wings bucket | $10 | $1.00 | 10 wings with 2 sauces on KFC's weekday wing day (Wednesday); $20 adds 2 large sides and 4 biscuits |
| Popeyes 12 for $12 | $12 | $1.00 | 12 wings or tenders, online and app only, limited time (popeyes.com, Dec 19) |
| Popeyes free wings | Free | n/a | 6 wings free with a $10+ order for Rewards members on Mondays through January 4, 2027 |
| Domino's carryout | $7.99 | $1.00 | 8 wings, carryout only ($8.99 in some areas) |
| Wingstop 30 for $30 | $30 | $1.00 | Reported for Dec 31, 2026 and Jan 3, 2027, up to 3 flavors ($36 in AK and HI) |

## Which wings are the best value?

- **Cheapest per piece:** Papa Johns' 30 boneless wings at about 87 cents each.
- **Cheapest bone-in at menu price:** Domino's 16 wings in New York, at about $1.12 each.
- **Best deal this week:** the $1-a-wing offers from KFC, Popeyes, Domino's and Wingstop's New Year deal.

Want the whole order? Compare pizza and wings together in [Domino's vs Papa Johns prices](/dominos-vs-papa-johns-prices/) and [Domino's vs Pizza Hut prices](/dominos-vs-pizza-hut-prices/), or see every chain's offers in [fast food deals this week](/fast-food-deals-this-week/). Menus: [Wingstop menu prices](/wingstop-menu-prices/), [Popeyes deals](/popeyes-deals/), [KFC Bucket of the Day](/kfc-bucket-of-the-day/) and [Papa Johns menu prices](/papa-johns-menu-prices/).
""","Fast food wings prices: a pile of glazed and crispy chicken wings with celery and dipping sauces (generic photo)")

# ---------------- Popeyes vs Bojangles ----------------
page("popeyes-vs-bojangles-prices",
"Popeyes vs Bojangles Prices: Tenders, Sandwiches, Family Meals","Popeyes vs Bojangles",
"Popeyes vs Bojangles prices compared for 2026: tenders, chicken sandwiches, dinners, $20 family meals vs 8 piece boxes, kids meals and the best deals at each.",
"Bojangles is usually a little cheaper for dinners and biscuits, while Popeyes has the better deals. On the chains' own menus, Popeyes 3-piece tenders were $7.99 in Louisville (or $5 on the $5 Faves menu) and a Bojangles 2-piece leg and thigh dinner $8.29. Popeyes' $20 Family Style Meal Deal undercuts Bojangles' $28.99 8-piece meal. Prices vary by location.",
[("Is Popeyes or Bojangles cheaper?","It depends what you order. Bojangles' $5.99 deal (2-piece leg and thigh meal or 6 Bo Bites meal) and its biscuits from $1.39 make it cheaper for a quick meal. For a family, Popeyes' $20 Family Style Meal Deal beats Bojangles' 8-piece meal at $28.99, though Bojangles' 8-piece Chicken Box is $19.99."),
("How much is a chicken sandwich at Popeyes vs Bojangles?","Bojangles' own menu listed Bo's Chicken Sandwich at $5.99 and the combo at $9.19 (October 2026). Popeyes' Classic or Spicy Chicken Sandwich was reported at $4.99 to $6.23 depending on the store."),
("Does Bojangles have tenders like Popeyes?","Yes, Bojangles calls them Chicken Supremes. A Chicken Supremes Snack was $6.99 on Bojangles' menu, and Bo Bites (smaller pieces) were $4.29. Popeyes 3-piece tenders were $7.99 and 5-piece $10.99 at the Louisville store."),
("How much are Bojangles biscuits?","On Bojangles' own menu a plain biscuit was $1.39, a Bo-Berry Biscuit $1.69, a Sausage Biscuit $2.69 and a Cajun Filet Biscuit $4.39 (October 2026). Combos with a side and drink add about $3.20.")],
["popeyes","popeyes_deals","popeyes_ffm","popeyes_nrn","bojangles","bojangles_inc","menuxp_about"],
"""
Popeyes and Bojangles both sell Southern-style fried chicken and biscuits, and they compete head on across the Southeast. Here is how their prices compare, using Popeyes' online menu for a Louisville, Kentucky store and Bojangles' own online menu, both checked in October 2026, plus each chain's current deals.

## Popeyes vs Bojangles: side by side

| Item | Popeyes | Bojangles |
| --- | --- | --- |
| Tenders snack | $7.99 (3 pc tenders) | $6.99 (Chicken Supremes Snack) |
| 5 tenders | $10.99 | n/a |
| Chicken sandwich | $4.99 to $6.23 (reported) | $5.99 |
| Chicken sandwich combo | n/a | $9.19 |
| 2 piece chicken dinner or combo | $8.99 to $12.73 (reported) | $8.29 (leg and thigh) |
| Wings | 6 for $7.99, 12 for $14.99 | 3 Wings dinner $9.99 |
| Family meal | $20 Family Style Meal Deal | $19.99 8 pc Box, $28.99 8 pc Meal |
| Kids meal | n/a | $5.99 to $6.69 |
| Cheapest biscuit on its own | n/a | $1.39 plain, $1.69 Bo-Berry |

Popeyes prices are from its online menu at one Louisville store unless marked reported. Bojangles prices are from bojangles.com (no single store named). n/a means the item wasn't on that menu.

## Which family meal is cheaper?

| Family meal | What you get | Price |
| --- | --- | --- |
| Popeyes Family Style Meal Deal | 5 bone-in pieces, 5 tenders, a family-size side, 4 biscuits | $20 |
| Popeyes 11 pc Tenders Family Meal (Louisville) | 11 tenders with sides | $20 |
| Bojangles 8 pc Chicken Box | 8 pieces of chicken | $19.99 |
| Bojangles 8 pc Chicken Meal | 8 pieces, biscuits, fixin's and tea | $28.99 |
| Bojangles 12 pc Chicken Meal | 12 pieces with biscuits and fixin's | $39.99 |

For a full meal with sides and biscuits, Popeyes' $20 deal is about $9 less than Bojangles' 8-piece meal. If you only need the chicken, the two are close.

## The best deals at each chain

**Popeyes** (from popeyes.com, December 2026): 3 tenders for $5 on the $5 Faves menu, 12 wings or tenders for $12 online and in the app, 25% off a 3-piece tenders combo online, and 6 free wings with a $10+ order on Mondays for Rewards members through January 4, 2027. More in [Popeyes deals](/popeyes-deals/).

**Bojangles** (from bojangles.com): a 2-piece leg and thigh meal or 6-piece Bo Bites meal for $5.99, 2 Steak Biscuits for $5 and Donut Bites for $1.99. Full menu: [Bojangles menu prices](/bojangles-menu-prices/).

## Sides and drinks

Bojangles prices every fixin' the same: Bo Fries, Bo-Tato Rounds, dirty rice, mac and cheese, mashed potatoes, Cajun pintos, green beans or coleslaw were all $2.89 on its menu. Popeyes' combos include a regular side, a biscuit and a regular drink, and its $5 Faves menu lets you buy 2 regular sides for $5. A Bojangles combo adds a fixin' and a drink to any biscuit or sandwich for about $3.20 more.

## How we compared

Popeyes prices are from its online menu for one Louisville, Kentucky store, read through MenuXP in October 2026, with deals checked on popeyes.com in December. Popeyes sandwich and 2-piece combo ranges come from a third-party price tracker and are marked reported. Bojangles prices are from its own online menu read on October 30, 2026. Both chains let each restaurant set its own prices.

## Our verdict

- **Cheapest quick meal:** Bojangles' $5.99 2-piece leg and thigh meal.
- **Cheapest tenders:** Popeyes' 3 tenders for $5, or 12 for $12 online.
- **Cheapest family dinner:** Popeyes' $20 Family Style Meal Deal.
- **Biscuits on their own:** Bojangles, from $1.39.

More chicken comparisons: [Chick-fil-A vs Popeyes prices](/chick-fil-a-vs-popeyes-prices/), [KFC vs Popeyes prices](/kfc-vs-popeyes-prices/), [Popeyes vs Church's prices](/popeyes-vs-churchs-prices/) and [Popeyes tenders price](/popeyes-tenders-price/).
""","Popeyes vs Bojangles prices: fried chicken pieces, tenders and buttermilk biscuits on two trays (generic photo)")

# ---------------- Captain D's vs Long John Silver's ----------------
page("captain-ds-vs-long-john-silvers-prices",
"Captain D's vs Long John Silver's Prices: Fish Meals Compared","Captain D's vs Long John Silver's",
"Captain D's vs Long John Silver's prices: 2-piece fish meals, $5.99 and $6 baskets, shrimp, platters and family meals compared, with sources and dates.",
"Captain D's is usually cheaper on its own menu. At the Tucker, Georgia store, a 2-piece batter-dipped fish meal was $8.99 and four meals were $5.99 (December 2026). Long John Silver's has kept $6 baskets through 2026, but its 2-piece fish meal was about $12.89 on DoorDash's estimated menu. Prices vary by location and delivery costs more.",
[("Is Captain D's cheaper than Long John Silver's?","On the menus we compared, yes. Captain D's 2-piece fish meal was $8.99 on its own online menu for a Georgia store, while Long John Silver's 2-piece fish meal was $12.89 on DoorDash's estimated menu. DoorDash prices are often higher than at the counter, so the real gap is likely smaller."),
("What is the Long John Silver's $6 basket?","Long John Silver's said in February 2026 that it would keep $6 baskets on the menu through the whole year. The basket rotates, for example a fish and chicken basket in January and shrimp baskets during Lent."),
("What is the cheapest meal at Captain D's?","The online-only 1 Piece Fish and Fries at $5.49, then four $5.99 items: 2 Pc Fish & Fries, The Sampler, the Southern Style White Fish Meal and the Giant Fish Sandwich (Tucker, GA, December 2026)."),
("Which is cheaper for a family?","Captain D's 10 Piece Fish Family Meal was $32.99, against $42.09 for Long John Silver's 8 Piece Family Meal on DoorDash's estimated menu.")],
["captainds","menuxp_about","ljs_pr","ljs_qsr","ljs_dd"],
"""
Captain D's and Long John Silver's are two of the best-known fast food seafood chains in the US. We compared Captain D's own online menu for its Tucker, Georgia store (checked December 11, 2026) with Long John Silver's announcements and DoorDash's estimated menu. Long John Silver's doesn't publish a national price list, and DoorDash says its prices are estimates that are often higher than in store.

## Captain D's vs Long John Silver's: side by side

| Item | Captain D's (Tucker, GA) | Long John Silver's (DoorDash estimate) |
| --- | --- | --- |
| Cheapest basket or meal | $5.49 (1 Piece Fish and Fries, online) | $6 basket (company offer, rotates) |
| 2 piece fish meal | $8.99 | $12.89 |
| Fish sandwich on its own | $5.99 (Giant Fish Sandwich) | n/a |
| Fish sandwich combo | $8.99 | $10.79 |
| Shrimp meal | $10.29 (15 pc butterfly shrimp) | $13.69 (8 pc shrimp) |
| Chicken meal | $11.59 (4 pc) | $13.19 (3 pc) |
| Fish and chicken | $11.99 (2 fish, 2 chicken) | $13.29 |
| Seafood platter | $12.59 (Deluxe) to $14.99 (Ultimate) | $16.79 to $17.09 |
| Family meal | $32.99 (10 pc fish) | $42.09 (8 pc), $55.19 (12 pc) |

## Value meals and baskets

**Captain D's** lists several $5.99 meals on its own menu: 2 Pc Fish & Fries, The Sampler, the Southern Style White Fish Meal and the Giant Fish Sandwich. Online-only deals included a 2 Pc Fish Dinner for $7.49, a 4 Pc Fish Meal for $9.49 and two 3-piece fish meals for $15.99. Full list: [Captain D's menu prices](/captain-ds-menu-prices/).

**Long John Silver's** committed in February 2026 to $6 baskets all year. The basket changes through the year: a Fish & Chicken Basket in January, shrimp baskets during Lent and a fish and chicken basket again in the fall. QSR Web also reported a $9.99 Ranch Lover's Meal on the fall menu. Full menu: [Long John Silver's menu prices](/long-john-silvers-menu-prices/).

## Sides and extra pieces

| Item | Captain D's (Tucker, GA) | Long John Silver's (DoorDash estimate) |
| --- | --- | --- |
| Fries, coleslaw or green beans | $3.69 | $3.49 |
| Hushpuppies | $4.29 (6) | $3.49 (6) |
| 1 extra piece of fish | $3.99 | $3.59 |
| Kids meal | $5.79 to $5.99 | n/a |

Sides are the one place where Long John Silver's estimated prices came in lower, by about 20 to 80 cents. Captain D's also sells mac and cheese, fried okra, corn on the cob or a baked potato for $4.69.

## How we compared

Captain D's prices are its own online menu for one store, read through MenuXP, which takes "official" prices from the restaurant's site. Long John Silver's $6 basket is from the company's own press release. Its other prices are DoorDash's general estimates, which include delivery markups at many stores, so treat that column as an upper guide rather than a counter price.

## Which should you choose?

- **Cheapest single meal:** Captain D's $5.49 online fish and fries, or Long John Silver's $6 basket if your store has it.
- **Best for a family:** Captain D's 10 piece fish family meal at $32.99.
- **More choice of grilled fish:** both chains sell grilled options; Captain D's Grilled White Fish Meal was $10.49 and Long John Silver's Grilled Salmon Meal about $14.39 on DoorDash.

Comparing the price on the same app is the fairest test, so check both chains' own apps for your area before you go. More comparisons: [fast food family meal prices](/fast-food-family-meal-prices/), [Popeyes vs Church's prices](/popeyes-vs-churchs-prices/) and [fast food deals this week](/fast-food-deals-this-week/).
""","Captain D's vs Long John Silver's prices: battered fish, shrimp, fries and hushpuppies in two baskets (generic photo)")
