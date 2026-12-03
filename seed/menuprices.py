def page(slug,fm,body):
    open(f"sites/menuprices/content/{slug}.md","w").write("---\n"+fm.strip()+"\ndate: 2026-12-01\n---\n\n"+body)

page("raising-canes-menu-prices",'''
title: "Raising Cane's Menu Prices 2026: Combos, Tailgates and Calories"
listTitle: "Raising Cane's"
description: "Raising Cane's full menu with 2026 prices for the Box Combo, Caniac, 3 Finger, Sandwich and Kids Combo, plus tailgates, extras, drinks and calories."
category: Chicken chains
featured: true
answer: "A Raising Cane's Box Combo (4 chicken fingers, fries, Texas toast, coleslaw, Cane's Sauce and a 22 oz drink) was $11.49 at a Georgia restaurant in February 2026. The 3 Finger Combo was $9.59, the Caniac Combo $16.59, the Sandwich Combo $10.29 and the Kids Combo $6.69. Prices vary by location."
faq:
  - q: "How much is a Box Combo at Raising Cane's?"
    a: "$11.49 at the Valdosta, Georgia restaurant in February 2026. Expect a little more in high-cost cities."
  - q: "What comes in a Box Combo?"
    a: "4 chicken fingers, crinkle-cut fries, one Cane's Sauce, Texas toast, coleslaw and a regular 22 oz fountain drink or tea."
  - q: "How many calories are in a Box Combo?"
    a: "1,290 to 1,720 calories, depending on the drink."
  - q: "Does lemonade cost extra with a combo?"
    a: "Yes. Lemonade and half tea, half lemonade cost extra with any combo."
sources:
  - title: "Raising Cane's official menu"
    url: "https://www.raisingcanes.com/menu/"
  - title: "Savannah Morning News via Yahoo News: Raising Cane's opens first south Georgia restaurant (Feb 2026)"
    url: "https://www.yahoo.com/news/articles/raising-canes-opens-first-south-180320941.html"
''','''Raising Cane's keeps one of the shortest menus in fast food: chicken fingers, served in five combos, with group tailgates for parties.

## Combo prices

<table class="menu"><tr><th>Combo</th><th>What's in it</th><th>Calories</th><th>Price</th></tr>
<tr><td><b>The Box Combo</b></td><td>4 fingers, fries, Cane's Sauce, Texas toast, coleslaw, 22 oz drink</td><td>1,290–1,720</td><td>$11.49</td></tr>
<tr><td><b>The 3 Finger Combo</b></td><td>3 fingers, fries, Cane's Sauce, Texas toast, 22 oz drink</td><td>1,050–1,480</td><td>$9.59</td></tr>
<tr><td><b>The Caniac Combo</b></td><td>6 fingers, fries, 2 Cane's Sauce, Texas toast, coleslaw, 32 oz drink</td><td>1,840–2,470</td><td>$16.59</td></tr>
<tr><td><b>The Sandwich Combo</b></td><td>3 fingers on a toasted bun with Cane's Sauce and lettuce, fries, 22 oz drink</td><td>1,140–1,570</td><td>$10.29</td></tr>
<tr><td><b>The Kids Combo</b></td><td>2 fingers, fries, Cane's Sauce, 12 oz kids drink</td><td>650–880</td><td>$6.69</td></tr>
</table>

Prices as reported at the Valdosta, Georgia restaurant in February 2026. Your local price may differ.

## Tailgates for groups

| Tailgate | Feeds | Cane's Sauce included |
| --- | --- | --- |
| 25-Finger Tailgate | 6 to 8 people | 8 |
| 50-Finger Tailgate | 13 to 15 people | 16 |
| 75-Finger Tailgate | 20 to 22 people | 25 |
| 100-Finger Tailgate | 27 to 29 people | 33 |

Each chicken finger is about 130 calories and each 1.5 oz Cane's Sauce about 190.

## Extras and calories

| Extra | Calories |
| --- | --- |
| Chicken finger | 130 per finger |
| Crinkle-cut fries | 400 per serving |
| Cane's Sauce | 190 per serving |
| Texas toast | 150 per slice |
| Coleslaw | 100 per serving |
| Sandwich | 780 |

## Drinks

| Drink | Calories (22 fl oz) |
| --- | --- |
| Lemonade (costs extra with a combo) | 290 |
| Sweet tea | 230 |
| Unsweet tea | 0 |
| Half tea, half lemonade (costs extra with a combo) | 260 |
| Fountain drink | 0–430 |

Gallon jugs of lemonade, sweet tea and unsweet tea are also sold for groups.
''')

page("in-n-out-menu-prices",'''
title: "In-N-Out Menu Prices 2026: Double-Double, Fries, Shakes and Calories"
listTitle: "In-N-Out Burger"
description: "In-N-Out menu prices in 2026 for the Double-Double, cheeseburger, hamburger, fries and shakes, with calories, Protein Style options and why prices differ by state."
category: Burger chains
featured: true
answer: "In 2026 an In-N-Out Double-Double costs about $6 to $6.50 depending on the location, a cheeseburger about $4.40, a hamburger about $3.85, fries about $2.40 and a shake about $3.20. California prices are higher than in most other states."
faq:
  - q: "How much is a Double-Double at In-N-Out?"
    a: "About $6 to $6.50 in 2026, depending on the restaurant. A Double-Double meal with fries and a drink is usually just over $10 in California."
  - q: "How many calories are in a Double-Double?"
    a: "610 calories with onion and spread, or 460 Protein Style (wrapped in lettuce instead of a bun)."
  - q: "Why are In-N-Out prices higher in California?"
    a: "In-N-Out raised California prices in April 2024 after the state's $20 minimum wage for fast food workers took effect."
sources:
  - title: "In-N-Out nutrition information"
    url: "https://www.in-n-out.com/menu/nutrition-info"
  - title: "Tasting Table: The cost of an In-N-Out Double-Double today"
    url: "https://www.tastingtable.com/2202519/in-n-out-double-double-burger-price-60s/"
  - title: "BuzzFeed: In-N-Out menu prices, April 2026"
    url: "https://www.buzzfeed.com/kelley_greene/viral-2016-burger-prices"
  - title: "ABC7: In-N-Out increases food prices in California"
    url: "https://abc7.com/post/in-n-out-increases-food-prices-in-california-amid-rising-wages/14932681/"
''','''In-N-Out has barely changed its menu since the 1960s: three burgers, fries, shakes and drinks. The trick is in how you order them.

## Menu prices

<table class="menu"><tr><th>Item</th><th>Calories</th><th>Price</th></tr>
<tr><td><b>Double-Double</b> (two patties, two slices of cheese)</td><td>610</td><td>$6.00–6.50</td></tr>
<tr><td><b>Cheeseburger</b></td><td>430</td><td>$4.40</td></tr>
<tr><td><b>Hamburger</b></td><td>360</td><td>$3.85</td></tr>
<tr><td><b>French fries</b></td><td>360</td><td>$2.40</td></tr>
<tr><td><b>Shake</b> (chocolate, strawberry or vanilla, 15 oz)</td><td>590–610</td><td>$3.20</td></tr>
</table>

Prices are from a restaurant menu photographed in April 2026 and a 2026 Tasting Table price check. California restaurants usually charge more.

## Protein Style: the lower-carb option

Any burger can be ordered Protein Style, wrapped in lettuce instead of a bun.

| Burger | Regular calories | Protein Style calories |
| --- | --- | --- |
| Double-Double | 610 | 460 |
| Cheeseburger | 430 | 280 |
| Hamburger | 360 | 210 |

## Drinks

Coca-Cola, Diet Coke, Cherry Coke, 7UP, Dr Pepper, root beer, Signature Pink Lemonade, Lite Pink Lemonade, iced tea, milk, coffee and hot cocoa.

## The Not So Secret Menu

In-N-Out accepts well-known custom orders such as Animal Style, a grilled cheese and Protein Style. Ask at the counter; prices for add-ons vary by location.
''')
print("ok")
