# New alt text for the 48 pages whose stand-in photos were replaced with z_image photos on 31 Dec 2026.
import yaml
A={
"dinnerideas":{
"air-fryer-frozen-chicken-breast":"golden air fried chicken breast sliced on a wooden board beside an air fryer basket",
"honey-garlic-pork-chops":"glossy honey garlic pork chops in a cast iron skillet with sesame and green onions",
"air-fryer-chicken-legs":"crispy air fryer chicken legs on a white platter with lemon wedges",
"honey-mustard-chicken":"honey mustard chicken thighs in a baking dish with creamy sauce and thyme",
"air-fryer-whole-chicken":"a whole chicken with crisp golden skin on a carving board with herbs",
"chicken-stir-fry":"chicken stir fry with broccoli, red pepper and snap peas in a wok",
"air-fryer-steak-bites":"garlic butter steak bites in a bowl with parsley",
"air-fryer-pork-tenderloin":"sliced pork tenderloin with a browned spice crust on a cutting board",
"honey-garlic-chicken-breast":"sliced honey garlic chicken breast over white rice with sesame seeds and scallions",
"air-fryer-turkey-breast":"sliced roast turkey breast on a platter with rosemary and cranberries",
"tuscan-chicken":"creamy Tuscan chicken in a skillet with sun-dried tomatoes, spinach and Parmesan",
"air-fryer-stuffed-chicken-breast":"a stuffed chicken breast cut open to show a spinach and cream cheese filling"},
"sendwishes":{
"valentines-day-messages-for-coworkers":"a small heart box of chocolates and a blank card beside a laptop on an office desk",
"farewell-messages-for-coworker":"a potted plant, a wrapped present and a blank card on an office desk",
"ramadan-wishes-for-friends":"dates, a glowing brass lantern and tea glasses on a Ramadan evening table",
"birthday-wishes-for-wife":"a birthday breakfast tray with flowers, a small cake with a candle and a blank card",
"good-night-messages":"a bedside table at night with a warm lamp, a phone and a cup of tea",
"birthday-wishes-for-best-friend":"a birthday party table with balloons, cupcakes and two glasses raised in a toast",
"valentines-day-messages-for-friends":"pink and red Valentine cookies and small gift bags on a table",
"work-anniversary-messages":"a small cake, confetti and a blank card on an office desk",
"valentines-day-messages-for-mom":"pink tulips, a blank card and a teacup on a kitchen table",
"thank-you-messages-for-coworkers":"a box of pastries and a blank thank you card on an office table",
"valentines-day-messages-for-kids":"homemade paper heart Valentine cards with crayons on a wooden table",
"welcome-messages-for-new-employee":"a welcome notebook, a mug, a plant and a blank card on a new employee's desk"},
"menuprices":{
"captain-ds-menu-prices":"battered fish fillets with fries and hushpuppies in a basket (generic photo)",
"daves-hot-chicken-menu-prices":"spicy red hot chicken tenders on white bread with pickles and fries (generic photo)",
"dominos-deals":"two pepperoni pizzas in plain open boxes (generic photo)",
"mcdonalds-breakfast-hours":"an egg muffin sandwich, hash brown and coffee on a tray (generic photo)",
"popeyes-deals":"Cajun-style fried chicken with a biscuit and red beans and rice (generic photo)",
"popeyes-tenders-price":"crispy fried chicken tenders with dipping sauces in a basket (generic photo)",
"taco-bell-deals":"tacos, a burrito and nachos on a table (generic photo)",
"wendys-deals":"a square cheeseburger with fries and a chocolate frozen dessert (generic photo)",
"slim-chickens-menu-prices":"chicken tenders with crinkle fries, coleslaw and Texas toast (generic photo)",
"taco-johns-menu-prices":"crispy potato rounds next to hard shell tacos (generic photo)",
"taco-johns-vs-taco-bell-prices":"two sets of tacos and burritos side by side (generic photo)",
"kfc-deals":"a family meal of fried chicken with mashed potatoes and biscuits (generic photo)",
"hungry-howies-menu-prices":"a pizza with a seasoned garlic butter crust (generic photo)",
"mcdonalds-deals":"a burger, fries and a soda on a tray (generic photo)",
"fast-food-open-new-years-day":"takeout burgers and fries with party streamers (generic photo)",
"cheapest-pizza-deals":"cheese and pepperoni pizza slices on a table (generic photo)",
"wendys-vs-burger-king-prices":"two different cheeseburgers side by side (generic photo)",
"fast-food-chicken-sandwich-prices":"three fried chicken sandwiches with pickles on brioche buns (generic photo)",
"fast-food-nugget-prices":"chicken nuggets with bowls of dipping sauces (generic photo)",
"popeyes-vs-churchs-prices":"two plates of fried chicken with biscuits side by side (generic photo)",
"waffle-house-menu-prices":"a diner plate with a waffle, scrambled eggs, bacon and hash browns (generic photo)",
"mod-pizza-menu-prices":"a thin crust personal pizza on a metal tray (generic photo)",
"dominos-vs-papa-johns-prices":"two large pizzas side by side (generic photo)",
"fast-food-breakfast-prices":"a biscuit sandwich, breakfast burrito, hash browns and coffee (generic photo)"}}
for site,m in A.items():
  for slug,desc in m.items():
    p=f"sites/{site}/content/{slug}.md"; t=open(p).read(); h,fm,body=t.split("---",2)
    f=yaml.safe_load(fm); kw=f["imageAlt"].split(":")[0]
    f["imageAlt"]=f"{kw}: {desc}"
    open(p,"w").write("---\n"+yaml.safe_dump(f,sort_keys=False,allow_unicode=True,width=10000)+"---"+body)
print("done")
