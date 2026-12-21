import html, glob, re, os, yaml, datetime
OUT="/home/claude/niche-sites/sites/sendwishes/content/"
MINE={"valentines-day-messages-for-wife","lunar-new-year-wishes"}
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
    fm["date"]="2026-12-22"
    text="---\n"+yaml.safe_dump(fm,sort_keys=False,allow_unicode=True,width=10000)+"---\n\n"+"\n".join(b)+"\n"
    assert "—" not in text and "–" not in text
    open(OUT+slug+".md","w").write(text); print(slug,n,len(fm["description"]),len(answer.split()),len(fm["title"]))

assert datetime.date(2027,2,6).strftime('%A')=='Saturday'

# ---------- Valentine's Day messages for wife ----------
page("valentines-day-messages-for-wife","Valentine's Day messages for wife: a blank love note beside a single red rose and breakfast in bed on a tray",
"Valentine's Day Messages for Wife: {n} Romantic and Funny Notes","Valentine's messages for wife",
"{n} Valentine's Day messages for your wife: short card lines, romantic notes, funny messages, texts for when you're apart and lines for a new wife.",
"Holiday wishes",
"The best Valentine's message for your wife tells her why you still choose her. Keep it honest and specific, for example: Happy Valentine's Day to the woman who makes every ordinary Tuesday feel like a good day. Marrying you is the best thing I've ever done.",
[("What should I write in a Valentine's card for my wife?","Start with Happy Valentine's Day and her name or nickname, then say one thing you love about her and one moment from this year you're grateful for. Finish with a line about the year ahead."),
("When is Valentine's Day 2027?","Sunday, February 14, 2027. A Sunday leaves time for a slow breakfast, so leave the card on her pillow or next to her coffee."),
("How long should a Valentine's message for my wife be?","Two to five lines is enough for a card. One sincere sentence beats a long poem she can tell you copied."),
("What if I'm not good with words?","Pick a short message below and add one real detail, like the song from your wedding or the place you had your first date. That detail is what she'll remember.")],
"Valentine's Day 2027 is on Sunday, February 14. These messages are written to be copied straight into a card or a text, but they work best with one detail only the two of you know.",[
("Short Valentine's messages for wife",[
"Happy Valentine's Day to my wife, my best friend and my favourite person.",
"Every year with you is my favourite year so far.",
"You're still the first person I want to tell everything to.",
"Happy Valentine's Day, beautiful. I love you.",
"Lucky me, I get to be your husband.",
"You plus me is still my favourite equation.",
"My heart's been yours since the day we met.",
"Happy Valentine's Day to the reason I smile at my phone.",
"Married to you is my favourite place to be.",
"All my love today and every day after."]),
("Romantic Valentine's messages for wife",[
"Happy Valentine's Day to the woman who makes every ordinary Tuesday feel like a good day. Marrying you is the best thing I've ever done.",
"I fall for you again in small moments: the way you laugh at your own jokes, the way you hum while you cook, the way you reach for my hand.",
"You turned a house into a home and a life into an adventure. Thank you for being my wife.",
"Some days are hard, but none of them are hard with you beside me. Happy Valentine's Day, my love.",
"I still remember how nervous I was the first time I held your hand. I'd be just as nervous to lose it.",
"You see the best in me even when I can't. I hope I make you feel half as loved as you make me feel.",
"If I could relive one day, I'd pick any ordinary morning with you, coffee in hand and nowhere to be.",
"Thank you for every kind word, every patient moment and every time you believed in me first.",
"You're the calm in my busy days and the reason I hurry home. Happy Valentine's Day.",
"Of all the choices I've made, saying I do to you is the one I'm proudest of.",
"I love the life we've built, the plans we're still making and the way you look at me when no one else is watching."]),
("Funny Valentine's messages for wife",[
"Happy Valentine's Day to the woman who tolerates my snoring with remarkable grace.",
"I love you more than I love the last slice of pizza, and that's saying a lot.",
"Thanks for marrying me. I know the other guy had better hair.",
"You're the only person I'd let pick the restaurant. Every single time.",
"Roses are red, the laundry's still damp, I love you more than the heated seat on a cold car ride.",
"Happy Valentine's Day to my favourite blanket thief.",
"I'd share my fries with you. I wouldn't share them with anyone else.",
"Still crazy about you, and still not sure where I put my keys.",
"You're my wife, my best friend and the only one who knows how I really load the dishwasher.",
"Happy Valentine's Day! I promise to pretend I planned all of this weeks ago."]),
("Valentine's texts for wife when you're apart",[
"Happy Valentine's Day from too many miles away. I miss you more than I can text.",
"The bed's too big without you. Come home soon. Love you.",
"Wherever I am, you're still my Valentine.",
"Counting the days until I can hold you again. Happy Valentine's Day.",
"I'm out here thinking about you instead of working. Happy Valentine's Day, love.",
"Save me a dance for when I'm home."]),
("Valentine's messages for a new wife",[
"Our first Valentine's Day as husband and wife, and it already feels like forever in the best way.",
"Happy Valentine's Day, Mrs. Me. I'll never get tired of that.",
"New ring, same heart, more love than ever.",
"A year ago I couldn't wait to marry you. Now I can't wait for every year after.",
"Here's to the first of many Valentine's Days with my wife."]),
],"""
## When is Valentine's Day 2027?

| Day | Date |
| --- | --- |
| Galentine's Day | Saturday, February 13, 2027 |
| Valentine's Day | Sunday, February 14, 2027 |

## How to make your message more personal

- Mention a real moment: the trip you took, the week she carried the family, the joke you still repeat.
- Use the name you actually call her, not just "my love".
- Write it by hand. A short handwritten card means more than a long printed one.

More Valentine's ideas: [Valentine's Day messages](/valentines-day-messages/) for everyone, [Valentine's Day messages for husband](/valentines-day-messages-for-husband/), [anniversary wishes for wife](/anniversary-wishes-for-wife/) and [Christmas wishes for wife](/christmas-wishes-for-wife/).
""")

# ---------- Lunar New Year wishes ----------
page("lunar-new-year-wishes","Lunar New Year wishes: red envelopes, mandarin oranges and red paper lanterns on a table",
"Lunar New Year Wishes 2027: {n} Messages for Family and Friends","Lunar New Year wishes",
"{n} Lunar New Year wishes for 2027 (Saturday, Feb 6): short greetings, messages for family, friends and coworkers, red envelope notes and wishes for prosperity.",
"Holiday wishes",
"Lunar New Year 2027 begins on Saturday, February 6. A simple wish works best: Happy Lunar New Year! Wishing you good health, happiness and good fortune in the year ahead. For family, add a line about gathering together; for coworkers, wish them success and a smooth year.",
[("When is Lunar New Year 2027?","The first day of Lunar New Year is Saturday, February 6, 2027. Hong Kong's Labour Department lists February 6, 8 and 9 as its statutory holidays, because the second day falls on a Sunday."),
("What do you say on Lunar New Year?","Happy Lunar New Year is fine in any setting. Many people add a wish for health, happiness, peace or prosperity. In Chinese, Xin Nian Kuai Le means Happy New Year and Gong Xi Fa Cai wishes someone prosperity."),
("What should I write on a red envelope?","Keep it short and positive: a wish for health, good luck, success at school or a prosperous year, with your name. The message matters less than the gesture."),
("Is it Lunar New Year or Chinese New Year?","Both are used. Lunar New Year is the wider name, because the holiday is also celebrated in Korea, Vietnam and other places. If you know what the person calls it, use their word.")],
"Lunar New Year 2027 falls on Saturday, February 6. Whether you're sending a text to a friend, writing a card for family or tucking a note into a red envelope, these original wishes are ready to copy.",[
("Short Lunar New Year wishes",[
"Happy Lunar New Year! Wishing you health and happiness.",
"May the new year bring you peace and plenty.",
"Happy Lunar New Year to you and your family.",
"Wishing you a bright start to the Lunar New Year.",
"Good fortune, good health and good company this new year.",
"May every day of the new year be a lucky one.",
"Happy Lunar New Year! Here's to fresh starts.",
"Sending warm wishes for a joyful Lunar New Year.",
"New year, new luck, same great you.",
"May your year be full of laughter and full plates."]),
("Lunar New Year wishes for family",[
"Happy Lunar New Year to my family. Nothing feels luckier than being around this table with all of you.",
"Wishing Mom and Dad a year of good health, long walks and plenty of time with the grandchildren.",
"May our home be full of noise, food and love all year long. Happy Lunar New Year.",
"To my grandparents: thank you for every tradition you've passed down. Wishing you health and comfort in the new year.",
"Happy Lunar New Year to my brothers and sisters. May this year bring you all the luck you deserve.",
"I'm grateful for every reunion dinner and every story told twice. Wishing our family peace and prosperity.",
"Even when we're far apart, Lunar New Year brings us home in our hearts. Love to you all.",
"May the year ahead bring our family good health, kind surprises and many reasons to celebrate together."]),
("Lunar New Year wishes for friends",[
"Happy Lunar New Year, friend! May this year bring you everything you've been working toward.",
"Wishing you a year of good food, good news and good friends. Happy Lunar New Year!",
"Here's to another year of adventures together. Happy Lunar New Year!",
"May your wallet be full, your worries few and your weekends long.",
"Thanks for making last year better. Let's make this one even brighter. Happy Lunar New Year.",
"Sending you luck for the new year. You'll put it to good use.",
"May every door you knock on this year open wide. Happy Lunar New Year!",
"Wishing you and your loved ones a happy, healthy and lucky Lunar New Year."]),
("Lunar New Year wishes for coworkers and clients",[
"Wishing you a prosperous Lunar New Year and continued success in the year ahead.",
"Happy Lunar New Year to the team. Thank you for a great year of working together.",
"May the new year bring growth, good health and success to you and your family.",
"Wishing you and your colleagues a smooth, successful and happy Lunar New Year.",
"Thank you for your partnership. Best wishes for a prosperous Lunar New Year.",
"Happy Lunar New Year! I look forward to everything we'll achieve together this year."]),
("Red envelope messages",[
"For good luck and a great year at school. Happy Lunar New Year!",
"A little luck for a big year ahead.",
"Wishing you health, happiness and a pocket full of luck.",
"May this bring you good fortune all year long.",
"Study hard, play often and stay healthy. Happy Lunar New Year!",
"Lucky money for a lucky kid. Love you!",
"For your savings jar and your dreams. Happy Lunar New Year!",
"Wishing you a year of good grades and great friends.",
"Grow tall, stay kind and have a lucky year."]),
],"""
## Lunar New Year 2027 dates

| Day | Date |
| --- | --- |
| Lunar New Year's Eve | Friday, February 5, 2027 |
| Lunar New Year's Day | Saturday, February 6, 2027 |
| Hong Kong statutory holidays | February 6, 8 and 9, 2027 |

Holiday days differ by country, so check your local calendar.

## Common Lunar New Year greetings

| Greeting | Language | Meaning |
| --- | --- | --- |
| Xin Nian Kuai Le | Mandarin | Happy New Year |
| Gong Xi Fa Cai | Mandarin | Wishing you prosperity |
| Kung Hei Fat Choi | Cantonese | Wishing you prosperity |
| Saehae bok mani badeuseyo | Korean | Receive many blessings in the new year |
| Chuc Mung Nam Moi | Vietnamese | Happy New Year |

## Tips for sending Lunar New Year wishes

- Send your message on the day or in the days just after, since celebrations often last about two weeks.
- Keep it positive. New year messages traditionally avoid talk of illness, loss or bad luck.
- For coworkers and clients, a short wish for success and prosperity is always appropriate.

More holiday messages: [New Year wishes](/new-year-wishes/), [New Year wishes for family](/new-year-wishes-for-family/), [New Year wishes for coworkers](/new-year-wishes-for-coworkers/) and [happy holidays messages for clients](/happy-holidays-messages-for-clients/).
""",
sources=[("Hong Kong Labour Department: statutory holidays for 2027 (checked Dec 2026)","https://www.labour.gov.hk/eng/news/latest_holidays2027.htm")])
