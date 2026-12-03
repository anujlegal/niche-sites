import yaml
def recipe(slug,title,listTitle,desc,cat,answer,r,intro,tips,faq,order):
    body=intro+"\n\n"
    body+=f'<table class="left"><tr><th>Prep</th><th>Cook</th><th>Total</th><th>Serves</th></tr><tr><td>{r["prepLabel"]}</td><td>{r["cookLabel"]}</td><td>{r["totalLabel"]}</td><td>{r["yield"]}</td></tr></table>\n\n'
    body+="## Ingredients\n\n"+"\n".join(f"- {i}" for i in r["ingredients"])+"\n\n## Method\n\n"+"\n".join(f"{n+1}. {s}" for n,s in enumerate(r["steps"]))+"\n\n## Tips\n\n"+"\n".join(f"- {t}" for t in tips)+"\n"
    for k in ("prepLabel","cookLabel","totalLabel"): r.pop(k)
    fm=dict(title=title,listTitle=listTitle,description=desc,category=cat,type="recipe",date="2026-12-01",featured=order<=3,order=order,answer=answer,recipe=r,faq=[dict(q=q,a=a) for q,a in faq])
    open(f"sites/dinnerideas/content/{slug}.md","w").write("---\n"+yaml.safe_dump(fm,allow_unicode=True,sort_keys=False)+"---\n\n"+body)

recipe("garlic-butter-salmon-and-green-beans","Garlic Butter Salmon and Green Beans (One Pan, 25 Minutes)","Garlic butter salmon and green beans",
"Salmon fillets and green beans roasted on one tray with garlic butter and lemon. Ready in 25 minutes with one pan to wash.","30-minute dinners",
"Roast salmon fillets and green beans on one tray at 200°C (400°F) for 12 to 15 minutes, brushed with butter, garlic and lemon. The salmon is done when it flakes easily and reaches 63°C (145°F) in the thickest part.",
{"yield":"4","prepTime":"PT10M","cookTime":"PT15M","totalTime":"PT25M","prepLabel":"10 min","cookLabel":"15 min","totalLabel":"25 min","category":"Dinner","cuisine":"American",
"ingredients":["4 salmon fillets, about 150 g (5 oz) each","400 g (14 oz) green beans, trimmed","3 tbsp butter, melted","3 garlic cloves, finely chopped","1 lemon, half juiced and half sliced","2 tbsp olive oil","1 tsp salt, divided","1/2 tsp black pepper","2 tbsp chopped parsley"],
"steps":["Heat the oven to 200°C (400°F). Line a large baking tray with baking paper.","Toss the green beans with the olive oil, half the salt and the pepper, and spread them around the edges of the tray.","Put the salmon in the middle, skin side down. Mix the melted butter, garlic, lemon juice and remaining salt, and brush it over the fish.","Lay the lemon slices on the beans and roast for 12 to 15 minutes, until the salmon flakes easily and the beans are tender with a few browned spots.","Scatter with parsley and spoon the buttery juices from the tray over the salmon before serving."]},
"Salmon is one of the fastest proteins to cook well. Putting it on the same tray as the beans means everything finishes at once and the beans pick up the garlic butter.",
["Thicker fillets need the full 15 minutes; thin tail pieces can be done in 10.","Swap green beans for asparagus or broccoli florets; cooking time stays about the same.","Serve with rice or crusty bread to mop up the butter."],
[("What temperature should salmon be cooked to?","US food safety guidance is 63°C (145°F) in the thickest part."),("Can I use frozen salmon?","Yes. Thaw it overnight in the fridge and pat it dry first, or roast from frozen for about 20 to 22 minutes.")],1)

recipe("sheet-pan-chicken-fajitas","Sheet Pan Chicken Fajitas (30 Minutes)","Sheet pan chicken fajitas",
"Spiced chicken strips, peppers and onions roasted on one tray and wrapped in warm tortillas. An easy 30-minute family dinner.","30-minute dinners",
"Toss sliced chicken breast, peppers and onion with oil, chilli powder, cumin, smoked paprika, garlic powder and salt, roast at 220°C (425°F) for 18 to 20 minutes until the chicken reaches 74°C (165°F), then serve in warm tortillas with lime.",
{"yield":"4","prepTime":"PT10M","cookTime":"PT20M","totalTime":"PT30M","prepLabel":"10 min","cookLabel":"20 min","totalLabel":"30 min","category":"Dinner","cuisine":"Tex-Mex",
"ingredients":["600 g (1.3 lb) boneless chicken breast, cut into thin strips","3 bell peppers in mixed colours, sliced","1 large red onion, sliced","3 tbsp olive oil","2 tsp chilli powder","1 tsp ground cumin","1 tsp smoked paprika","1/2 tsp garlic powder","1 tsp salt","8 small flour tortillas","1 lime, cut into wedges","To serve: sour cream, salsa, avocado, coriander"],
"steps":["Heat the oven to 220°C (425°F).","In a large bowl, mix the oil and all the spices with the salt. Add the chicken, peppers and onion and toss until coated.","Spread everything over two baking trays in a single layer, so it roasts instead of steaming.","Roast for 18 to 20 minutes, stirring once, until the chicken is cooked through and the peppers are soft and charred at the edges.","Warm the tortillas in a dry pan or wrapped in foil in the oven for the last 5 minutes. Squeeze lime over the tray and serve with your toppings."]},
"Fajitas usually mean standing over a smoking pan. Roasting them on trays gets the same charred edges with almost no effort.",
["Use two trays: crowding one tray makes the vegetables soggy.","Chicken thighs work too and stay juicier; add 3 to 5 minutes.","Leftovers make good burrito bowls with rice and beans."],
[("Can I make fajitas ahead?","Mix the chicken with the spices up to a day ahead and keep it covered in the fridge."),("What temperature should chicken reach?","74°C (165°F) in the thickest piece.")],2)

recipe("air-fryer-chicken-thighs","Crispy Air Fryer Chicken Thighs","Air fryer chicken thighs",
"Juicy bone-in chicken thighs with crisp skin, cooked in the air fryer in about 25 minutes with a simple garlic and paprika rub.","Air fryer",
"Pat bone-in, skin-on chicken thighs dry, rub with oil, salt, garlic powder and paprika, and air fry skin side down at 190°C (380°F) for 10 minutes, then skin side up for 12 to 15 minutes until the skin is crisp and the meat reaches 74°C (165°F).",
{"yield":"4","prepTime":"PT5M","cookTime":"PT25M","totalTime":"PT30M","prepLabel":"5 min","cookLabel":"25 min","totalLabel":"30 min","category":"Dinner","cuisine":"American",
"ingredients":["8 bone-in, skin-on chicken thighs","1 tbsp olive oil","1 1/2 tsp salt","1 tsp garlic powder","1 tsp smoked paprika","1/2 tsp onion powder","1/2 tsp black pepper"],
"steps":["Pat the chicken thighs very dry with kitchen paper. Dry skin is the secret to crisp skin.","Rub with the oil, then mix the salt and spices and season the thighs all over.","Place skin side down in the air fryer basket in a single layer, working in batches if needed. Cook at 190°C (380°F) for 10 minutes.","Turn skin side up and cook for 12 to 15 minutes more, until the skin is deep golden and crisp and the meat reaches 74°C (165°F) next to the bone.","Rest for 5 minutes before serving so the juices settle."]},
"Bone-in thighs are hard to overcook and the air fryer turns the skin crisp without a pan of hot oil.",
["Leave space between pieces; overlapping thighs steam.","For boneless thighs, cook 12 to 14 minutes in total at the same temperature.","A squeeze of lemon or a spoon of hot honey at the end lifts the whole dish."],
[("Do I need to preheat the air fryer?","Preheating for 3 minutes gives slightly crisper skin but is not essential; add 2 minutes if you skip it."),("Why is my chicken skin not crispy?","Usually the skin was wet or the basket was crowded. Dry the chicken well and cook in batches.")],3)

recipe("one-pot-creamy-tomato-pasta","One-Pot Creamy Tomato Pasta (20 Minutes)","One-pot creamy tomato pasta",
"Pasta cooked straight in a garlicky tomato sauce with a splash of cream and parmesan. One pot, 20 minutes, no draining.","30-minute dinners",
"Simmer the pasta directly in a mix of crushed tomatoes, stock, garlic and seasoning for 10 to 12 minutes, stirring often, until it is tender and the sauce has thickened, then stir in cream, parmesan and basil.",
{"yield":"4","prepTime":"PT5M","cookTime":"PT15M","totalTime":"PT20M","prepLabel":"5 min","cookLabel":"15 min","totalLabel":"20 min","category":"Dinner","cuisine":"Italian",
"ingredients":["350 g (12 oz) short pasta such as penne or rigatoni","2 tbsp olive oil","4 garlic cloves, sliced","1/2 tsp chilli flakes (optional)","400 g (14 oz) can crushed tomatoes","750 ml (3 cups) vegetable or chicken stock","1 tsp salt","120 ml (1/2 cup) double cream","40 g (1/2 cup) grated parmesan, plus extra to serve","A handful of basil leaves"],
"steps":["Warm the oil in a wide, deep pan over medium heat. Add the garlic and chilli flakes and cook for 1 minute, until fragrant but not brown.","Add the tomatoes, stock, salt and dry pasta. Bring to the boil, stirring.","Lower to a lively simmer and cook for 10 to 12 minutes, stirring every couple of minutes so nothing sticks, until the pasta is tender and most of the liquid is absorbed.","Take off the heat and stir in the cream and parmesan. If it looks too thick, add a splash of water.","Tear in the basil and serve with extra parmesan."]},
"Cooking the pasta in the sauce means the starch thickens it naturally, so you get a silky sauce without a separate pan of water.",
["Use a wide pan so the pasta stays covered by liquid as it cooks.","Stir in a few handfuls of spinach with the cream for extra greens.","For a lighter version, swap the cream for mascarpone or skip it and add more parmesan."],
[("Can I use spaghetti?","Yes. Break it in half to fit the pan and stir often in the first few minutes so it does not clump.")],4)

recipe("air-fryer-salmon-bites","Air Fryer Salmon Bites With Honey Garlic Glaze","Air fryer salmon bites",
"Bite-size salmon cubes air fried in 8 minutes and tossed in a sticky honey garlic soy glaze. Great with rice and greens.","Air fryer",
"Cut salmon into 2.5 cm (1 inch) cubes, toss with oil, salt and pepper, air fry at 200°C (400°F) for 7 to 8 minutes, then toss with a quick glaze of honey, soy sauce, garlic and a little rice vinegar.",
{"yield":"3","prepTime":"PT10M","cookTime":"PT8M","totalTime":"PT18M","prepLabel":"10 min","cookLabel":"8 min","totalLabel":"18 min","category":"Dinner","cuisine":"Asian-inspired",
"ingredients":["500 g (1.1 lb) skinless salmon fillet, cut into 2.5 cm (1 inch) cubes","1 tbsp neutral oil","1/2 tsp salt","1/4 tsp black pepper","2 tbsp honey","2 tbsp soy sauce","1 garlic clove, grated","1 tsp rice vinegar","Sesame seeds and sliced spring onion to serve"],
"steps":["Toss the salmon cubes with the oil, salt and pepper.","Air fry at 200°C (400°F) in a single layer for 7 to 8 minutes, shaking the basket halfway.","While the salmon cooks, stir the honey, soy sauce, garlic and rice vinegar in a small pan over medium heat for 1 to 2 minutes until slightly sticky.","Toss the hot salmon in the glaze and finish with sesame seeds and spring onion."]},
"Cutting salmon into cubes gives you more crispy edges and cuts the cooking time to under 10 minutes.",
["Cut the pieces the same size so they cook evenly.","Serve over rice with steamed broccoli or cucumber salad."],
[("How do I know the salmon is done?","It turns opaque and flakes when pressed. The safe internal temperature is 63°C (145°F).")],5)
print("ok")
