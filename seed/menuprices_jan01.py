# menuprices pages for 1 Jan 2027. Round Table Pizza is from its official prices (roundtablepizza.com via MenuXP);
# BK deals from MenuXP's read of Burger King's online menu; comparisons reuse the brand pages' sourced data.
import yaml
OUT="/home/claude/niche-sites/sites/menuprices/content/"
S={
"rt":("MenuXP: Round Table Pizza menu, official prices from roundtablepizza.com for 40831 Fremont Blvd, Fremont, CA (checked Oct 30, 2026)","https://www.menuxp.com/round-table-pizza-menu"),
"menuxp_about":("MenuXP: how prices are checked (official prices are read from the restaurant's own site)","https://www.menuxp.com/about"),
"bk_deals":("MenuXP: Burger King specials, Burger King's online menu read for one store in each of 60 US price groups (updated Dec 27, 2026)","https://www.menuxp.com/blog/burger-king-deals"),
"bk_whopper":("MenuXP: Whopper price and Whopper Wednesday, from Burger King's online menu in 60 cities (updated Nov 16, 2026)","https://www.menuxp.com/blog/whopper-price"),
"kfc_menu":("MenuXP: KFC bucket prices by size, read from kfc.com in 60 US cities (Oct 2026)","https://www.menuxp.com/blog/kfc-bucket-prices"),
"kfc_deals":("MenuXP: KFC specials, offers checked on kfc.com for a Louisville, KY store (updated Dec 27, 2026)","https://www.menuxp.com/blog/kfc-deals"),
"kfc_pr":("KFC via PR Newswire: KFC expands $10 Tuesday into a weekday bucket lineup (May 4, 2026)","https://www.prnewswire.com/news-releases/kfc-expands-10-tuesday-into-a-weekday-bucket-lineup-introduces-two-new-sauces-302761613.html"),
"bojangles":("MenuXP: Bojangles menu with prices, read from bojangles.com (checked Oct 30, 2026)","https://www.menuxp.com/bojangles-menu"),
"bojangles_inc":("Bojangles: menu, what each dinner, kids' meal and family meal includes (checked Dec 2026)","https://www.bojangles.com/menu"),
"papajohns":("MenuXP: Papa John's Pizza menu with official prices from papajohns.com, Ann Arbor, MI (checked Oct 30, 2026)","https://www.menuxp.com/papa-johns-pizza-menu"),
"pj_deals":("Eat Drink Deals: Papa Johns specials and deals (Nov 2026)","https://www.eatdrinkdeals.com/papa-johns-specials-deals/"),
"pizzahut":("Fast Foods Menu: Pizza Hut menu prices USA (researched October 2026)","https://fastfoodsmenu.com/pizza-hut-menu-prices-usa/"),
"ph_deals":("MenuXP: Pizza Hut deals, deal names and starting prices read on pizzahut.com (Nov 22, 2026), home page checked Dec 19, 2026","https://www.menuxp.com/blog/pizza-hut-deals"),
"ph_qsr":("QSR Magazine: Pizza Hut launches $7 Deal Lover's Menu","https://www.qsrmagazine.com/news/pizza-hut-launches-7-deal-lovers-menu/"),
}
def page(slug,title,lt,desc,answer,faq,srcs,body,alt,cat="Deals and comparisons"):
    fm={"image":f"/images/{slug}.webp","imageAlt":alt,"imageW":1200,"imageH":675,"title":title,"listTitle":lt,"description":desc,
        "category":cat,"answer":answer,"faq":[{"q":q,"a":a} for q,a in faq],
        "sources":[{"title":S[k][0],"url":S[k][1]} for k in srcs],"date":"2027-01-01"}
    t="---\n"+yaml.safe_dump(fm,sort_keys=False,allow_unicode=True,width=10000)+"---\n\n"+body.strip()+"\n"
    assert "—" not in t and "–" not in t, slug
    open(OUT+slug+".md","w").write(t)
    print(slug,"title",len(title),"desc",len(desc),"ans",len(answer.split()),"words",len(body.split()))

# 1. Round Table Pizza
page("round-table-pizza-menu-prices",
"Round Table Pizza Menu Prices 2027: Pizzas, Wings and Twists","Round Table Pizza",
"Round Table Pizza menu prices from roundtablepizza.com: pizzas in five sizes from $9.99, specialty pizzas, wings from $9.99, Garlic Parmesan Twists and deals.",
"At a Round Table Pizza in Fremont, California, roundtablepizza.com listed a Create Your Own pizza at $9.99 personal, $24.99 medium and $27.99 large, with large specialty pizzas mostly $36.99 and 6 wings at $9.99 (checked October 30, 2026). A large 1-topping with 6 twists and a 2-liter was $29.99. Prices vary by location.",
[("How much is a large pizza at Round Table?","A large Create Your Own pizza with one free topping was $27.99 at the Fremont, California store in October 2026. Large specialty pizzas such as King Arthur's Supreme and Maui Zaui were $36.99, with Double Play Pepperoni and Hawaiian at $32.99."),
 ("What sizes does Round Table Pizza come in?","Five: Personal, Small, Medium, Large and X-Large. A Create Your Own pizza ran from $9.99 for a Personal to $32.99 for an X-Large at the store checked."),
 ("How much are Round Table wings?","Classic or boneless wings were $9.99 for 6, $18.99 for 12 and $32.99 for 24. The limited-time Dr Pepper BBQ wings were cheaper at the small size: $7.99 for 6."),
 ("Does Round Table Pizza have deals?","Yes. The Fremont store listed a Personal pizza with up to 4 toppings plus a 20 oz soda for $11.99, a large 1-topping with 6 Garlic Parmesan Twists and a 2-liter for $29.99, and a free 2-liter or 6 twists with a large or X-Large specialty pizza."),
 ("Are Round Table prices the same at every store?","No. These prices are from one California store's page on roundtablepizza.com. Round Table restaurants are mostly franchised, so check your own store in the app or on the website before you order.")],
["rt","menuxp_about"],
"""
Round Table Pizza is a West Coast chain known for its five pizza sizes and Garlic Parmesan Twists. The prices below were listed on roundtablepizza.com for the store at 40831 Fremont Blvd, Fremont, California, and read by MenuXP on October 30, 2026. Each restaurant sets its own prices, so yours may differ.

## How much is a Round Table pizza?

Create Your Own pizzas include one free topping.

| Size | Create Your Own |
| --- | --- |
| Personal | $9.99 |
| Small | $17.99 |
| Medium | $24.99 |
| Large | $27.99 |
| X-Large | $32.99 |

## Specialty pizza prices

| Pizza | Personal | Small | Medium | Large | X-Large |
| --- | --- | --- | --- | --- | --- |
| Double Play Pepperoni | $11.99 | $22.99 | $26.99 | $32.99 | $35.99 |
| Hawaiian | $11.99 | $22.99 | $26.99 | $32.99 | $35.99 |
| King Arthur's Supreme | $13.99 | $22.99 | $28.99 | $36.99 | $41.99 |
| Montague's All Meat Marvel | $13.99 | $22.99 | $28.99 | $36.99 | $41.99 |
| Maui Zaui | $13.99 | $22.99 | $28.99 | $36.99 | $41.99 |
| Guinevere's Garden Delight | $13.99 | $22.99 | $28.99 | $36.99 | $41.99 |
| BBQ Chicken | $13.99 | $22.99 | $28.99 | $36.99 | $41.99 |
| Chicken & Garlic Gourmet | $13.99 | $22.99 | $28.99 | $36.99 | $41.99 |
| Italian Garlic Supreme | $13.99 | $22.99 | $28.99 | $36.99 | $41.99 |
| Gourmet Veggie | $13.99 | $22.99 | $28.99 | $36.99 | $41.99 |
| Margherita Pizza | $13.99 | $22.99 | $28.99 | $19.99 | $41.99 |
| Dr Pepper BBQ Pizza | $13.99 | $22.99 | $28.99 | $23.99 | $41.99 |

The large Margherita ($19.99) and large Dr Pepper BBQ Pizza ($23.99) were priced well below the other large specialty pizzas at this store, so they are the cheapest way to get a large specialty pie.

## Round Table deals

| Deal | Price |
| --- | --- |
| Personal pizza (up to 4 toppings) and a 20 oz soda | $11.99 |
| Large 1-topping, 6 Garlic Parmesan Twists and a 2-liter | $29.99 |
| Large specialty pizza with 6 free Garlic Parmesan Twists | $27.99 |
| X-Large specialty pizza with 6 free Garlic Parmesan Twists | $32.99 |
| Large specialty pizza with a free 2-liter | $33.98 |
| X-Large specialty pizza with a free 2-liter | $38.98 |
| Add a 2-liter to any order | $3 |

## Wings prices

| Wings | 6 piece | 12 piece | 24 piece |
| --- | --- | --- | --- |
| Classic or boneless wings | $9.99 | $18.99 | $32.99 |
| Mix and match (classic or boneless) | | $18.99 | $32.99 |
| Dr Pepper BBQ wings (limited time) | $7.99 | $18.99 | $32.99 |

## Twists, sides and sandwiches

| Item | Price |
| --- | --- |
| Garlic Bread | $3.99 |
| Garlic Bread with Cheese | $5.99 |
| Garlic Parmesan Twists, 3 / 6 / 12 | $5.99 / $9.99 / $17.99 |
| Churro Twists, 3 / 6 / 12 | $5.99 / $9.99 / $17.99 |
| 6 Mozzarella Sticks or 6 Jalapeño Poppers | $7.99 |
| Bacon & Cheese Tots (limited time) | $6.99 |
| Garden Salad, individual / family | $8.99 / $16.99 |
| Chicken Club, Ham Club or Italian Meat Sandwich | $9.99 |
| Dipping sauce or dressing | $0.75 |
| 20 oz bottle / 2-liter | $3.50 / $5.99 |

## Catering platters

| Platter (serves 10 to 12) | Price |
| --- | --- |
| A Tale of Twists | $99 |
| The Royal Classic | $99 |
| Wingdom of Flavor | $119 |
| The Noble Spread | $130 |

## How to pay less at Round Table

1. Pick the large Margherita or Dr Pepper BBQ pizza if you want a specialty pie: they were $13 to $17 less than other large specialties.
2. For two or three people, the $29.99 large 1-topping bundle with twists and a 2-liter costs about the same as a large specialty pizza alone.
3. For one, the $11.99 personal pizza and soda deal beats ordering them separately.

## How these prices were checked

MenuXP marks this menu "Official prices" read from roundtablepizza.com for the Fremont, California store, checked October 30, 2026. Delivery apps usually charge more than the store. Compare other pizza chains: [Domino's menu prices](/dominos-menu-prices/), [Papa Johns menu prices](/papa-johns-menu-prices/), [Pizza Hut menu prices](/pizza-hut-menu-prices/) and [cheapest pizza deals](/cheapest-pizza-deals/).
""","Round Table Pizza menu prices: a large supreme pizza with pepperoni, sausage and peppers next to garlic parmesan twists (generic photo)","Pizza chains")

# 2. Burger King deals
page("burger-king-deals",
"Burger King Deals Today: $5 Duo, $7 Trio and $3.98 Whopper","Burger King deals",
"Burger King deals for January 2027: $5 Duo and $7 Trio, Mix n' Match, $3.98 Whopper Wednesday, holiday bundles from $16.99 and Whopper prices at 60 stores.",
"Burger King's best deals right now are the $5 Duo and $7 Trio (pick 2 or 3 items such as a Whopper Jr. or medium fries), the $3.98 Whopper on Wednesdays for Royal Perks members in the app, and holiday bundles from $16.99. On Burger King's online menu at 60 stores on December 27, 2026, a Whopper cost $5.29 to $8.19. Prices vary by location.",
[("What is the $5 Duo at Burger King?","You pick any 2 items from a list: Whopper Jr., Bacon Cheeseburger, Original Chicken Sandwich, 8-piece Chicken Fries, medium fries, a medium soft drink or a large Freezee King. It was $5 at most of 60 stores checked on December 27, 2026, and up to $6 at some."),
 ("Is Whopper Wednesday still on?","Yes, as of the latest checks. Royal Perks members can get a Whopper for $3.98 on Wednesdays through the Offers tab in the BK app. Not every restaurant takes part, and it is not offered in Alaska, Hawaii or US territories."),
 ("What is the cheapest meal at Burger King?","The $5 Duo: for example a Whopper Jr. and medium fries for $5 at most stores. The $7 Trio adds a drink or a third item for $2 more."),
 ("Are Burger King's holiday bundles still available?","They were on the menu at the stores checked on December 27, 2026, including the Holiday Burger Bundle at $16.99 and the Festive Trio Bundle at $29.99. Burger King gave no end date, so check the app after the holidays."),
 ("Do Burger King deals cost the same everywhere?","No. Burger King prices by regional price group, so the $5 Duo was $6 at some stores and the Santa's Family Bundle ranged from $29.99 to $34.99.")],
["bk_deals","bk_whopper"],
"""
These are the Burger King deals at the start of January 2027. Prices come from Burger King's online menu, read by MenuXP for one store in each of 60 US price groups on December 27, 2026, plus offers listed on bk.com for a New York City store. Each restaurant sets its own prices, so open the BK app for yours.

## Burger King deals at a glance

| Deal | Price at 60 stores | What you get |
| --- | --- | --- |
| $5 Duo | $5 to $6 | Any 2 items from the Duo and Trio list |
| $7 Trio | $7 to $8 | Any 3 items from the same list |
| Single Mix n' Match | $5 to $6 | Mix and match items |
| Double Mix n' Match | $6 to $9 | Mix and match items |
| Whopper Wednesday | $3.98 | A Whopper on Wednesdays, Royal Perks members in the app |
| Holiday Burger Bundle | $16.99 | 2 Whopper Jr., 2 cheeseburgers, 2 medium fries |

## What can you get in the $5 Duo and $7 Trio?

You choose from the same list for both:

- Whopper Jr.
- Bacon Cheeseburger
- Original Chicken Sandwich
- 8-piece Chicken Fries
- Medium fries
- Medium soft drink
- Large Freezee King

A Whopper Jr. on its own was $2.89 to $4.79 at the stores checked, so two sandwiches in a $5 Duo save money at almost every store.

## Whopper Wednesday: the $3.98 Whopper

Royal Perks members get a Whopper for $3.98 every Wednesday through the Offers tab in the BK app. The price is before tax and fees, not every restaurant takes part, and it is not offered in Alaska, Hawaii or US territories. Against the regular Whopper price of $5.29 to $8.19 on December 27, that saves $1.31 to $4.21. The next Wednesday is January 6, 2027.

## Holiday family bundles

| Bundle | Price at stores checked |
| --- | --- |
| Holiday Burger Bundle | $16.99 at all 55 stores that list it |
| Merry Duo Bundle | $22.99 to $24.99 |
| Festive Trio Bundle | $29.99 |
| Santa's Family Bundle | $29.99 to $34.99 ($34.99 at most stores) |
| Holly Jolly Royal Four Bundle | $34.99 to $39.99 |

These are the holiday names of Burger King's regular bundles (for example, the Holiday Burger Bundle was the Burger Bundle). Expect the old names to return after the holidays.

## App offers seen on bk.com

On December 4, 2026, bk.com listed these offers for a New York City store, one of the highest price groups:

| Offer | Price |
| --- | --- |
| Buy one, get one Original Chicken Sandwich | BOGO |
| Double Cheeseburger and small fries | $6.99 |
| 8 pc Chicken Fries and large fries | $7.99 |
| Whopper Meal (small fries, small drink) | $10.99 |
| 2 Whopper Jr. and 2 small fries | $12.99 |
| 2 Whoppers, 2 Original Chicken Sandwiches, 10 pc nuggets | $29.50 |

App offers rotate and differ by account and store, so treat these as examples.

## Regular prices to compare

| Item | Range at 60 stores |
| --- | --- |
| Whopper | $5.29 to $8.19 |
| Whopper Jr. | $2.89 to $4.79 |
| 10 pc Chicken Nuggets | $3.99 to $4.99 |
| Royal Crispy Wrap | $2.99 to $3.99 |
| Cinnamon Apple Pie | $0.99 to $2.79 |
| Chocolate Chip Cookie | $0.50 to $1.29 |

In Burger King's November menu for 60 cities, a medium Whopper meal was $9.39 to $13.79, so the $3.98 Wednesday Whopper or a $7 Trio is the cheaper way to eat at BK.

## Deals that have ended

The Game Day Menu was not listed at any of the 60 stores on December 27. Wrap and breakfast bundles such as King of Wrap and the Breakfast Duo were also off the menu at the stores checked.

## How to pay less at Burger King

1. Join Royal Perks and order in the app for Whopper Wednesday and app-only offers.
2. Use the $5 Duo instead of a combo when you want two small items.
3. For a family, a $16.99 burger bundle feeds two to four for less than separate meals.

Full prices: [Burger King menu prices](/burger-king-menu-prices/). Compare chains: [Burger King vs McDonald's prices](/burger-king-vs-mcdonalds-prices/), [Wendy's vs Burger King prices](/wendys-vs-burger-king-prices/) and this week's [fast food deals](/fast-food-deals-this-week/).
""","Burger King deals: a flame-grilled burger with lettuce and tomato next to fries and a soft drink on a tray (generic photo)")

# 3. KFC vs Bojangles
page("kfc-vs-bojangles-prices",
"KFC vs Bojangles Prices: Buckets, Tenders, Biscuits Compared","KFC vs Bojangles",
"KFC vs Bojangles prices compared: 8 piece buckets and meals, tenders vs Chicken Supremes, $5.99 and $7 value meals, biscuits, sides and the best deals at each.",
"Bojangles is usually cheaper for an 8-piece box and biscuits, while KFC wins on weekday deals. Bojangles' own menu listed an 8-piece Chicken Box at $19.99 against KFC's 8-piece chicken-only bucket at $17.99 to $27.49 ($20.99 typical). KFC's $10 weekday buckets and $7 Box Feast beat most Bojangles meals. Prices vary by location.",
[("Is KFC or Bojangles cheaper?","For an 8-piece order of chicken, Bojangles' $19.99 box is cheaper than KFC's typical $20.99, and much cheaper than KFC's 8-piece meal at a typical $29.99. KFC is cheaper on its weekday $10 buckets, such as 8 drumsticks and thighs for $10 to $11."),
 ("Which has the better value meal, KFC or Bojangles?","Bojangles' $5.99 deal gets a 2-piece leg and thigh meal or a 6-piece Bo Bites meal. KFC's $7 Box Feast has a KFC Snacker, 5 nuggets, fries and a medium drink. For the cheapest bite, KFC's $3.49 Go Bucket is lower than anything on Bojangles' deal menu."),
 ("Who has cheaper biscuits, KFC or Bojangles?","Bojangles sells biscuits on their own from $1.39 plain, and breakfast biscuits from $2.69. KFC includes biscuits in its meals and buckets: the $20 Weekday Bucket meal comes with 4."),
 ("Does Bojangles have a bucket like KFC?","Yes. Bojangles sells 8, 12 and 20 piece chicken meals with biscuits and fixin's, from $28.99 for 8 pieces to $53.99 for 20, plus an 8-piece Chicken Box without sides for $19.99.")],
["kfc_menu","kfc_deals","kfc_pr","bojangles","bojangles_inc","menuxp_about"],
"""
KFC and Bojangles both sell bone-in fried chicken, tenders and biscuits, and they meet head on across the Southeast. KFC prices below come from KFC's own online menu for 60 US cities (October 2026) and kfc.com offers for a Louisville, Kentucky store (December 2026). Bojangles prices come from bojangles.com, read on October 30, 2026. Both were read by MenuXP. Each restaurant sets its own prices.

## KFC vs Bojangles: side by side

| Item | KFC | Bojangles |
| --- | --- | --- |
| 8 pc chicken, no sides | $17.99 to $27.49 ($20.99 typical) | $19.99 (8 pc Chicken Box) |
| 8 pc chicken meal with sides | $20.00 to $38.29 ($29.99 typical) | $28.99 |
| 12 pc chicken meal | $35.29 to $52.19 ($39.69 typical) | $39.99 |
| Dark meat deal | 8 pc Drumstick & Thigh Bucket $11 | 2 pc leg and thigh meal $5.99 |
| Tenders | 8 tenders bucket $15.99 to $26.99 | Chicken Supremes Snack $6.99 |
| Cheapest snack | Go Bucket $3.49 | Bo Bites Snack $4.29 |
| Value meal | $7 Box Feast | $5.99 deal |
| Chicken sandwich | In the $11 Box Feast with 2 tenders, fries, drink | $5.99, combo $9.19 |

KFC ranges are from 60 cities. Bojangles prices are from its own menu with no single store named.

## Which 8-piece is cheaper?

If you only want the chicken, Bojangles' $19.99 box is about $1 under KFC's typical 8-piece bucket ($20.99), and up to $7.50 under KFC's priciest stores. With sides and biscuits, the two are close: KFC's 8-piece meal is typically $29.99 and Bojangles' $28.99. KFC's Build-A-Bucket (8 pieces with sides) was $20 to $25, which undercuts both when your store offers it.

## Weekday deals: KFC's $10 buckets

KFC runs a different $10 bucket each weekday, from a lineup it announced in May 2026: nuggets on Monday, drumsticks and thighs on Tuesday, wings on Wednesday and tenders on Thursday. The Louisville store listed 24 nuggets, 8 tenders, 10 hot wings or 8 drums and thighs for $10 each, with $20 meals that add 2 large sides and 4 biscuits. Bojangles has no matching weekday bucket, so on the right day KFC is the cheaper chain for a group.

## Value meals for one

| Deal | KFC | Bojangles |
| --- | --- | --- |
| Under $5 | Go Bucket $3.49 | Donut Bites $1.99 |
| Around $5 to $6 | 3 pc Tenders Combo $5 with a $10+ online order | 2 pc leg and thigh meal or 6 pc Bo Bites meal $5.99 |
| $7 | $7 Box Feast (Snacker, 5 nuggets, fries, drink) | 2 Steak, Egg & Cheese Biscuits $7 |
| Meal for two | $15 (5 pc chicken, 2 sides, 2 biscuits, 2 drinks) | n/a |

## Biscuits and sides

Bojangles sells biscuits on their own all day on its menu: a plain biscuit was $1.39, a Bo-Berry Biscuit $1.69 and a Cajun Filet Biscuit $4.39. Every Bojangles fixin', from Cajun pintos to Bo-Tato Rounds, was $2.89. KFC folds its biscuits and sides into meals, so compare whole meals rather than single sides.

## Current KFC offers

On kfc.com on December 27, 2026, KFC listed a buy one, get one free Famous Bowl Combo for Rewards members and a $2 Pot Pie with a digital order of $10 or more. See [KFC deals](/kfc-deals/) for the full list.

## Our verdict

- **Cheapest 8 pieces of chicken:** Bojangles' $19.99 box, unless it's Tuesday and KFC's $10 drums and thighs bucket is on.
- **Cheapest snack:** KFC's $3.49 Go Bucket.
- **Breakfast and biscuits:** Bojangles, from $1.39.
- **Group dinner on a weekday:** KFC's $20 bucket meal with 2 large sides and 4 biscuits.

Full menus: [KFC menu prices](/kfc-menu-prices/) and [Bojangles menu prices](/bojangles-menu-prices/). More chicken comparisons: [KFC vs Popeyes prices](/kfc-vs-popeyes-prices/), [Popeyes vs Bojangles prices](/popeyes-vs-bojangles-prices/) and [KFC Bucket of the Day](/kfc-bucket-of-the-day/).
""","KFC vs Bojangles prices: a bucket of fried chicken pieces next to buttermilk biscuits and seasoned fries (generic photo)")

# 4. Pizza Hut vs Papa Johns
page("pizza-hut-vs-papa-johns-prices",
"Pizza Hut vs Papa Johns Prices: Large Pizzas, Wings and Deals","Pizza Hut vs Papa Johns",
"Pizza Hut vs Papa Johns prices compared: large 1-topping and specialty pizzas, wings, breadsticks, $7 Deal Lover's vs Papa Pairings, and which is cheaper.",
"Pizza Hut is usually a little cheaper at menu price: a large 1-topping hand-tossed pizza was about $16.99 in October 2026, against $18.24 for a large pepperoni at a Papa Johns in Ann Arbor, Michigan on papajohns.com. Papa Johns wins on wings, with 10 boneless at $9.99. Both run deals from about $7. Prices vary by location.",
[("Is Pizza Hut or Papa Johns cheaper?","At regular menu prices Pizza Hut was slightly cheaper for a large 1-topping (about $16.99 against $18.24 at the Papa Johns checked). Specialty pizzas were close: Pizza Hut's Lover's pizzas were $18.99 to $20.39 and Papa Johns' large specialty $21.99."),
 ("Who has cheaper wings, Pizza Hut or Papa Johns?","Papa Johns at the store checked: 10 boneless wings were $9.99 and 6 bone-in $8.99. Pizza Hut's 8-piece wings were $9.49 to $11.29, and boneless wings are buy one, get one on Wednesdays at participating stores."),
 ("What are the best deals at Pizza Hut and Papa Johns?","Pizza Hut's $7 Deal Lover's Menu lets you pick 2 or more items at $7 each, and its Big Dinner Box (2 medium pizzas, breadsticks and 8 boneless wings) starts at $19.99. Papa Johns' Papa Pairings let you pick 2 or more items at $6.99 each, as reported in November 2026."),
 ("What sizes are Papa Johns pizzas?","On papajohns.com a small is 10 inches, a medium 12, a large 14 and an extra large 16. At the Ann Arbor store the extra large pepperoni was $18.99, only 75 cents more than the large.")],
["pizzahut","ph_deals","ph_qsr","papajohns","pj_deals","menuxp_about"],
"""
Pizza Hut and Papa Johns are two of America's biggest delivery pizza chains, and their prices are close enough that the deal you use matters more than the menu. Papa Johns prices below are official prices from papajohns.com for one store in Ann Arbor, Michigan (October 30, 2026, read by MenuXP). Pizza Hut prices are ranges compiled from Pizza Hut menus in October 2026 by a price tracker, marked reported, and its deals were read on pizzahut.com in November and December 2026. Every store sets its own prices.

## Pizza Hut vs Papa Johns: pizza prices

| Pizza | Pizza Hut (reported) | Papa Johns (Ann Arbor) |
| --- | --- | --- |
| Medium 1-topping | about $13.99 | $15.99 (12 inch pepperoni or sausage) |
| Large 1-topping | about $16.99 hand-tossed | $18.24 (14 inch pepperoni or sausage) |
| Large pan or stuffed crust | $17.99 pan, $18.99 to $19.99 stuffed crust | n/a |
| Large specialty | $18.99 to $20.39 (Pepperoni Lover's, Meat Lover's, Supreme) | $21.99 (The Works, The Meats and others) |
| Extra large | n/a | $18.99 pepperoni, $24.99 specialty |

**Winner: Pizza Hut** for a regular large, by about $1 to $2. Papa Johns' 16 inch extra large pepperoni at $18.99 is good value if you want more pizza for 75 cents more than its large.

## Wings, sides and drinks

| Item | Pizza Hut (reported) | Papa Johns (Ann Arbor) |
| --- | --- | --- |
| Bone-in wings | 8 pc $9.99 to $11.29 | 6 pc $8.99, 8 pc $11.99 |
| Boneless wings | 8 pc $9.49 to $11.29 | 10 pc $9.99, 15 pc $13.99 |
| Breadsticks | $5.99 to $8.39 | $7.99 |
| Cinnamon dessert | Cinnamon Sticks $5.99 to $8.39 | Cinnamon Pull Aparts $8.99 |
| Pasta or bowl | Chicken Alfredo Pasta $9.99 to $11.99 | Create Your Own Papa Bowl $8.99 |
| 2-liter soda | $3.49 to $4.19 | $3.99 |

**Winner: Papa Johns** for boneless wings, at under $1 a piece for 10.

## Pizza Hut vs Papa Johns deals

| Deal type | Pizza Hut | Papa Johns |
| --- | --- | --- |
| Pick 2 or more | $7 Deal Lover's Menu, $7 each | Papa Pairings, $6.99 each (reported Nov 2026) |
| Meal for one | My Hut Box from $6.99 | n/a |
| Family box | Big Dinner Box from $19.99 (2 medium pizzas, 5 breadsticks, 8 boneless wings) | n/a |
| Weekday deal | Boneless wings buy one, get one on Wednesdays (participating stores) | n/a |

Pizza Hut's $7 Deal Lover's items include oven-baked pastas that otherwise cost $8.99 to $13.85, so the saving can be bigger than it looks.

## Which is cheaper for a family?

For four people, Pizza Hut's Big Dinner Box from $19.99 is hard to beat: two medium pizzas, breadsticks and wings for about the price of one large specialty pizza at Papa Johns. If you would rather have one large pizza each, pick two items from either chain's pick-2 menu at about $7 each.

## How we compared

Papa Johns prices are from papajohns.com for the store at 877 W Eisenhower Pkwy, Ann Arbor, Michigan, labelled official by MenuXP and checked October 30, 2026. Pizza Hut publishes no national price list; its figures here come from a price tracker that compiled menus in October 2026, so they are marked reported. Deals change often, so check both apps before ordering.

Full menus: [Pizza Hut menu prices](/pizza-hut-menu-prices/) and [Papa Johns menu prices](/papa-johns-menu-prices/). More pizza comparisons: [Domino's vs Pizza Hut prices](/dominos-vs-pizza-hut-prices/), [Domino's vs Papa Johns prices](/dominos-vs-papa-johns-prices/), [Pizza Hut deals](/pizza-hut-deals/) and [cheapest pizza deals](/cheapest-pizza-deals/).
""","Pizza Hut vs Papa Johns prices: two large pepperoni pizzas in open boxes with breadsticks and wings (generic photo)")
