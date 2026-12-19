import html, glob, re, os, yaml, datetime
OUT="/home/claude/niche-sites/sites/sendwishes/content/"
MINE={"sympathy-messages","mothers-day-messages","easter-wishes"}
existing=set()
for f in glob.glob(OUT+"*.md"):
    if os.path.basename(f)[:-3] in MINE: continue
    for m in re.findall(r'<div class="copy"><p>(.*?)</p>',open(f).read()): existing.add(html.unescape(m).strip().lower())
seen=set()
assert datetime.date(2027,3,7).strftime("%A")=="Sunday" and datetime.date(2027,3,28).strftime("%A")=="Sunday" and datetime.date(2027,5,9).strftime("%A")=="Sunday"
def page(slug,alt,title,lt,desc,cat,answer,faq,intro,sections,outro,sources=None):
    n=sum(len(m) for _,m in sections)
    b=[intro,""]
    for h,msgs in sections:
        b+=[f"## {h}",""]
        for m in msgs:
            k=m.strip().lower(); assert k not in existing and k not in seen,m; seen.add(k)
            b.append(f'<div class="copy"><p>{html.escape(m)}</p><button type="button">Copy</button></div>')
        b.append("")
    b.append(outro.strip())
    fm={"image":f"/images/{slug}.webp","imageAlt":alt,"imageW":1200,"imageH":675,"title":title.format(n=n),"listTitle":lt,"description":desc.format(n=n),"category":cat,"answer":answer,"faq":[{"q":q,"a":a} for q,a in faq]}
    if sources: fm["sources"]=[{"title":t,"url":u} for t,u in sources]
    fm["date"]="2026-12-20"
    text="---\n"+yaml.safe_dump(fm,sort_keys=False,allow_unicode=True,width=10000)+"---\n\n"+"\n".join(b)+"\n"
    assert "—" not in text and "–" not in text
    open(OUT+slug+".md","w").write(text); print(slug,n,len(fm["description"]),len(answer.split()),len(fm["title"]))

# ---------- Sympathy ----------
page("sympathy-messages","Sympathy messages: a blank cream card and envelope beside white lilies and a lit candle on a linen table",
"Sympathy Messages: {n} Kind Words for a Card or Text","Sympathy messages",
"{n} sympathy messages for a card, text or email: short condolences, words for the loss of a parent, a coworker, a pet, religious messages and what to avoid.",
"Sympathy",
"A good sympathy message is short, sincere and names the person who died if you knew them. For example: I'm so sorry about your mum. She was always kind to me, and I'll miss her. I'm thinking of you and here for anything you need. You don't need to fix the grief, only show that you care.",
[("What do you write in a sympathy card if you didn't know the person who died?","Focus on the person you're writing to: I'm so sorry for your loss. I'm thinking of you and your family. Offering one specific kind of help is better than a general offer."),
("Is it OK to send condolences by text?","Yes, especially to a friend or coworker, or as a first message. Keep it short and don't expect a reply. A card or call later is a kind follow-up."),
("What should you not say in a sympathy message?","Avoid lines that explain or judge the loss, such as everything happens for a reason, at least they lived a long life, or I know exactly how you feel. Simple words are kinder."),
("How do you end a sympathy card?","With sympathy, with love, thinking of you or with deepest condolences all work. Choose the one that matches how close you are.")],
"Finding words after a death is hard, and most people worry about saying the wrong thing. These sympathy messages are simple on purpose. Pick one, add the name of the person who died, and add a memory if you have one.",[
("Short sympathy messages",[
"I'm so sorry for your loss.",
"Thinking of you and holding you close in my heart.",
"With deepest sympathy at this sad time.",
"Sending you love and strength today.",
"I'm here for you, now and in the weeks ahead.",
"There are no words. Just know I care.",
"Wishing you peace and comfort as you grieve.",
"So sorry. I'm only a phone call away.",
"My heart goes out to you and your family.",
"Holding you in my thoughts."]),
("Sympathy messages for a friend",[
"I'm so sorry about your dad. I know how much he meant to you. I'm here to listen whenever you want to talk.",
"You don't have to reply to this. I just want you to know I'm thinking of you every day.",
"I'll drop dinner round on Thursday. No need to answer the door, I'll leave it on the step.",
"Your mum welcomed me like one of her own. I'll miss her laugh. Sending you all my love.",
"Grief has no timetable. Whenever you need a walk, a coffee or a quiet sofa, I'm here.",
"I wish I could take some of this pain away. Please lean on me as much as you need.",
"I'm so sorry. Losing a sister is losing part of your story. I'm holding you in my heart."]),
("Sympathy messages for the loss of a parent",[
"Your father was a good and generous man, and he was so proud of you. I'm so sorry.",
"Losing a mother changes everything. I'm thinking of you and wishing you gentle days.",
"May the love your mum gave you carry you through this time.",
"Your dad's stories and kindness will stay with everyone who knew him. Deepest sympathy.",
"I hope memories of your mother bring you comfort, now and in the years to come.",
"Sending love to you and your family as you say goodbye to your dad."]),
("Sympathy messages for a coworker",[
"Everyone on the team is thinking of you. Please take all the time you need.",
"I'm very sorry for your loss. Don't worry about work, we've got things covered.",
"With heartfelt sympathy from all of us in the office.",
"I was so sorry to hear about your loss. If there's anything I can take off your plate, just say.",
"Please accept our sincere condolences. We're here when you're ready to come back.",
"Thinking of you and your family. Wishing you strength and peace."]),
("Religious sympathy messages",[
"May God give you comfort and peace in the days ahead.",
"Praying for you and your family as you grieve.",
"May your loved one rest in peace, and may you feel God's love around you.",
"Holding you up in prayer. May the Lord be close to you now.",
"May the God of all comfort surround you with His peace.",
"Wishing you faith and strength. Your loved one is in my prayers."]),
("Sympathy messages for the loss of a pet",[
"I'm so sorry about Max. He was lucky to have someone who loved him so much.",
"Losing a pet is losing family. Thinking of you today.",
"She had the best life with you. Sending you a big hug.",
"Your home will feel so quiet. I'm sorry for your loss, and here if you want to share stories.",
"Thank you for giving him such a happy, loved life. I'm so sorry he's gone."]),
("Sympathy messages to send later",[
"Thinking of you today. I know the first months can be the hardest.",
"Just checking in. How are you really doing?",
"I was thinking of your mum today and smiled. I hope you're looking after yourself.",
"No reason for this message except that I care about you and haven't forgotten."]),
],"""
## When should I send a sympathy message?

As soon as you hear the news is best, but it is never too late. A message weeks or months later, or on an anniversary, often means even more, because most of the cards have stopped arriving.

## What can I offer to do?

A specific offer is easier to accept than "let me know if you need anything." Offer a meal, a school run, dog walking, help with paperwork or just a visit.

For gentler everyday notes, see our [get well soon messages](/get-well-soon-messages/) and [good morning messages](/good-morning-messages/).
""")

# ---------- Mother's Day ----------
page("mothers-day-messages","Mother's Day messages: a bouquet of pink tulips and daffodils, a blank folded card and a cup of tea on a sunny breakfast table",
"Mother's Day Messages 2027: {n} Card Wishes for Mum and Mom","Mother's Day messages",
"{n} Mother's Day messages for 2027: short card wishes, words for mum or mom from a son or daughter, funny lines, grandma, new mums and missed mothers.",
"Holiday wishes",
"A good Mother's Day message thanks your mum for something real and tells her what she means to you. For example: Happy Mother's Day, Mum. Thank you for every lift, every packed lunch and every time you believed in me first. In 2027, UK Mothering Sunday is March 7 and US Mother's Day is May 9.",
[("When is Mother's Day 2027?","In the UK and Ireland, Mothering Sunday is Sunday, March 7, 2027, three weeks before Easter. In the US and Canada, Mother's Day is the second Sunday in May, which is May 9, 2027."),
("What do you write in a Mother's Day card?","Start with Happy Mother's Day, thank her for one specific thing, and end with love. One true memory or detail is worth more than a long poem."),
("What can I write for a mum who has died?","Something gentle that keeps her memory close, such as: Thinking of you today, Mum, and missing you always. You can also send a kind note to someone else who has lost their mother."),
("Is it Mum or Mom?","Mum is used in the UK, Ireland, Australia and New Zealand, and Mom in the US and Canada. Use whatever you call her, and the messages below work with either.")],
"Whether you're writing a card for Mothering Sunday in March or Mother's Day in May, these messages are ready to copy. Swap Mum for Mom or Mam, add a memory only you two share, and sign it with love.",[
("Short Mother's Day messages",[
"Happy Mother's Day to the best mum in the world.",
"Thank you for everything, Mum. I love you.",
"Happy Mother's Day! You make every day better.",
"To my first friend and forever hero: Happy Mother's Day.",
"Love you more than words, Mum. Enjoy your day.",
"Happy Mother's Day to the heart of our family.",
"You deserve breakfast in bed and so much more. Happy Mother's Day!",
"Mum, you're simply the best. Happy Mother's Day.",
"Sending you a big hug and all my love today.",
"Happy Mother's Day to the woman who taught me everything."]),
("Mother's Day messages from a daughter",[
"Mum, the older I get, the more I see you in me, and I couldn't be prouder.",
"Thank you for every late-night chat, every hug and every bit of honest advice. Happy Mother's Day.",
"You showed me how to be strong and kind at the same time. I love you, Mum.",
"Happy Mother's Day to my mum and my best friend. I'm so lucky to have both in one person.",
"Everything good in my life started with you. Happy Mother's Day.",
"Thank you for teaching me to cook, to drive and to stand up for myself. Happy Mother's Day, Mum.",
"I still call you first with good news, and I always will. Happy Mother's Day."]),
("Mother's Day messages from a son",[
"Mum, thank you for your patience, especially in my teenage years. Happy Mother's Day.",
"I don't say it often enough: thank you for everything you've done for me. Love you.",
"You've cheered me on from the first day. Today I'm cheering for you. Happy Mother's Day.",
"Happy Mother's Day, Mum. Every good habit I have, I learned from you. The bad ones were Dad.",
"However far I go, you're always home. Happy Mother's Day.",
"Thanks for every match you watched in the rain, Mum. Happy Mother's Day."]),
("Funny Mother's Day messages",[
"Happy Mother's Day! Thanks for not selling me when I was a toddler.",
"Mum, I'm sorry for everything I did between ages 13 and 19. Happy Mother's Day.",
"Happy Mother's Day to the woman who knew I was lying before I'd finished the sentence.",
"Thanks for raising me. I turned out pretty great, so really this card is a thank-you to both of us.",
"You're the reason I check the weather and pack a jacket. Happy Mother's Day!",
"Happy Mother's Day! I promise to call more. Starting next week."]),
("Mother's Day messages for grandma, wife and new mums",[
"Happy Mother's Day, Grandma. Thank you for the cuddles, the cake and the endless stories.",
"Happy Mother's Day to my wife. Watching you with our children makes me love you even more.",
"To an amazing mum and an even better partner: thank you for everything you do. Happy Mother's Day.",
"Happy first Mother's Day! You're already doing an incredible job.",
"Happy Mother's Day to my mother-in-law. Thank you for welcoming me into your family.",
"Happy Mother's Day to a wonderful step-mum. Thank you for choosing to love us.",
"To my sister on Mother's Day: your kids are lucky, and so am I."]),
("Mother's Day messages for a mum who has passed",[
"Missing you today and every day, Mum. Your love is still with me.",
"Happy Mother's Day in heaven, Mum. I carry you in everything I do.",
"Thinking of you today, Mum, and smiling at all the memories.",
"To a friend who's missing her mum today: I'm thinking of you and sending love.",
"Mother's Day isn't easy without your mum. I hope today is gentle with you."]),
],"""
## When is Mother's Day 2027?

| Country | Date in 2027 | Rule |
| --- | --- | --- |
| UK and Ireland | Sunday, March 7 | Mothering Sunday, the fourth Sunday of Lent, three weeks before Easter |
| US and Canada | Sunday, May 9 | The second Sunday in May |

## What can I add to the card?

A small photo of the two of you, a plan for a day out together, or a promise you'll keep (cooking Sunday dinner, a long phone call) makes the message feel personal.

You might also like our [birthday wishes for mom](/birthday-wishes-for-mom/), [Easter wishes](/easter-wishes/) and [thank you messages for teachers](/thank-you-messages-for-teachers/).
""",[("Office Holidays: Mothering Sunday in the United Kingdom (checked Dec 2026)","https://www.officeholidays.com/holidays/united-kingdom/mothering-sunday"),
("PublicHolidays.co.uk: Mother's Day 2027 and 2028 (updated 5 Dec 2026)","https://publicholidays.co.uk/mothers-day/"),
("The Old Farmer's Almanac: When is Easter in 2027? (22 Oct 2026)","https://www.almanac.com/content/when-easter")])

# ---------- Easter ----------
page("easter-wishes","Easter wishes: pastel painted Easter eggs in a woven basket with daffodils and a blank white card on a wooden table",
"Easter Wishes 2027: {n} Happy Easter Messages to Copy","Easter wishes",
"{n} Easter wishes for 2027: short Happy Easter messages, religious blessings, wishes for family, friends and coworkers, funny lines and words for kids.",
"Holiday wishes",
"A simple Easter wish names the day and adds a warm hope, such as: Happy Easter! Wishing you a day full of sunshine, family and far too much chocolate. For a religious card: He is risen! Wishing you the joy and hope of Easter. Easter Sunday 2027 falls on March 28, with Good Friday on March 26.",
[("When is Easter 2027?","Easter Sunday is March 28, 2027, and Good Friday is March 26. Orthodox Easter is later, on May 2, 2027."),
("What do you write in an Easter card?","Happy Easter plus one warm wish is enough: a happy day with family, spring sunshine, or for a religious card, the joy and peace of the risen Lord. Add a personal line if it's for someone close."),
("What is a religious Easter greeting?","He is risen is a traditional Easter greeting, and the reply is He is risen indeed. Wishing you a blessed Easter is a softer way to say it in a card."),
("Can I say Happy Easter at work?","Yes. Happy Easter or have a lovely Easter weekend is fine for coworkers. If you're not sure people celebrate, happy long weekend or enjoy the spring break works for everyone.")],
"Easter comes early in 2027, so cards and messages will be going out in March. These wishes cover everyone from grandparents to the office group chat, with religious blessings and a few just for fun.",[
("Short Easter wishes",[
"Happy Easter! Hope your day is egg-cellent.",
"Wishing you a joyful Easter and a sunny spring.",
"Happy Easter to you and your family!",
"Sending Easter love and lots of chocolate.",
"Have a happy, hoppy Easter!",
"Wishing you a peaceful and happy Easter weekend.",
"May your Easter be full of new beginnings.",
"Happy Easter! Enjoy every sweet moment.",
"Spring is here and so is Easter. Have a lovely day!",
"Warm Easter wishes from our home to yours."]),
("Religious Easter wishes",[
"He is risen! Wishing you the joy and hope of Easter.",
"May the risen Christ fill your heart with peace this Easter.",
"Wishing you a blessed Easter, full of faith, hope and love.",
"May the miracle of Easter bring new light to your life.",
"Celebrating the risen Lord with you. Happy Easter!",
"May God's love and grace be with you this Easter and always.",
"The tomb is empty and our hearts are full. Happy Easter.",
"Praying that Easter brings you peace and renewed hope."]),
("Easter wishes for family",[
"Happy Easter to my wonderful family. I can't wait for lunch and the egg hunt!",
"Mum and Dad, thank you for every Easter memory. Love you both.",
"Happy Easter, Grandma! I'm saving room for your hot cross buns.",
"Wishing my family a spring full of laughter, sunshine and time together.",
"Happy Easter to the best siblings. Hands off my chocolate this year."]),
("Easter wishes for friends",[
"Happy Easter, friend! Here's to sunny walks and too many mini eggs.",
"Wishing you a relaxing long weekend and a very happy Easter.",
"Hope the Easter bunny is generous to you this year!",
"Happy Easter to a friend who makes every season brighter.",
"Thinking of you this Easter and wishing you a fresh start for spring."]),
("Easter messages for coworkers and clients",[
"Wishing you and your family a happy Easter and a restful long weekend.",
"Happy Easter from all of us. Enjoy the break!",
"Thank you for your work this term. Have a wonderful Easter weekend.",
"Wishing you a happy Easter and a bright, successful spring.",
"Enjoy the long weekend and come back refreshed. Happy Easter!"]),
("Funny Easter wishes",[
"Happy Easter! Calories don't count if the chocolate is egg-shaped.",
"I'd share my Easter eggs with you, but I already ate them. Happy Easter!",
"Some bunny loves you. Happy Easter!",
"Easter tip: hide the eggs where the kids can find them and the dog can't.",
"Happy Easter! May your basket be full and your dentist forgiving."]),
("Easter wishes for kids",[
"Happy Easter! I hope the Easter bunny finds you first.",
"Have a super fun Easter egg hunt today!",
"Happy Easter, little one! You're sweeter than all the chocolate.",
"Hop hop hooray, it's Easter Day!",
"Hope your Easter is full of eggs, bunnies and big smiles."]),
],"""
## When is Easter 2027?

| Day | Date |
| --- | --- |
| Good Friday | Friday, March 26, 2027 |
| Easter Sunday | Sunday, March 28, 2027 |
| Orthodox Easter | Sunday, May 2, 2027 |

## Should I send a card or a text?

A card suits grandparents, godchildren and anyone you'd normally visit at Easter. For friends and coworkers, a text or a message in the group chat on Easter morning is plenty.

Celebrating more spring days? See our [Mother's Day messages](/mothers-day-messages/), [Ramadan Mubarak wishes](/ramadan-mubarak-wishes/) and [Eid Mubarak wishes](/eid-mubarak-wishes/).
""",[("The Old Farmer's Almanac: When is Easter in 2027? (22 Oct 2026)","https://www.almanac.com/content/when-easter"),
("Office Holidays: Easter Sunday 2027 (checked Dec 2026)","https://www.officeholidays.com/byday/easter-sunday/2027")])
