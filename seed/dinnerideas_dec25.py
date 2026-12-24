src=open("/home/claude/niche-sites/seed/dinnerideas_dec19.py").read().split("\n# ---------- Valentine's Day ----------")[0].replace('"date":"2026-12-19"','"date":"2026-12-25"')
assert '"date":"2026-12-25"' in src
exec(src)

SRC_FSIS_CHICKEN={"title":"USDA FSIS: Chicken from farm to table, cooking frozen chicken (checked Dec 2026)","url":"https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/poultry/chicken-farm-table"}

# ---------- Air fryer frozen chicken breast ----------
page("air-fryer-frozen-chicken-breast","Air fryer frozen chicken breast: golden seasoned chicken breasts sliced on a white board with lemon wedges",
"Air Fryer Frozen Chicken Breast: No Thawing, Juicy in 30 Min","Air fryer frozen chicken breast",
"Cook frozen chicken breast in the air fryer with no thawing: 380°F for 22 to 28 minutes, seasoned after 10 minutes, with a times chart by size and safety tips.",
"Air fryer",
"Air fry frozen boneless chicken breasts at 380°F (195°C) for 10 minutes, brush with oil and season, then flip and cook 12 to 18 minutes more, until the thickest part reads 165°F (74°C). An 8 oz (225 g) breast usually takes 22 to 28 minutes in total. Separate breasts frozen together before they go in.",
{"yield":"2","prepTime":"PT3M","cookTime":"PT27M","totalTime":"PT30M","category":"Dinner","cuisine":"American",
"ingredients":["2 frozen boneless skinless chicken breasts, about 8 oz (225 g) each, frozen separately","1 tbsp olive oil","1/2 tsp salt","1/4 tsp black pepper","1 tsp smoked paprika","1/2 tsp garlic powder","1/2 tsp onion powder","1/2 tsp dried oregano or Italian seasoning","Oil spray for the basket"],
"steps":["Preheat the air fryer to 380°F (195°C) for 3 to 5 minutes. Lightly spray the basket.","Rinse nothing. Knock off any loose ice crystals and put the frozen breasts in the basket in a single layer with space between them. If two breasts are frozen together, run the outside under cold water just long enough to pry them apart.","Air fry for 10 minutes. This thaws and firms the surface so seasoning will stick.","Mix the salt, pepper, paprika, garlic powder, onion powder and oregano. Take the basket out, brush the top of each breast with oil and sprinkle with half the seasoning. Flip, brush and season the other side.","Air fry for 12 to 18 minutes more, depending on thickness. Start checking at 12 minutes: push an instant-read thermometer into the thickest part from the side.","Take the chicken out when it reads 165°F (74°C). Rest it for 5 minutes on a board, then slice across the grain."]},
[("Can you cook frozen chicken breast in the air fryer without thawing?","Yes. USDA FSIS says chicken can be cooked from frozen and that it takes about 50 percent longer than thawed chicken. An air fryer cooks like a small convection oven, so allow roughly 22 to 28 minutes for an 8 oz breast instead of about 18."),
("How long do you air fry frozen chicken breast at 400°F?","About 20 to 25 minutes for an 8 oz breast, but the outside can dry out before the middle is done. We prefer 380°F (195°C), which cooks the center more evenly. Go by the thermometer, not the clock."),
("Why season after 10 minutes?","Spices slide off ice and burn on a wet surface. After 10 minutes the outside is thawed and dry enough for oil and seasoning to stick."),
("Is it safe if the chicken is a little pink?","Color is not a reliable sign. The safe minimum for chicken is 165°F (74°C) measured in the thickest part, per FoodSafety.gov. Pink meat that has reached 165°F is safe, and white meat below it is not."),
("How long do leftovers keep?","Refrigerate within 2 hours and eat within 3 to 4 days, or freeze cooked chicken for up to 4 months for best quality. Reheat at 350°F (175°C) for 4 to 5 minutes.")],
[SRC_FSIS_CHICKEN,SRC_TEMP,SRC_COLD,SRC_LEFT],
"Forgot to take the chicken out of the freezer? You can still have juicy chicken breast for dinner in about 30 minutes, straight from frozen, with no thawing.",
"Air fryer frozen chicken breast",
"""
## Frozen chicken breast air fryer times

| Frozen breast size | Temperature | Total time | Fresh breast for comparison |
| --- | --- | --- | --- |
| Small, 5 to 6 oz (140 to 170 g) | 380°F (195°C) | 18 to 22 minutes | 12 to 15 minutes |
| Medium, 7 to 8 oz (200 to 225 g) | 380°F (195°C) | 22 to 28 minutes | 16 to 18 minutes |
| Large, 10 to 12 oz (285 to 340 g) | 360°F (180°C) | 30 to 38 minutes | 20 to 24 minutes |
| Tenderloins (frozen loose) | 400°F (200°C) | 12 to 15 minutes | 8 to 10 minutes |

These are starting points, not promises: air fryers vary, and a breast frozen in a thick block takes longer than a flat one. Lower the heat for large breasts so the outside doesn't dry out before the center reaches 165°F (74°C).

## What not to do with frozen chicken

- **Don't cook frozen chicken in a slow cooker or microwave.** USDA FSIS says to thaw it first for those methods.
- **Don't cook breasts frozen together in a block.** The middle stays raw. Separate them first.
- **Don't add sauce at the start.** Sticky sauces like honey garlic burn. Brush them on in the last 3 to 4 minutes.

## Flavor ideas

- **Lemon pepper:** season with lemon pepper and garlic powder, finish with lemon juice. See [lemon pepper chicken](/lemon-pepper-chicken/).
- **Honey garlic:** brush with the sauce from our [honey garlic chicken](/honey-garlic-chicken/) for the last 4 minutes.
- **Cajun:** swap the paprika mix for 2 tsp Cajun seasoning.

## What to serve with it

Microwave rice, a bagged salad or air fryer vegetables you add for the last 10 minutes (broccoli florets tossed in oil work well). For fresh or thawed chicken, use our [air fryer chicken breast](/air-fryer-chicken-breast/) times, or try [air fryer chicken thighs](/air-fryer-chicken-thighs/) and [garlic butter chicken bites](/garlic-butter-chicken-bites/).
""")

# ---------- Honey garlic pork chops ----------
page("honey-garlic-pork-chops","Honey garlic pork chops: a seared pork chop with green beans and a lemon wedge on a white plate",
"Honey Garlic Pork Chops: 25-Minute Skillet Dinner","Honey garlic pork chops",
"Honey garlic pork chops in 25 minutes: seared boneless chops in a sticky honey, soy and garlic glaze, cooked to 145°F, with an air fryer method and sides.",
"30-minute dinners",
"Season 4 boneless pork chops about 1 inch thick and sear in an oiled skillet over medium-high heat for 4 to 5 minutes per side, until 145°F (63°C) inside. Rest them, then simmer 1/3 cup honey, 3 tbsp soy sauce, 1 tbsp vinegar and 5 cloves of garlic in the pan for 2 minutes and spoon the glaze over. Total time is about 25 minutes.",
{"yield":"4","prepTime":"PT8M","cookTime":"PT17M","totalTime":"PT25M","category":"Dinner","cuisine":"American",
"ingredients":["4 boneless pork chops, about 1 inch (2.5 cm) thick, 6 to 7 oz (170 to 200 g) each","1/2 tsp salt","1/2 tsp black pepper","1/2 tsp garlic powder","1 tbsp vegetable or olive oil","1 tbsp butter","5 cloves garlic, finely chopped","1/3 cup (110 g) honey","3 tbsp low-sodium soy sauce","1 tbsp rice vinegar or apple cider vinegar","1/4 tsp red pepper flakes (optional)","2 green onions, sliced, to serve"],
"steps":["Take the chops out of the fridge 10 minutes before cooking if you can. Pat them dry and season both sides with the salt, pepper and garlic powder.","Whisk the honey, soy sauce, vinegar and pepper flakes in a small bowl.","Heat the oil in a large skillet over medium-high heat until it shimmers. Add the chops and leave them alone for 4 to 5 minutes, until a deep golden crust forms.","Flip and cook 3 to 5 minutes more, until a thermometer in the center reads 145°F (63°C). Move the chops to a plate and rest them for 3 minutes.","Turn the heat to medium-low. Add the butter and garlic to the pan and stir for 30 to 60 seconds, until fragrant.","Pour in the honey mixture, scraping up the browned bits, and simmer for 1 to 2 minutes, until it thickens enough to coat a spoon.","Return the chops and any juices to the pan, turn them in the glaze for 30 seconds and serve topped with green onions."]},
[("What temperature should pork chops be cooked to?","145°F (63°C) in the thickest part, followed by a 3-minute rest, according to FoodSafety.gov. At that temperature the center may still be slightly pink, which is fine."),
("How do I keep pork chops from drying out?","Use chops at least 3/4 inch thick, don't move them while they sear, and take them off the heat as soon as they reach 145°F. Thin chops overcook in the time it takes to brown them."),
("Can I use bone-in pork chops?","Yes. Bone-in chops of the same thickness need 1 to 3 minutes more per side. Check the temperature near the bone without touching it."),
("Can I make honey garlic pork chops in the air fryer?","Yes. Brush seasoned chops with oil and air fry at 400°F (200°C) for 10 to 14 minutes, flipping halfway, until 145°F (63°C). Simmer the glaze in a small pan for 2 minutes and spoon it over after resting."),
("How long do leftovers keep?","Refrigerate within 2 hours and eat within 3 to 4 days. Reheat gently in a covered pan with a splash of water so the glaze loosens and the pork doesn't dry out.")],
[SRC_TEMP,SRC_COLD,SRC_LEFT],
"The same sticky honey garlic glaze that people love on chicken works beautifully on pork chops, and the whole dinner takes one pan and about 25 minutes.",
"Honey garlic pork chops",
"""
## Pork chop cooking times

| Chop | Thickness | Stovetop, medium-high | Air fryer, 400°F (200°C) |
| --- | --- | --- | --- |
| Boneless, thin | 1/2 inch | 2 to 3 minutes per side | 7 to 9 minutes |
| Boneless, standard | 1 inch | 4 to 5 minutes, then 3 to 5 | 10 to 14 minutes |
| Bone-in | 1 inch | 5 to 6 minutes, then 4 to 6 | 12 to 16 minutes |

Every chop should reach 145°F (63°C) and rest 3 minutes. Times are a guide; your pan, stove and chop size change them.

## Swaps

- **No soy sauce:** use tamari (gluten free) or coconut aminos, and add a pinch more salt.
- **Spicier:** add 1 tsp sriracha or chili garlic sauce to the glaze.
- **Chicken instead:** the same glaze is in our [honey garlic chicken](/honey-garlic-chicken/), and it also works on [honey garlic salmon](/honey-garlic-salmon/) and [honey garlic shrimp](/honey-garlic-shrimp/).

## What to serve with honey garlic pork chops

Steamed rice to catch the sauce, roasted or steamed green beans, or fried rice like our [chicken fried rice](/chicken-fried-rice/) made without the chicken. Prefer a plain chop? Try our [air fryer pork chops](/air-fryer-pork-chops/).
""")
