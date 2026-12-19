src=open("/home/claude/niche-sites/seed/dinnerideas_dec19.py").read().split("\n# ---------- Valentine's Day ----------")[0].replace('"date":"2026-12-19"','"date":"2026-12-20"')
assert '"date":"2026-12-20"' in src
exec(src)
import datetime
assert datetime.date(2027,2,8).strftime("%A")=="Monday"
SRC_GN={"title":"Gulf News: Ramadan, Eid Al Fitr and Eid Al Adha 2027 dates (16 Oct 2026)","url":"https://gulfnews.com/living-in-uae/ask-us/ramadan-2027-eid-al-fitr-eid-al-adha-uae-public-holidays-1.500712923"}
SRC_KT={"title":"Khaleej Times: Ramadan and Eid 2027 likely dates (updated 1 Sep 2026)","url":"https://www.khaleejtimes.com/uae/ramadan-eid-al-fitr-eid-al-adha-2027-likely-dates"}

# ---------- Ramadan iftar ----------
page("ramadan-iftar-dinner-ideas","Ramadan iftar dinner ideas: a table at sunset with dates, water, lentil soup, chicken and rice, salad and samosas",
"Ramadan Iftar Dinner Ideas 2027: Easy Meals to Break the Fast","Ramadan iftar dinner ideas",
"Easy Ramadan iftar dinner ideas for 2027: a 35-minute red lentil soup to start, six simple iftar mains, a weekly plan, make-ahead tips and suhoor ideas.",
"Holiday dinners",
"An easy iftar starts light: dates and water, then a warm soup such as this 35-minute red lentil soup, followed by one simple main like chicken and rice, a sheet pan bake or a curry. Cook ahead on quieter days so you're not frying at sunset. Ramadan 2027 is expected to begin around Monday, February 8, subject to the moon.",
{"yield":"6","prepTime":"PT10M","cookTime":"PT25M","totalTime":"PT35M","category":"Soup","cuisine":"Middle Eastern",
"ingredients":["2 tbsp olive oil","1 large onion, chopped","1 carrot, chopped","3 cloves garlic, chopped","2 tsp ground cumin","1 tsp ground coriander","1/2 tsp turmeric","1 tbsp tomato paste","1 1/2 cups (300 g) split red lentils, rinsed","7 cups (1.7 litres) chicken or vegetable stock","1 tsp salt, plus more to taste","Juice of 1 lemon","To serve: lemon wedges, chopped parsley and a pinch of chili flakes"],
"steps":["Heat the oil in a large pot over medium heat. Add the onion and carrot and cook for 6 to 7 minutes until soft.","Stir in the garlic, cumin, coriander, turmeric and tomato paste and cook for 1 minute until fragrant.","Add the lentils, stock and salt. Bring to a boil, then lower the heat and simmer, partly covered, for 15 to 18 minutes until the lentils have broken down.","Blend until smooth with a stick blender, or leave it a little chunky if you prefer. Add a splash of water if it is too thick.","Stir in the lemon juice and taste for salt. Serve with lemon wedges, parsley and chili flakes."]},
[("What should I eat first at iftar?","Many people break the fast with dates and water, then pray before the main meal. Starting with something light like soup is easier on an empty stomach than going straight to a large fried dish."),
("Can I make lentil soup ahead for the week?","Yes. Cool it quickly, refrigerate it within 2 hours and use it within 3 to 4 days, or freeze portions. It thickens as it sits, so add a little water when you reheat it until it is steaming hot."),
("What are easy iftar mains for a weeknight?","Choose dishes that cook in one pan or can be made earlier in the day: chicken and rice, a sheet pan of chicken and vegetables, a curry, or kofta with salad and bread."),
("When does Ramadan 2027 start?","It is expected to begin on or around Monday, February 8, 2027, with the exact day depending on the moon sighting. Eid al-Fitr is expected around March 9 or 10.")],
[SRC_GN,SRC_KT,SRC_TEMP,SRC_LEFT],
"After a long day of fasting, iftar should be easy to cook and gentle to eat. A pot of red lentil soup is a classic way to start, and it reheats well all week, leaving you one simple main to make each evening.",
"Red lentil soup to start iftar",
"""
## Six easy iftar mains

- **Chicken and rice:** brown chicken thighs, then simmer them with rice, stock and warm spices in one pot.
- **Sheet pan chicken and vegetables:** roast chicken pieces with potatoes, peppers and onions at 425°F (220°C). See [sheet pan sausage and vegetables](/sheet-pan-sausage-and-vegetables/) for the method.
- **Butter chicken:** a mild curry the whole family likes, with rice or naan. Try our [butter chicken](/butter-chicken/).
- **Kofta or meatballs:** shape them in the morning and bake them at iftar time with salad, hummus and flatbread.
- **Baked salmon:** quick to cook and light after a long fast. Try [teriyaki salmon](/teriyaki-salmon/).
- **Vegetable curry:** a meat-free night that keeps well. Try our [vegetable curry](/vegetable-curry/).

## A simple week of iftar dinners

| Night | Starter | Main |
| --- | --- | --- |
| 1 | Dates, red lentil soup | Chicken and rice |
| 2 | Dates, leftover soup | Sheet pan chicken and vegetables |
| 3 | Dates, salad | Butter chicken with rice |
| 4 | Dates, leftover soup | Baked kofta with flatbread |
| 5 | Dates, salad | Baked salmon and potatoes |
| 6 | Dates, fresh soup | Vegetable curry |
| 7 | Dates, salad | Leftovers night |

## How do I prepare iftar ahead?

- Make a big pot of soup at the weekend and freeze half.
- Chop onions, peppers and herbs in the afternoon so dinner is quick.
- Marinate chicken the night before in the fridge.
- Cooked food should go in the fridge within 2 hours, and be reheated to 165°F (74°C).

## What about suhoor?

Before dawn, keep it simple and filling: overnight oats, eggs with bread, yogurt with fruit and nuts, or leftover soup. Drink plenty of water between iftar and suhoor.

## When is Ramadan 2027?

Gulf News and Khaleej Times report that Ramadan 2027 is expected to start on or around Monday, February 8, 2027 in the UAE, with the exact date set by the sighting of the moon. It lasts 29 or 30 days, and Eid al-Fitr is expected around March 9 or 10, 2027.
""")

# ---------- Stuffed peppers ----------
page("stuffed-peppers","Baked stuffed bell peppers filled with ground beef, rice and tomato sauce topped with melted cheese in a white baking dish",
"Stuffed Peppers: Easy Beef and Rice Recipe in 50 Minutes","Stuffed peppers",
"Easy stuffed peppers with ground beef, rice, tomato and melted cheese, ready in 50 minutes, with swaps, the safe beef temperature, freezing and reheating tips.",
"30-minute dinners",
"To make stuffed peppers, brown 1 lb ground beef with onion and garlic, stir in cooked rice, diced tomatoes and seasoning, and pack the mix into 4 halved bell peppers. Cover and bake at 375°F (190°C) for 25 minutes, then add cheese and bake 10 minutes more, until the peppers are tender. Serves 4.",
{"yield":"4","prepTime":"PT15M","cookTime":"PT35M","totalTime":"PT50M","category":"Dinner","cuisine":"American",
"ingredients":["4 large bell peppers, any colour","1 lb (450 g) ground beef (85% lean)","1 small onion, finely chopped","2 cloves garlic, chopped","1 can (14.5 oz / 410 g) diced tomatoes, with juice","1 1/2 cups (about 250 g) cooked white or brown rice","1 tsp Italian seasoning","1/2 tsp smoked paprika","3/4 tsp salt","1/4 tsp black pepper","1/2 cup (120 ml) tomato sauce or marinara","1 cup (110 g) shredded mozzarella or cheddar","Chopped parsley, to serve"],
"steps":["Heat the oven to 375°F (190°C). Cut the peppers in half from top to bottom and remove the seeds. Place them cut side up in a baking dish.","Brown the beef with the onion in a large skillet over medium-high heat for 6 to 8 minutes, breaking it up, until no pink remains and it reaches 160°F (71°C). Drain off excess fat.","Stir in the garlic and cook for 30 seconds. Add the diced tomatoes, rice, Italian seasoning, paprika, salt and pepper and simmer for 2 minutes.","Spoon the filling into the pepper halves, pressing it in. Spoon the tomato sauce over the top and add 1/4 cup (60 ml) of water to the bottom of the dish.","Cover the dish with foil and bake for 25 minutes.","Uncover, sprinkle with the cheese and bake for 10 minutes more, until the cheese is melted and the peppers are tender when pierced with a knife. Scatter with parsley and serve."]},
[("Do I need to pre-cook the peppers?","No. Covering the dish with foil and adding a little water steams the peppers as they bake. If you like them very soft, bake for 5 to 10 minutes longer before adding the cheese."),
("Can I make stuffed peppers without rice?","Yes. Use cooked quinoa, cauliflower rice or an extra can of drained black beans instead. Cauliflower rice gives a lighter, lower-carb filling."),
("Can I freeze stuffed peppers?","Yes. Freeze cooked peppers in a sealed container and use them within a few months for the best texture. Thaw them in the fridge and reheat until the filling reaches 165°F (74°C)."),
("How do I reheat stuffed peppers?","Cover them and bake at 350°F (175°C) for 15 to 20 minutes, or microwave one at a time, until the filling is steaming hot and reaches 165°F (74°C).")],
[SRC_TEMP,SRC_COLD,SRC_LEFT],
"Stuffed peppers turn a pound of ground beef and some leftover rice into a filling dinner for four. Halving the peppers lengthwise means they cook faster and sit flat in the dish.",
"Ingredients",
"""
## Easy swaps

| Instead of | Use |
| --- | --- |
| Ground beef | Ground turkey or chicken, cooked to 165°F (74°C) |
| Rice | Quinoa, cauliflower rice or black beans |
| Mozzarella | Cheddar, Monterey Jack or feta |
| Italian seasoning | Taco seasoning, with black beans and corn in the filling |

## Which peppers are best for stuffing?

Large, wide bell peppers with flat bottoms stand up best. Red, yellow and orange peppers are sweeter than green ones. If you stuff them whole instead of halving them, trim a thin slice off the base so they stand up, and add about 15 minutes to the covered baking time.

## Can I make them ahead?

Fill the peppers, cover and refrigerate for up to a day, then bake as normal, adding 5 to 10 minutes because they start cold. Cooked leftovers keep in the fridge for 3 to 4 days.

More easy dinners: [baked ziti](/baked-ziti/), [turkey meatballs](/turkey-meatballs/) and [slow cooker chili](/slow-cooker-chili/).
""")

# ---------- Vegetable curry ----------
page("vegetable-curry","Creamy vegetable curry with chickpeas, cauliflower, potatoes and spinach in coconut milk, served in a pan with basmati rice",
"Vegetable Curry: Easy Coconut Chickpea Recipe in 40 Minutes","Vegetable curry",
"An easy vegetable curry with chickpeas, cauliflower, potatoes and spinach in a creamy coconut sauce, ready in 40 minutes. Vegan, freezer-friendly, with swaps.",
"Vegetarian",
"To make an easy vegetable curry, soften onion, garlic and ginger, stir in curry powder and tomato paste, then simmer potatoes, cauliflower and chickpeas in coconut milk and tomatoes for about 20 minutes until tender. Stir in spinach and lime juice and serve with rice or naan. It takes 40 minutes, serves 4 and is vegan.",
{"yield":"4","prepTime":"PT10M","cookTime":"PT30M","totalTime":"PT40M","category":"Dinner","cuisine":"Indian-inspired",
"ingredients":["2 tbsp vegetable oil","1 large onion, chopped","3 cloves garlic, finely chopped","1 tbsp grated fresh ginger","2 tbsp mild or medium curry powder","1 tsp ground cumin","2 tbsp tomato paste","2 medium potatoes (about 400 g), cut into 3/4 inch (2 cm) cubes","1 can (13.5 oz / 400 ml) coconut milk","1 can (14.5 oz / 410 g) diced tomatoes","1/2 cup (120 ml) water or vegetable stock","1 small head cauliflower (about 500 g), cut into small florets","1 can (15 oz / 425 g) chickpeas, drained and rinsed","1 tsp salt, plus more to taste","3 large handfuls (90 g) baby spinach","Juice of 1/2 lime","To serve: basmati rice or naan, and chopped cilantro"],
"steps":["Heat the oil in a large deep pan over medium heat. Add the onion and cook for 6 to 7 minutes until soft and golden.","Add the garlic and ginger and cook for 1 minute. Stir in the curry powder, cumin and tomato paste and cook for 1 minute more, stirring so the spices don't burn.","Add the potatoes, coconut milk, tomatoes, water and salt. Bring to a simmer, cover and cook for 8 minutes.","Add the cauliflower and chickpeas, stir, cover and simmer for 12 to 15 minutes, until the potatoes and cauliflower are tender when pierced with a knife.","Stir in the spinach until it wilts, then add the lime juice. Taste and add more salt if needed.","Serve over rice or with naan, scattered with cilantro."]},
[("Is this vegetable curry vegan?","Yes, as long as you use vegetable stock or water and check that your curry powder has no added dairy. Serve it with rice, or check the label on naan, as many recipes contain milk or yogurt."),
("Which vegetables can I use in curry?","Sweet potato, butternut squash, carrots, green beans, peas, peppers and zucchini all work. Add hard vegetables with the potatoes and quick-cooking ones in the last 5 minutes."),
("Can I freeze vegetable curry?","Yes. Cool it, then freeze it in portions. The potatoes can turn a little soft after thawing, so you can leave them out and add fresh ones when reheating. Reheat until steaming hot."),
("How do I make the curry spicier?","Use hot curry powder, add a chopped green chili with the garlic, or stir in chili flakes or cayenne a pinch at a time at the end.")],
[SRC_COLD,SRC_LEFT],
"This vegetable curry uses pantry staples: a can each of coconut milk, tomatoes and chickpeas. It's mild enough for kids, filling enough for a main meal, and tastes even better the next day.",
"Ingredients",
"""
## Easy swaps

| Instead of | Use |
| --- | --- |
| Potatoes | Sweet potato or butternut squash, same size cubes |
| Cauliflower | Broccoli, added for the last 8 minutes |
| Chickpeas | Red lentils (add 1/2 cup more water) or cubes of paneer |
| Coconut milk | Light coconut milk, for a thinner sauce |
| Spinach | Kale, frozen peas or chopped green beans |

## What do I serve with vegetable curry?

Basmati rice, naan or roti are the classic choices. A spoon of plain yogurt or a quick cucumber raita cools it down if you're not keeping it vegan. Leftovers make a good filling for wraps.

## How long does it keep?

Cool leftovers and refrigerate them within 2 hours. Eat them within 3 to 4 days, and reheat until steaming hot. The sauce thickens in the fridge, so add a splash of water.

Want more meat-free or one-pan dinners? Try [black bean burgers](/black-bean-burgers/), [one pot creamy tomato pasta](/one-pot-creamy-tomato-pasta/) or our [butter chicken](/butter-chicken/) for a meat version.
""")
