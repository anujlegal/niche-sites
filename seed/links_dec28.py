R="/home/claude/niche-sites/sites/"
L={"menuprices":{"marcos-pizza-menu-prices":"Another Flavored Crust option: [Hungry Howie's menu prices](/hungry-howies-menu-prices/). Want the lowest price? See [cheapest pizza deals](/cheapest-pizza-deals/).",
"papa-murphys-menu-prices":"Comparing pizza chains? See [Hungry Howie's menu prices](/hungry-howies-menu-prices/) and [cheapest pizza deals](/cheapest-pizza-deals/).",
"dominos-deals":"How do these stack up against other chains? See [cheapest pizza deals](/cheapest-pizza-deals/) and [Hungry Howie's menu prices](/hungry-howies-menu-prices/).",
"pizza-hut-deals":"Compare every big chain's lowest price on [cheapest pizza deals](/cheapest-pizza-deals/).",
"mcdonalds-menu-prices":"All current offers, app deals and end dates are on [McDonald's deals](/mcdonalds-deals/). Heading out on January 1? See [fast food open on New Year's Day](/fast-food-open-new-years-day/).",
"chick-fil-a-menu-prices":"Chick-fil-A is open on New Year's Eve and New Year's Day 2027 (not Sundays this year). Other chains' holiday hours: [fast food open on New Year's Day](/fast-food-open-new-years-day/).",
"mcdonalds-breakfast-hours":"Cheaper breakfast: the $2 app sandwich and $4 Breakfast Meal Deal are on [McDonald's deals](/mcdonalds-deals/). Holiday hours: [fast food open on New Year's Day](/fast-food-open-new-years-day/)."},
"sendwishes":{"galentines-day-messages":"Writing to friends of any gender on February 14? See [Valentine's Day messages for friends](/valentines-day-messages-for-friends/).",
"valentines-day-messages":"For friends: [Valentine's Day messages for friends](/valentines-day-messages-for-friends/).",
"congratulations-messages":"Celebrating years at work? See [work anniversary messages](/work-anniversary-messages/).",
"retirement-wishes":"Not retiring yet? Mark the milestone with [work anniversary messages](/work-anniversary-messages/)."},
"dinnerideas":{"beef-stir-fry":"Prefer it from the air fryer? Try [air fryer steak bites](/air-fryer-steak-bites/) in 20 minutes.",
"air-fryer-pork-chops":"Cooking a whole tenderloin instead? See [air fryer pork tenderloin](/air-fryer-pork-tenderloin/), or try [air fryer steak bites](/air-fryer-steak-bites/).",
"honey-garlic-pork-chops":"The same glaze works on a roast: [air fryer pork tenderloin](/air-fryer-pork-tenderloin/).",
"garlic-butter-chicken-bites":"Same garlic butter, different meat: [air fryer steak bites](/air-fryer-steak-bites/)."}}
for site,d in L.items():
  for slug,line in d.items():
    p=R+f"{site}/content/{slug}.md"; s=open(p).read().rstrip("\n")
    tag='<script src="/copy.js" defer></script>'
    if s.endswith(tag): s=s[:-len(tag)].rstrip("\n")+"\n\n"+line+"\n\n"+tag+"\n"
    else: s=s+"\n\n"+line+"\n"
    open(p,"w").write(s); print(slug)
