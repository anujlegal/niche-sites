import yaml
OUT="/home/claude/niche-sites/sites/dinnerideas/content/"
SRC_TEMP={"title":"FoodSafety.gov: Safe minimum internal temperatures chart (checked Dec 2026)","url":"https://www.foodsafety.gov/food-safety-charts/safe-minimum-internal-temperatures"}
SRC_LEFT={"title":"USDA FSIS: Leftovers and food safety (checked Dec 2026)","url":"https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/food-safety-basics/leftovers-and-food-safety"}
def mins(iso): return int(iso[2:-1])
def page(slug, fm, intro, tips, more):
    r=fm["recipe"]
    body=[intro,"",'<table class="left"><tr><th>Prep</th><th>Cook</th><th>Total</th><th>Serves</th></tr><tr><td>%d min</td><td>%d min</td><td>%d min</td><td>%s</td></tr></table>'%(mins(r["prepTime"]),mins(r["cookTime"]),mins(r["totalTime"]),fm.pop("servesLabel")),"","## Ingredients",""]
    body+=["- "+i for i in r["ingredients"]]
    body+=["","## Method",""]+["%d. %s"%(n+1,s) for n,s in enumerate(r["steps"])]
    body+=["","## Tips",""]+["- "+t for t in tips]+["","## More easy dinners","",more]
    text="---\n"+yaml.safe_dump(fm,sort_keys=False,allow_unicode=True,width=10000)+"---\n\n"+"\n".join(body)+"\n"
    assert "—" not in text and "–" not in text
    open(OUT+slug+".md","w").write(text); print(slug,len(text.split()))

page("lemon-pepper-chicken",{
"image":"/images/lemon-pepper-chicken.webp","imageAlt":"Lemon pepper chicken breasts seared golden in a cast iron skillet with lemon slices and parsley","imageW":1200,"imageH":675,
"title":"Lemon Pepper Chicken in 25 Minutes: Juicy Skillet Recipe",
"listTitle":"Lemon pepper chicken",
"description":"Easy lemon pepper chicken in 25 minutes: thin chicken breasts seared in one skillet with lemon zest, cracked black pepper and a quick butter pan sauce.",
"category":"30-minute dinners","type":"recipe","date":"2026-12-07",
"answer":"Slice 2 large chicken breasts into 4 thin cutlets, season with lemon zest, 1 1/2 tsp coarse black pepper, garlic powder and salt, then sear in oil over medium-high heat for 4 to 5 minutes per side until they reach 165°F (74°C). Finish with butter, lemon juice and a splash of broth for a quick pan sauce. Serves 4 in about 25 minutes.",
"recipe":{"yield":"4","prepTime":"PT10M","cookTime":"PT15M","totalTime":"PT25M","category":"Dinner","cuisine":"American",
"ingredients":["2 large boneless skinless chicken breasts (about 1 1/2 lb / 680 g)","2 lemons (zest of both, juice of 1, the other sliced)","1 1/2 tsp coarsely ground black pepper","1 tsp garlic powder","3/4 tsp salt","1/2 tsp onion powder","2 tbsp all-purpose flour (optional, for a golden crust)","2 tbsp olive oil","2 tbsp butter","1/3 cup (80 ml) chicken broth","Chopped parsley, to serve"],
"steps":["Slice each chicken breast in half horizontally to make 4 thin cutlets about 1/2 inch (1.5 cm) thick. Pat them dry.","Mix the lemon zest, black pepper, garlic powder, salt and onion powder. Rub it all over the chicken, then dust lightly with the flour if using.","Heat the oil in a large skillet over medium-high heat. Add the chicken and cook without moving for 4 to 5 minutes until golden underneath.","Flip and cook for another 4 to 5 minutes, until the thickest part reads 165°F (74°C) on a thermometer. Move the chicken to a plate.","Lower the heat to medium. Add the butter, lemon slices, lemon juice and broth, scraping up the browned bits, and simmer for 1 to 2 minutes until slightly thickened.","Return the chicken and any juices to the pan, spoon the sauce over and scatter with parsley."]},
"faq":[{"q":"What temperature should lemon pepper chicken be cooked to?","a":"Cook chicken to 165°F (74°C) in the thickest part, the safe minimum temperature for poultry listed by FoodSafety.gov. Thin cutlets get there in about 8 to 10 minutes in total."},
{"q":"Can I use store-bought lemon pepper seasoning?","a":"Yes. Use about 1 tbsp of a lemon pepper blend in place of the zest, pepper and salt, then taste the sauce before adding more salt because many blends are salty."},
{"q":"Can I make lemon pepper chicken with thighs?","a":"Boneless thighs work well and stay juicy. Cook them for 5 to 6 minutes per side, still to 165°F (74°C)."},
{"q":"How long does leftover lemon pepper chicken keep?","a":"Refrigerate it within 2 hours and eat within 3 to 4 days. Reheat until steaming hot, or slice it cold into salads and wraps."}],
"sources":[SRC_TEMP,SRC_LEFT],"servesLabel":"4"},
"Bright, peppery and ready in 25 minutes with one pan. Slicing the breasts into thin cutlets is the trick: they cook fast and stay juicy.",
["Do not skip patting the chicken dry, or it will steam instead of browning.","Coarse, freshly cracked pepper gives the best flavour; fine pre-ground pepper can taste dusty.","Serve with rice, mashed potatoes or a green salad to soak up the sauce.","Air fryer version: cook the seasoned cutlets at 380°F (190°C) for 10 to 12 minutes, flipping halfway, until 165°F (74°C)."],
"Short on time? Try [air fryer chicken breast](/air-fryer-chicken-breast/) or sweet-and-sticky [honey garlic chicken](/honey-garlic-chicken/). For a creamy pasta night, make [chicken alfredo](/chicken-alfredo/).")

page("teriyaki-salmon",{
"image":"/images/teriyaki-salmon.webp","imageAlt":"Teriyaki salmon fillet glazed and topped with sesame seeds and green onion, served with rice and broccoli","imageW":1200,"imageH":675,
"title":"Teriyaki Salmon in 20 Minutes with Homemade Sauce",
"listTitle":"Teriyaki salmon",
"description":"Easy teriyaki salmon in 20 minutes: pan-seared fillets glazed with a 5-ingredient homemade teriyaki sauce. Serve with rice and broccoli for a fast dinner.",
"category":"30-minute dinners","type":"recipe","date":"2026-12-07",
"answer":"Sear 4 salmon fillets in a hot oiled skillet for 4 minutes skin side down, flip and cook 2 to 3 minutes more. Pour in a sauce of 1/3 cup soy sauce, 2 tbsp honey, 1 tbsp rice vinegar, garlic, ginger and a cornstarch slurry, and simmer until glossy and the salmon reaches 145°F (63°C). Serves 4 in about 20 minutes.",
"recipe":{"yield":"4","prepTime":"PT8M","cookTime":"PT12M","totalTime":"PT20M","category":"Dinner","cuisine":"Japanese-inspired",
"ingredients":["4 salmon fillets (about 6 oz / 170 g each), skin on or off","1/2 tsp salt","1 tbsp neutral oil","1/3 cup (80 ml) soy sauce or tamari","2 tbsp honey or brown sugar","1 tbsp rice vinegar","2 tbsp water","2 garlic cloves, grated","1 tsp grated fresh ginger","1 tsp cornstarch mixed with 1 tbsp cold water","1 tsp sesame seeds and 2 green onions, sliced, to serve","Cooked rice and steamed broccoli, to serve"],
"steps":["Pat the salmon dry and season lightly with the salt.","Whisk the soy sauce, honey, rice vinegar, water, garlic and ginger in a small bowl. Keep the cornstarch slurry separate.","Heat the oil in a large nonstick skillet over medium-high heat. Add the salmon skin side (or presentation side) down and cook for 4 minutes until crisp and golden.","Flip the fillets and cook for 2 minutes. Lower the heat to medium.","Pour the sauce around the salmon and bring to a simmer. Stir in the cornstarch slurry and cook for 1 to 2 minutes, spooning the sauce over the fish, until thick and glossy and the salmon reaches 145°F (63°C) or flakes easily.","Serve over rice with broccoli, topped with sesame seeds and green onions."]},
"faq":[{"q":"How do I know when teriyaki salmon is done?","a":"FoodSafety.gov lists 145°F (63°C) as the safe minimum for fish, or until the flesh is opaque and separates easily with a fork. Pull it as soon as it gets there so it stays moist."},
{"q":"Can I use store-bought teriyaki sauce?","a":"Yes. Use about 1/2 cup of bottled teriyaki sauce in place of the homemade mix and skip the cornstarch if it is already thick."},
{"q":"Can I bake teriyaki salmon instead?","a":"Bake the fillets at 400°F (200°C) for 10 to 12 minutes, brushing with sauce halfway. Simmer the rest of the sauce with the slurry in a small pan and spoon it over."},
{"q":"How do I store and reheat leftover teriyaki salmon?","a":"Refrigerate within 2 hours and eat within 3 to 4 days. Reheat gently in a covered pan with a splash of water, or flake it cold over rice or salad."}],
"sources":[SRC_TEMP,SRC_LEFT],"servesLabel":"4"},
"Sticky, savoury salmon with a sauce you can make from pantry staples. Start the rice first and everything finishes at the same time.",
["Make it gluten free with tamari instead of soy sauce.","Honey can burn, so lower the heat once the sauce goes in.","Double the sauce if you like extra for the rice.","Frozen salmon works: thaw it overnight in the fridge and pat very dry before cooking."],
"More fish dinners: [air fryer salmon bites](/air-fryer-salmon-bites/), [garlic butter salmon and green beans](/garlic-butter-salmon-and-green-beans/) and quick [shrimp tacos](/shrimp-tacos/). Want a beef version of the same flavours? Make [beef stir fry](/beef-stir-fry/).")

page("black-bean-burgers",{
"image":"/images/black-bean-burgers.webp","imageAlt":"Homemade black bean burger on a toasted bun with lettuce, tomato, red onion and avocado, with sweet potato fries","imageW":1200,"imageH":675,
"title":"Black Bean Burgers That Hold Together: 30-Minute Recipe",
"listTitle":"Black bean burgers",
"description":"Easy black bean burgers that don't fall apart: canned beans, breadcrumbs, egg and smoky spices, pan-fried in 30 minutes. A filling vegetarian dinner.",
"category":"Vegetarian","type":"recipe","date":"2026-12-07",
"answer":"Drain and dry two 15-oz cans of black beans, bake or pat them dry, then mash with 1 egg, 2/3 cup breadcrumbs, sautéed onion and garlic, cumin, smoked paprika and salt. Shape 4 patties and pan-fry for 4 to 5 minutes per side until crisp and heated through. Drying the beans and adding breadcrumbs keeps them from falling apart. Serves 4 in 30 minutes.",
"recipe":{"yield":"4","prepTime":"PT15M","cookTime":"PT15M","totalTime":"PT30M","category":"Dinner","cuisine":"American",
"ingredients":["2 cans (15 oz / 425 g each) black beans, drained and rinsed","2 tbsp olive oil, divided","1/2 small onion, finely chopped","2 garlic cloves, minced","1 large egg","2/3 cup (about 50 g) dried breadcrumbs or panko","1/4 cup (25 g) grated Parmesan or shredded cheddar (optional)","1 tsp ground cumin","1 tsp smoked paprika","1/2 tsp chili powder","1/2 tsp salt","4 burger buns, toasted","Lettuce, tomato, red onion, avocado and your favourite sauce, to serve"],
"steps":["Spread the rinsed beans on a clean towel and pat them very dry. For the firmest burgers, spread them on a baking sheet and bake at 350°F (175°C) for 10 minutes while you prep.","Heat 1 tbsp oil in a large skillet over medium heat and cook the onion for 3 to 4 minutes until soft. Add the garlic for 30 seconds, then take off the heat.","In a bowl, mash the beans with a fork or potato masher, leaving some chunky. Mix in the egg, breadcrumbs, cheese if using, cumin, smoked paprika, chili powder, salt and the cooked onion.","Shape into 4 patties about 3/4 inch (2 cm) thick. If the mix feels wet, add 1 to 2 tbsp more breadcrumbs. Chill for 10 minutes if you have time.","Wipe the skillet, add the remaining 1 tbsp oil and heat over medium. Cook the patties for 4 to 5 minutes per side until crisp outside and hot all the way through. Flip gently with a wide spatula.","Serve on toasted buns with lettuce, tomato, red onion and avocado."]},
"faq":[{"q":"Why do my black bean burgers fall apart?","a":"Usually the beans are too wet. Pat them dry or bake them for 10 minutes, use enough breadcrumbs, and chill the patties briefly before cooking. Flip only once."},
{"q":"Can I make black bean burgers vegan?","a":"Yes. Replace the egg with a flax egg (1 tbsp ground flaxseed mixed with 3 tbsp water, rested 5 minutes) and leave out the cheese."},
{"q":"Can I freeze black bean burgers?","a":"Freeze raw or cooked patties between sheets of parchment for up to 3 months. Cook raw patties from frozen over medium-low heat, a few minutes longer per side."},
{"q":"Can I bake or air fry them instead?","a":"Bake on an oiled sheet at 400°F (200°C) for about 20 minutes, flipping halfway, or air fry at 375°F (190°C) for 10 to 12 minutes, flipping once."}],
"sources":[SRC_LEFT],"servesLabel":"4"},
"Hearty, smoky and made from two cans of beans. These hold together on the grill pan and in the bun, which is where most veggie burgers fail.",
["Leave some beans chunky for texture; a fully smooth mash turns mushy.","Leftover cooked patties keep in the fridge for 3 to 4 days; reheat in a skillet to crisp them again.","Add 1/2 cup cooked rice or quinoa for an even heartier patty.","Gluten free: use gluten-free breadcrumbs or quick oats."],
"More meat-free and easy ideas: [one-pot creamy tomato pasta](/one-pot-creamy-tomato-pasta/). Feeding meat eaters too? Try [slow cooker chili](/slow-cooker-chili/) or [sheet pan chicken fajitas](/sheet-pan-chicken-fajitas/).")
