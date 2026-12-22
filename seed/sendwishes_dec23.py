import html, glob, re, os, yaml, datetime
OUT="/home/claude/niche-sites/sites/sendwishes/content/"
MINE={"valentines-day-messages-for-boyfriend","birthday-wishes-for-son"}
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
    fm["date"]="2026-12-23"
    text="---\n"+yaml.safe_dump(fm,sort_keys=False,allow_unicode=True,width=10000)+"---\n\n"+"\n".join(b)+"\n"
    assert "—" not in text and "–" not in text
    open(OUT+slug+".md","w").write(text); print(slug,n,len(fm["description"]),len(answer.split()),len(fm["title"]))


# ---------- Valentine's Day messages for boyfriend ----------
page("valentines-day-messages-for-boyfriend","Valentine's Day messages for boyfriend: a blank card leaning on a small gift box with a red ribbon, rose petals and a cup of coffee",
"Valentine's Day Messages for Boyfriend: {n} Sweet and Funny Lines","Valentine's messages for boyfriend",
"{n} Valentine's Day messages for your boyfriend: short card lines, romantic notes, funny texts, long-distance messages and lines for a new relationship.",
"Holiday wishes",
"A good Valentine's message for your boyfriend is short, warm and personal. Say what you like about him and what you're looking forward to, for example: Happy Valentine's Day to the guy who makes me laugh harder than anyone. I'd pick you again, every single time.",
[("What should I write in a Valentine's card for my boyfriend?","Open with Happy Valentine's Day and his name, say one thing you love about him, mention a moment you shared recently and end with something you want to do together soon."),
("When is Valentine's Day 2027?","Sunday, February 14, 2027. If you'll see him on the Saturday night, a card the evening before works just as well."),
("What do I write if we just started dating?","Keep it light and honest. A line like I'm really glad I met you, and I can't wait to see where this goes is sweet without being too much too soon."),
("Is it okay to send a Valentine's text instead of a card?","Yes, especially if you live apart. A thoughtful text sent first thing in the morning feels personal. Save the card for when you see him.")],
"Valentine's Day 2027 falls on Sunday, February 14. Pick a message below, copy it into a card or a text, and add one detail that only he would understand.",[
("Short Valentine's messages for boyfriend",[
"Happy Valentine's Day to my favourite human.",
"You, me and no plans. That's my perfect Valentine's.",
"Still smiling at my phone because of you.",
"You're my person. Happy Valentine's Day.",
"Every day with you is a good day. This one just has chocolate.",
"Lucky me, I get to call you mine.",
"Be my Valentine? You already are, but I like asking.",
"My heart picked you and it has great taste."]),
("Romantic Valentine's messages for him",[
"Happy Valentine's Day to the man who makes ordinary days feel like something worth remembering. I love you more than I know how to say in a card.",
"You make me feel safe, seen and a little bit giddy, all at the same time. Thank you for being exactly who you are.",
"I didn't know love could feel this easy until I met you. Happy Valentine's Day, my love.",
"Of all the places I've been, next to you is still my favourite.",
"Thank you for the way you listen, the way you laugh and the way you look at me when you think I'm not watching.",
"You're the first thing I want to tell good news to and the person I want when the day goes wrong. I'm so glad it's you.",
"Loving you is the easiest thing I've ever done. Here's to every Valentine's Day still ahead of us.",
"I fall for you a little more each time you make me laugh, which is often. Happy Valentine's Day."]),
("Funny Valentine's messages for boyfriend",[
"Happy Valentine's Day to the only person I'd share my fries with. Most of them, anyway.",
"I love you even when you say you're not hungry and then eat half my dinner.",
"Thanks for putting up with my playlists. That's real love.",
"Your name popping up on my phone is still the best part of my day.",
"Roses are red, you hog the blanket, I love you anyway, so don't overthink it.",
"I'd still choose you over a free pizza. That's a big deal and you know it.",
"Congratulations, you've been selected as my Valentine for another year. No refunds.",
"You're the reason I check my hair in the car mirror twice."]),
("Valentine's messages for a long-distance boyfriend",[
"The miles between us are just a number. You're still the closest person to my heart.",
"Counting the days until I can say Happy Valentine's Day to your face instead of your screen.",
"Distance is hard, but missing you this much only proves how much you mean to me.",
"Same moon, same sky, same love. Happy Valentine's Day from far away.",
"I can't hold your hand today, so I'm sending you all the love I've been saving up.",
"Our video calls are the best part of my day. Next Valentine's, I want the real thing."]),
("Valentine's messages for a new boyfriend",[
"This is our first Valentine's together, and I'm really happy it's with you.",
"I'm glad you asked me out. Best yes I've said in a long time.",
"We're still new, but you already make my days brighter.",
"No pressure, no big speeches, just a happy Valentine's Day to someone I really like.",
"Getting to know you has been the nicest surprise. Happy Valentine's Day.",
"I can't wait to see what our story looks like this time next year."]),
("Deep and meaningful Valentine's notes",[
"You've seen me at my best and at my worst, and you stayed for both. That means everything.",
"Thank you for making me feel like I'm enough, exactly as I am.",
"With you I've learned that love isn't loud. It's the small, steady things you do every day.",
"Whatever this year brings, I want to face it with you beside me.",
"You turned my someday into right now. I love you."]),
],"""
## Valentine's Day 2027 date

| Day | Date |
| --- | --- |
| Valentine's Day | Sunday, February 14, 2027 |
| Weeks away (from late December 2026) | About 7 to 8 weeks |

## How to write a Valentine's message for your boyfriend

- **Use his name or a nickname.** It makes even a short line feel personal.
- **Mention one real memory.** A first date, a trip or an inside joke beats any generic line.
- **Match the relationship.** Keep it light if you're new, go deeper if you've been together for years.
- **Finish with the future.** A plan, a trip or simply more time together.

More Valentine's ideas: [Valentine's Day messages](/valentines-day-messages/), [Valentine's Day messages for husband](/valentines-day-messages-for-husband/), [Galentine's Day messages for friends](/galentines-day-messages/) and, for dinner plans, [Valentine's Day dinner ideas](https://dinnerideas.click/valentines-day-dinner-ideas/).
""")

# ---------- Birthday wishes for son ----------
page("birthday-wishes-for-son","Birthday wishes for son: a homemade birthday cake with lit candles and a blank greeting card on a kitchen table",
"Birthday Wishes for Son: {n} Heartfelt, Funny and Proud Messages","Birthday wishes for son",
"{n} birthday wishes for your son from mom or dad: short card lines, heartfelt and proud messages, funny wishes, and notes for a little boy, teen or adult son.",
"Birthday wishes",
"A great birthday wish for your son tells him you're proud of who he is, not just what he does. For example: Happy birthday, son. Watching you grow into the person you are today is the best thing I've ever had a front-row seat for. I love you more every year.",
[("What should I write in my son's birthday card?","Start with Happy birthday and his name, say one thing you're proud of him for this year, add a memory you love and end with a hope for the year ahead. Two to four lines is plenty."),
("How do I write a birthday message for an adult son?","Talk to him as the man he is now. Mention something he's achieved or a quality you admire, like his kindness or work ethic, and tell him you're always there if he needs you."),
("What's a short birthday text for my son?","Keep it to one line, like Happy birthday, kiddo. Proud of you, today and always. Add an emoji or an inside joke if that's how you usually text."),
("Can I post these wishes on social media?","Yes. For a public post, choose a proud or funny message and add a favourite photo. Keep the more personal notes for his card.")],
"Whether he's turning 5, 15 or 35, these birthday wishes for your son are ready to copy into a card, a text or a post. Change a word or two so it sounds like you.",[
("Short birthday wishes for son",[
"Happy birthday to my favourite boy in the whole world.",
"Proud of you today and every day, son.",
"Another year older, still my baby. Deal with it.",
"Happy birthday, kiddo. Go make it a great one.",
"You make me prouder every year. Happy birthday, son.",
"Wishing my amazing son a day as awesome as he is.",
"Happy birthday to the best thing I ever helped make.",
"Cake first, homework later. Happy birthday, son."]),
("Heartfelt birthday messages for son",[
"From the day you were born, you've filled our home with noise, laughter and love. Happy birthday, son. I wouldn't change a single day.",
"I hope you always know how loved you are. No matter how old you get, you'll always have a home in my heart.",
"Watching you grow up has been the greatest adventure of my life. Happy birthday to my wonderful son.",
"You came into my life and taught me what love really means. Thank you for being you.",
"Every candle on your cake is another year I've been lucky enough to be your parent.",
"Happy birthday, son. I hope this year brings you courage for the hard days and joy for all the rest.",
"Some days I still see the little boy holding my hand. Other days I see the young man you've become. I love them both.",
"You'll never be too old for me to be proud of you or too big for a hug."]),
("Proud birthday wishes from mom and dad",[
"Happy birthday to the son who makes his dad proud without even trying.",
"Your mom has bragged about you to everyone she knows. Happy birthday, son.",
"I'm proud of your grades, your goals and your wins, but I'm proudest of your kind heart.",
"You've worked hard this year and it shows. Happy birthday, son. You've earned every bit of today.",
"Being your dad is the best job I've ever had. Happy birthday.",
"Love, Mom: still your biggest fan, still keeping every drawing you ever made me."]),
("Funny birthday wishes for son",[
"Happy birthday to the son who still thinks the fridge restocks itself.",
"You're officially another year older, but I'm still not giving you the car keys without a speech.",
"Happy birthday! I'd say you got your good looks from me, but you also got my snoring.",
"Congratulations on surviving another year of my dad jokes.",
"Happy birthday, son. Your room is still a mess, but I love you anyway.",
"Another year of eating everything in the house. Happy birthday, champ.",
"You're growing up fast. Please slow down, my knees can't keep up."]),
("Birthday wishes for a little boy",[
"Happy birthday, little buddy! I hope your day is full of balloons, games and lots of cake.",
"Today is all about you, my sweet boy. Let's play, laugh and stay up just a little late.",
"Happy birthday to my brave little superhero.",
"You're getting so big! Happy birthday, sweetheart. I love you to the moon and back.",
"Make a wish, blow out the candles and save the biggest slice for me."]),
("Birthday wishes for a teenage son",[
"Happy birthday to my teenager. I know you're cool now, but I'm still going to embarrass you with this card.",
"Watching you become your own person is amazing. Happy birthday, son. Keep being you.",
"Happy birthday! Enjoy the freedom, make smart choices and text me when you get there.",
"You're growing into someone I really admire. Happy birthday, son."]),
("Birthday wishes for an adult son",[
"Happy birthday to the man you've become. I'm so proud to call you my son.",
"You'll always be my little boy, even when you're taller than me and paying for dinner.",
"I hope this year brings you success at work, peace at home and time for the people you love.",
"Happy birthday, son. Thank you for still calling home. It means more than you know.",
"Wherever life takes you, remember there's always a seat for you at our table."]),
],"""
## How to write a birthday message for your son

| His age | What to focus on |
| --- | --- |
| Little boy (2 to 8) | Fun, play and simple words he can read or hear |
| Tween (9 to 12) | Encouragement, his hobbies and inside jokes |
| Teen (13 to 19) | Respect, trust and a little gentle humour |
| Adult son | Pride, admiration and an open door |

## Tips for a birthday card he'll keep

- **Name one thing you're proud of.** A goal he reached, a kind thing he did or how he handled a hard time.
- **Add a memory.** A family trip or a funny story from when he was small.
- **Sign it the way he knows you.** Mom, Dad, or the nickname only you use.

More birthday messages: [birthday wishes for daughter](/birthday-wishes-for-daughter/), [birthday wishes for dad](/birthday-wishes-for-dad/), [birthday wishes for mom](/birthday-wishes-for-mom/) and [birthday wishes for brother](/birthday-wishes-for-brother/).
""")
