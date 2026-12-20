import html, glob, re, os, yaml, datetime
OUT="/home/claude/niche-sites/sites/sendwishes/content/"
MINE={"valentines-day-messages-for-husband","birthday-wishes-for-daughter"}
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
    fm["date"]="2026-12-21"
    text="---\n"+yaml.safe_dump(fm,sort_keys=False,allow_unicode=True,width=10000)+"---\n\n"+"\n".join(b)+"\n"
    assert "—" not in text and "–" not in text
    open(OUT+slug+".md","w").write(text); print(slug,n,len(fm["description"]),len(answer.split()),len(fm["title"]))

# ---------- Valentine's Day messages for husband ----------
page("valentines-day-messages-for-husband","Valentine's Day messages for husband: a handwritten blank card, red roses and two coffee cups on a wooden breakfast table",
"Valentine's Day Messages for Husband: {n} Sweet and Funny Notes","Valentine's messages for husband",
"{n} Valentine's Day messages for your husband: short card lines, romantic notes, funny messages, texts for when you're apart and words for new husbands.",
"Holiday wishes",
"A good Valentine's message for your husband is personal and simple: say what you love about him and how glad you are to share your life. For example: Happy Valentine's Day to the man who still makes my ordinary days feel special. I'd choose you all over again, every single time.",
[("What do I write in a Valentine's card for my husband?","Start with Happy Valentine's Day, then name one specific thing you love about him or a moment from this year. End with a promise or wish for the year ahead and sign it with love."),
("When is Valentine's Day 2027?","Sunday, February 14, 2027. It's a Sunday, so a card at breakfast or a note left on the coffee machine is an easy way to start the day."),
("Is a funny Valentine's message OK for a husband?","Yes, if humour is part of your marriage. Tease him about something harmless, like stealing the blankets, and finish with one warm line so he knows you mean it."),
("What can I text my husband on Valentine's Day if we're apart?","Keep it short and warm: Happy Valentine's Day. I miss you more than usual today and I can't wait to see you. Add a photo of the two of you if you have one.")],
"Valentine's Day 2027 falls on Sunday, February 14. Whether you've been married one year or thirty, these messages give you a starting point. Copy one as it is, or add a memory only the two of you share.",[
("Short Valentine's messages for husband",[
"Happy Valentine's Day to my favourite husband in the world.",
"Still my Valentine, every year.",
"You, me and a quiet night in. Perfect Valentine's.",
"Happy Valentine's Day, husband. I love you.",
"Lucky to call you mine. Happy Valentine's Day.",
"My best decision is still you.",
"Happy Valentine's Day to the man who has my whole heart.",
"Forever my Valentine, forever my home.",
"Love you more today than on our wedding day.",
"Thank you for choosing me. Happy Valentine's Day."]),
("Romantic Valentine's messages for husband",[
"Happy Valentine's Day to the man who still makes my ordinary days feel special. I'd choose you all over again, every single time.",
"Every year with you teaches me something new about love. Happy Valentine's Day, my love.",
"You are my calm on hard days and my best laugh on good ones. I'm so grateful we said yes to each other.",
"I still get butterflies when I hear your key in the door. Happy Valentine's Day.",
"Thank you for every cup of coffee, every long talk and every time you held my hand when I needed it.",
"Marrying you was the start of my favourite story. Here's to writing many more chapters together.",
"You make our house feel like home and our life feel like an adventure. Happy Valentine's Day, husband.",
"I love the life we've built, the jokes only we understand and the way you look at me across a room.",
"Through every busy week and every quiet Sunday, you're the one I want beside me.",
"No grand gesture could say it better than this: I love you, I'm proud of you and I'm glad you're mine.",
"Years from now, I hope we're still sharing dessert and finishing each other's sentences. Happy Valentine's Day."]),
("Funny Valentine's messages for husband",[
"Happy Valentine's Day to the man who steals the blankets and my heart. Mostly the blankets.",
"I love you even when you say you're five minutes away and you haven't left yet.",
"Roses are red, the dishwasher's full, guess whose turn it is? Happy Valentine's Day.",
"Thanks for sticking with me through all my bad ideas and worse parking.",
"You're the only person I'd share my fries with. That's real love.",
"Happy Valentine's Day to my favourite snoring buddy.",
"I married you for your heart. Your ability to open jars was a bonus.",
"Of all the husbands in the world, I'm glad I got the one who laughs at my jokes.",
"Our love language is ordering takeaway and arguing about what to watch. Happy Valentine's Day.",
"You still make me laugh, even when you're telling the same story for the tenth time."]),
("Valentine's texts for husband when you're apart",[
"Happy Valentine's Day from far away. I miss you more than usual today.",
"Counting down the days until I can hug you again. Love you.",
"The miles don't change a thing. You're still my Valentine.",
"I'm saving a big Valentine's hug for when you're home.",
"Wish you were here to share dinner with me tonight. Happy Valentine's Day, love.",
"Thinking of you all day today. Call me when you can."]),
("Valentine's messages for a new husband",[
"Our first Valentine's Day as husband and wife. I love the sound of that.",
"Happy first Valentine's Day as my husband. Here's to a lifetime of them.",
"A year ago I was planning a wedding. Now I get to spend every day with you.",
"Being your wife is my favourite new title. Happy Valentine's Day.",
"Just married and already the best Valentine I've ever had."]),
],"""
## When is Valentine's Day 2027?

| Day | Date |
| --- | --- |
| Valentine's Day | Sunday, February 14, 2027 |
| Galentine's Day | Saturday, February 13, 2027 |

## How to make your message more personal

- Mention one real moment from this year: a trip, a hard week he helped you through, a small thing he does every morning.
- Use the name or nickname you actually call him.
- Keep a card to four or five lines. Short and honest beats long and generic.

Writing more cards this season? See our [Valentine's Day messages](/valentines-day-messages/) for everyone, [Galentine's Day messages for friends](/galentines-day-messages/), [anniversary wishes for wife](/anniversary-wishes-for-wife/) and [birthday wishes for husband](/birthday-wishes-for-husband/).
""")

# ---------- Birthday wishes for daughter ----------
page("birthday-wishes-for-daughter","Birthday wishes for daughter: a frosted birthday cake with pink candles, balloons and a wrapped present on a kitchen table",
"Birthday Wishes for Daughter: {n} Messages from Mom and Dad","Birthday wishes for daughter",
"{n} birthday wishes for your daughter: short card messages, heartfelt words from mom and dad, funny lines, wishes for a little girl and for a grown-up daughter.",
"Birthday wishes",
"A good birthday wish for your daughter tells her how proud you are and wishes her a happy year ahead. For example: Happy birthday to my amazing daughter. Watching you grow has been the greatest joy of my life. I hope this year brings you as much happiness as you bring us.",
[("What should I write in my daughter's birthday card?","Say happy birthday, then name something you admire about her right now, such as her kindness, her courage or a goal she reached. End with a wish for her year and sign it with love from Mom, Dad or both."),
("What is a short birthday message for a daughter?","Happy birthday, sweetheart. We love you more every year. Short messages work well for texts, social posts and gift tags."),
("How do I write a birthday message for an adult daughter?","Speak to her as the woman she is now. Mention what you admire in her life today and how much you enjoy her company, not only memories from when she was small."),
("What do you write for a daughter's 18th or 21st birthday?","Mark the milestone and show trust in her: Happy 18th, my love. You're ready for everything ahead, and we'll always be here cheering you on.")],
"Whether she's turning five or thirty-five, your daughter will keep the words you write. Here are birthday messages to copy as they are or make your own with a memory only you share.",[
("Short birthday wishes for daughter",[
"Happy birthday to my amazing daughter.",
"Happy birthday, sweetheart. We love you more every year.",
"To our girl: have the happiest birthday.",
"Happy birthday to the brightest part of my world.",
"Proud of you today and every day. Happy birthday.",
"Happy birthday, my darling girl.",
"Another year of you being wonderful. Happy birthday!",
"Wishing my favourite daughter a fantastic birthday.",
"Happy birthday to the girl who made me a parent.",
"Love you to the moon and back. Happy birthday."]),
("Heartfelt birthday messages for daughter",[
"Happy birthday to my amazing daughter. Watching you grow has been the greatest joy of my life. I hope this year brings you as much happiness as you bring us.",
"From the day you were born, you've filled our home with noise, laughter and love. Happy birthday, sweetheart.",
"You're kinder, braver and wiser than you know. I'm so proud to be your parent.",
"I may not say it every day, but you make me proud every single day. Happy birthday, my girl.",
"No matter how old you get, you'll always be my little girl and my best surprise.",
"Watching you become who you are has been the best part of my life. Happy birthday.",
"I hope you always remember how loved you are, today and every day after.",
"May this year give you good friends, big dreams and the courage to chase them.",
"Thank you for the hugs, the questions and the laughter you bring to our family.",
"You've taught me patience, joy and what really matters. Happy birthday, darling."]),
("Birthday wishes for daughter from mom",[
"Happy birthday from your mom, who has loved you since before she met you.",
"Being your mom is the best job I've ever had. Happy birthday, my love.",
"I still remember holding you for the first time. Now look at you. Happy birthday.",
"You'll always be my baby, even when you roll your eyes at me. Happy birthday.",
"Love you endlessly, my beautiful girl. Love, Mom."]),
("Birthday wishes for daughter from dad",[
"Happy birthday to the girl who will always have me wrapped around her little finger. Love, Dad.",
"Being your dad is my proudest title. Happy birthday, kiddo.",
"I'll always be your biggest fan in the front row. Happy birthday.",
"You'll always be my princess, even when you're running the world. Happy birthday.",
"Happy birthday to my favourite daughter, from your favourite dad."]),
("Funny birthday wishes for daughter",[
"Happy birthday! You get your good looks from me and your patience from someone else.",
"Happy birthday to the daughter who still thinks our fridge is her personal shop.",
"Another year older and you still haven't figured out how to load the dishwasher. We love you anyway.",
"Happy birthday! Remember, you'll always be younger than us.",
"We gave you life. You gave us grey hair. Seems fair. Happy birthday!",
"Happy birthday to our favourite daughter. Don't tell your siblings."]),
("Birthday wishes for a little daughter",[
"Happy birthday, little one! Let's eat cake and play all day.",
"You're getting so big! Happy birthday, my sweet girl.",
"Happy birthday to our little sunshine. We love you so much.",
"Make a big wish and blow out those candles. Happy birthday!",
"Hip hip hooray, it's your special day!"]),
("Birthday wishes for a grown-up daughter",[
"Happy birthday to my daughter and one of my favourite people to spend time with.",
"You've grown into a woman I admire, not just a daughter I love. Happy birthday.",
"Seeing the life you've built makes me prouder than I can say. Happy birthday.",
"I love our chats, our laughs and every visit home. Happy birthday, darling.",
"You'll always be my girl, but you've become my friend too. Happy birthday."]),
],"""
## How to make your message more personal

- Add one memory from this year, like a school play, a new job or a trip you took together.
- Mention a quality you admire in her now, not only who she was as a child.
- For a milestone birthday (16, 18, 21, 30), say the number and what it means to you.

More family birthday wishes: [birthday wishes for mom](/birthday-wishes-for-mom/), [birthday wishes for sister](/birthday-wishes-for-sister/), [birthday wishes for dad](/birthday-wishes-for-dad/) and [funny birthday wishes for friends](/funny-birthday-wishes-for-friends/).
""")
