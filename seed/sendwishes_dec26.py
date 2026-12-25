import html, glob, re, os, yaml, datetime
OUT="/home/claude/niche-sites/sites/sendwishes/content/"
MINE={"ramadan-wishes-for-friends","birthday-wishes-for-wife"}
existing=set()
for f in glob.glob(OUT+"*.md"):
    if os.path.basename(f)[:-3] in MINE: continue
    for m in re.findall(r'<div class="copy"><p>(.*?)</p>',open(f).read()): existing.add(html.unescape(m).strip().lower())
seen=set()
assert datetime.date(2027,2,14).strftime("%A")=="Sunday"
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
    fm["date"]="2026-12-26"
    text="---\n"+yaml.safe_dump(fm,sort_keys=False,allow_unicode=True,width=10000)+"---\n\n"+"\n".join(b)+"\n"
    assert "—" not in text and "–" not in text
    open(OUT+slug+".md","w").write(text); print(slug,n,len(fm["description"]),len(answer.split()),len(fm["title"]))




GN=("Gulf News: Ramadan, Eid Al Fitr and Eid Al Adha 2027 dates (16 Oct 2026)","https://gulfnews.com/living-in-uae/ask-us/ramadan-2027-eid-al-fitr-eid-al-adha-uae-public-holidays-1.500712923")
assert datetime.date(2027,2,8).strftime("%A")=="Monday"

# ---------- Ramadan wishes for friends ----------
page("ramadan-wishes-for-friends","Ramadan wishes for friends: a glowing brass lantern, a bowl of dates and a blank card on a wooden table at dusk",
"Ramadan Wishes for Friends 2027: {n} Warm Messages to Send","Ramadan wishes for friends",
"{n} Ramadan wishes for friends for 2027: short Ramadan Mubarak texts, heartfelt notes, duas, iftar invites, funny lines and messages from non-Muslim friends.",
"Holiday wishes",
"A good Ramadan wish for a friend is warm, short and personal. Say Ramadan Mubarak or Ramadan Kareem and add a line about them, for example: Ramadan Mubarak, my friend. May this month bring you peace, strength and many blessings, and I hope we share an iftar soon. Ramadan 2027 is expected to begin around February 8.",
[("When should I send Ramadan wishes to a friend?","The first day of Ramadan or the evening before is the most common time. Ramadan 2027 is expected to start on Monday, February 8 in the UAE, subject to the moon sighting, so check your friend's local start date. A wish later in the month is still welcome."),
("Is it Ramadan Mubarak or Ramadan Kareem?","Both are fine. Ramadan Mubarak means blessed Ramadan and Ramadan Kareem means generous Ramadan. Use whichever your friend uses, or simply say Happy Ramadan."),
("Can a non-Muslim send Ramadan wishes?","Yes. Most Muslims appreciate the thought. A simple Ramadan Mubarak with a kind line, and maybe an offer to keep them company at iftar, is perfect. Avoid jokes about hunger unless you know your friend well."),
("What should I avoid in a Ramadan message?","Don't send food photos at lunchtime, and keep humour gentle. Fasting is a personal act of worship, so don't ask whether they are fasting or tease them if they aren't.")],
"Ramadan 2027 is expected to begin around Monday, February 8, depending on the moon sighting where your friend lives. Whether they are a close friend, an old schoolmate or a friend you don't share a faith with, here are original messages to copy and send.",[
("Short Ramadan wishes for friends",[
"Ramadan Mubarak, my friend. Wishing you a peaceful month.",
"Ramadan Kareem! Sending you love and light this month.",
"Happy Ramadan to my favourite person to share dates with.",
"Ramadan Mubarak. May your fasts be easy and your heart be full.",
"Wishing you and your family a blessed Ramadan, my friend.",
"Ramadan Kareem. Thinking of you as the month begins.",
"May this Ramadan bring you everything you've been praying for.",
"Ramadan Mubarak! Here's to quiet nights and full hearts."]),
("Heartfelt Ramadan messages for a close friend",[
"Ramadan Mubarak to the friend who feels like family. May this month bring you calm, clarity and answers to every prayer.",
"You've been there for me in every season, so this Ramadan you're in my prayers too. Wishing you a blessed month.",
"I'm grateful to share another Ramadan with a friend like you. May Allah bless you, your home and everyone you love.",
"May this Ramadan give you rest from the noise, strength in your fasts and peace in your heart. Ramadan Mubarak.",
"Wishing you a month of slow mornings, meaningful prayers and evenings full of laughter at the iftar table.",
"Distance can't stop me from wishing you the most beautiful Ramadan. I'm with you in spirit at every iftar.",
"Ramadan Kareem, dear friend. May the good you give the world this month come back to you many times over.",
"This Ramadan I'm praying for your health, your happiness and that dream you told me about. Ramadan Mubarak."]),
("Ramadan duas and blessings for friends",[
"May Allah accept your fasts, your prayers and your kindness this Ramadan. Ramadan Mubarak.",
"May this holy month fill your heart with faith and your home with barakah.",
"May Allah forgive us, guide us and bring us closer to Him this Ramadan. Wishing you a blessed month, my friend.",
"May every fast bring you closer to peace and every prayer bring you closer to what you hope for.",
"May the nights of Ramadan be bright for you and the days be light. Ramadan Kareem.",
"Asking Allah to bless you with health, patience and joy this Ramadan and always.",
"May you reach Laylat al-Qadr in good health and leave this month with a lighter heart."]),
("Iftar invitations and plans with friends",[
"Ramadan Mubarak! Iftar at mine this Friday? I'll handle the dates, you bring the dessert.",
"Let's not let this Ramadan pass without at least one iftar together. Pick a night and I'm there.",
"Ramadan Kareem! The first iftar of the month tastes better with friends. Who's in?",
"I've saved a seat at my iftar table for you. Ramadan Mubarak, come hungry.",
"Suhoor coffee run this weekend? My treat, and Ramadan Mubarak.",
"Wishing you a blessed Ramadan. Let's plan an iftar and catch up properly."]),
("Funny Ramadan messages for friends",[
"Ramadan Mubarak to my friend who will now become a professional at counting down the minutes to sunset.",
"Wishing you a blessed Ramadan and the strength not to raid the kitchen at 4 p.m.",
"Ramadan Kareem! May your suhoor alarm be loud and your snooze button be broken.",
"Ramadan Mubarak. I'll be hiding my snacks when you visit, out of respect.",
"May your dates be soft, your samosas be crispy and your iftar never be late. Happy Ramadan!",
"To my friend who is about to love water more than ever: Ramadan Mubarak!"]),
("Ramadan wishes from a non-Muslim friend",[
"Wishing you a peaceful and blessed Ramadan. Let me know if there's any way I can support you this month.",
"Ramadan Mubarak! I'm happy to move our lunches to iftar for the month.",
"Thinking of you as Ramadan begins. I hope it's a meaningful month for you and your family.",
"Ramadan Kareem, my friend. I admire your patience and faith, and I'm cheering you on.",
"Happy Ramadan! If you'd ever like company at iftar, I'd love to learn and share a meal with you.",
"Sending warm wishes for a blessed Ramadan. I'll keep my lunchtime snacks out of sight."])],
"""
## Tips for sending Ramadan wishes to friends

- **Time it well.** Send your wish on the first day or the evening before, after the start is announced where your friend lives.
- **Make it personal.** Add their name or a memory, like last year's iftar.
- **Offer something.** An iftar invite or a suhoor coffee means more than a long message.
- **Think ahead.** Eid al-Fitr comes after Ramadan ends, so save a line for it too.

More greetings: [Ramadan Mubarak wishes](/ramadan-mubarak-wishes/) for family and coworkers, and [Eid Mubarak wishes](/eid-mubarak-wishes/) for the end of the month. Planning an iftar? See [Ramadan iftar dinner ideas](https://dinnerideas.click/ramadan-iftar-dinner-ideas/) on our sister site.
""",sources=[GN])

# ---------- Birthday wishes for wife ----------
page("birthday-wishes-for-wife","Birthday wishes for wife: a small birthday cake with candles, red roses, a gift and a blank card in warm evening light",
"Birthday Wishes for Wife: {n} Romantic, Funny and Sweet Messages","Birthday wishes for wife",
"{n} birthday wishes for your wife: short card lines, romantic and heartfelt messages, funny texts, religious blessings and milestone wishes for 30, 40 and 50.",
"Birthday wishes",
"The best birthday wish for your wife is personal: tell her what she means to you and name one thing you love about her. For example: Happy birthday to my wife, my best friend and my favourite person to come home to. Every year with you is my best year yet. I love you more than ever.",
[("What do I write in my wife's birthday card?","Start with happy birthday and her name or a nickname, add one specific thing you love about her or a memory from this year, and end with a promise or plan, like a dinner you've booked. Three heartfelt sentences beat a long poem."),
("How do I make a birthday message for my wife special?","Mention something only the two of you know: an inside joke, the place you met or a moment from the past year. Pair the message with a small gesture, such as breakfast in bed or a handwritten note left where she'll find it."),
("Is a funny birthday message OK for my wife?","Yes, if she enjoys your humour. Keep jokes about you, not her age or looks, and finish with something sincere so she knows you mean it."),
("When should I send my wife a birthday message?","Leave a note or send a text first thing in the morning so it's the first thing she sees, then save the card for the celebration.")],
"Whether it's a card, a morning text or a note on the fridge, here are original birthday wishes for your wife. Pick one that sounds like you, then add a detail only you would know.",[
("Short birthday wishes for wife",[
"Happy birthday to the love of my life.",
"Happy birthday, beautiful. Lucky me, getting to celebrate you.",
"To my wife, my partner, my favourite: happy birthday.",
"Happy birthday, my love. Here's to another year of us.",
"Cheers to you, my wonderful wife. Happy birthday!",
"You make every day better. Today it's my turn to spoil you. Happy birthday.",
"Happy birthday to the woman who still gives me butterflies.",
"Another year of you is the best gift I could ask for. Happy birthday, love."]),
("Romantic birthday messages for your wife",[
"Happy birthday to the woman who turned my house into a home and my life into something I'm proud of. I love you.",
"If I could give you one thing today, it would be the ability to see yourself through my eyes. Happy birthday, my love.",
"Years ago I said I do, and I'd say it again today without a second thought. Happy birthday to my forever.",
"Every laugh, every hard day and every quiet evening is better because you're in it. Happy birthday, sweetheart.",
"You're my first thought in the morning and my favourite person at night. Happy birthday to my wife.",
"I fall for you a little more every year, and this year is no different. Happy birthday, my love.",
"Thank you for choosing me, every single day. Happy birthday to the best decision I ever made.",
"Happy birthday to my wife. My heart still skips when you walk into the room."]),
("Heartfelt birthday wishes for wife",[
"Happy birthday to my best friend and the strongest person I know. I hope this year gives back everything you give to all of us.",
"Watching you be a wife, a friend and the heart of our family is my favourite thing. Happy birthday, love.",
"You carry so much for everyone else. Today, let me carry it for you. Happy birthday.",
"May this year bring you rest, joy and time for the things that make you happiest. You deserve all of it.",
"I don't say it enough, so here it is: thank you for everything you do. Happy birthday, my love.",
"This past year wasn't always easy, but you made it feel possible. Happy birthday to my rock.",
"Here's to your dreams this year. I'll be right beside you, cheering the loudest. Happy birthday."]),
("Funny birthday wishes for wife",[
"Happy birthday to my wife, who is somehow still putting up with me. You deserve a medal and cake.",
"Happy birthday! I promise to do the dishes today without being asked. Tomorrow, no promises.",
"You don't look a day older than the day we met. I may need new glasses, but I stand by it. Happy birthday!",
"Happy birthday to the only person allowed to steal my fries.",
"I got you something really special for your birthday: me, again, for another year. Lucky you!",
"Happy birthday, love. Today you get the remote, the good blanket and the last slice of cake.",
"To my wife: thank you for laughing at my jokes for all these years. Happy birthday to my favourite audience."]),
("Religious birthday blessings for wife",[
"Happy birthday, my love. I thank God for you every day and pray He blesses you with health and joy this year.",
"May God guide your steps, guard your heart and fill your new year with peace. Happy birthday to my wife.",
"You are the answer to prayers I didn't know how to pray. Happy birthday, and may God bless you always.",
"On your birthday I'm thanking God for the gift of you. May His love surround you this year.",
"Happy birthday to my wife. May your year overflow with blessings, grace and laughter."]),
("Milestone birthday wishes for wife",[
"Happy 30th birthday, my love. Your thirties are going to be amazing, and I can't wait to share them with you.",
"Happy 40th to my wife, who gets more beautiful and more brilliant every year. Here's to the best decade yet.",
"Fifty looks wonderful on you. Happy 50th birthday, my love, and thank you for every year so far.",
"Happy 60th birthday to my wife. Sixty years of you, and I'm grateful for every one I've been part of.",
"A new decade, the same amazing woman. Happy milestone birthday, my love."])],
"""
## Ideas to go with your message

- **Write it by hand.** A few lines in your own handwriting mean more than a long text.
- **Hide notes.** Tuck a line in her bag, on the mirror or in her coffee cup.
- **Plan the day.** Book the dinner, sort the childcare and let her do nothing at all.
- **Cook for her.** Our sister site has [Valentine's Day dinner ideas](https://dinnerideas.click/valentines-day-dinner-ideas/) that work for a birthday too.

More for her: [anniversary wishes for wife](/anniversary-wishes-for-wife/) and [Valentine's Day messages for wife](/valentines-day-messages-for-wife/). Writing for him next? See [birthday wishes for husband](/birthday-wishes-for-husband/).
""")
