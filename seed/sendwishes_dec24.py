import html, glob, re, os, yaml, datetime
OUT="/home/claude/niche-sites/sites/sendwishes/content/"
MINE={"valentines-day-messages-for-girlfriend","anniversary-wishes-for-husband"}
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
    fm["date"]="2026-12-24"
    text="---\n"+yaml.safe_dump(fm,sort_keys=False,allow_unicode=True,width=10000)+"---\n\n"+"\n".join(b)+"\n"
    assert "—" not in text and "–" not in text
    open(OUT+slug+".md","w").write(text); print(slug,n,len(fm["description"]),len(answer.split()),len(fm["title"]))



# ---------- Valentine's Day messages for girlfriend ----------
page("valentines-day-messages-for-girlfriend","Valentine's Day messages for girlfriend: a blank card beside red roses and heart-shaped chocolates on a linen tablecloth with fairy lights",
"Valentine's Day Messages for Girlfriend: {n} Sweet and Romantic Lines","Valentine's messages for girlfriend",
"{n} Valentine's Day messages for your girlfriend: short card lines, romantic notes, funny texts, long-distance messages and words for a new relationship.",
"Holiday wishes",
"The best Valentine's message for your girlfriend is short, specific and sincere. Tell her one thing you love about her and one thing you're looking forward to, for example: Happy Valentine's Day to the girl who makes every plan better. I'm so glad it's you I get to share it all with.",
[("What should I write in a Valentine's card for my girlfriend?","Start with her name, say one specific thing you love about her, mention a recent moment you enjoyed together and finish with a plan or a promise, even a small one like breakfast in bed."),
("When is Valentine's Day 2027?","Sunday, February 14, 2027. Many restaurants book up for the Saturday night too, so reserve early if you're going out."),
("What do I write if we only just started dating?","Keep it warm but light. Something like I really like spending time with you, and I'm glad you said yes to that first coffee feels honest without rushing things."),
("Should I send a text or write a card?","Do both if you can: a short text when she wakes up and a handwritten card with her gift. If you live apart, a longer message or a voice note works well.")],
"Valentine's Day 2027 is on Sunday, February 14. Choose a message, copy it into a card or a text, and change a word or two so it sounds like you.",[
("Short Valentine's messages for girlfriend",[
"Happy Valentine's Day, beautiful. You're my favourite hello.",
"Out of everyone, I'm glad it's you.",
"You make my heart do that skippy thing. Still.",
"Valentine's Day is just an excuse. I adore you every day.",
"You plus me is my favourite kind of maths.",
"Best decision I ever made? Asking you out.",
"My Valentine, my best friend, my girl.",
"Thanks for choosing me. I'd choose you a hundred times over."]),
("Romantic Valentine's messages for her",[
"Happy Valentine's Day to the woman who turned my ordinary life into my favourite story. I love you more with every page.",
"When I picture the future, you're in every part of it. Happy Valentine's Day, my love.",
"You have a way of making everything feel calm and exciting at the same time. I don't know how you do it, but I never want it to stop.",
"I fall for you again in the small moments: your laugh in the kitchen, your sleepy voice, the way you hold my hand without thinking.",
"Being loved by you is the best gift I've ever had. Happy Valentine's Day, sweetheart.",
"If I could give you one thing, it would be the chance to see yourself through my eyes. Then you'd know how amazing you are.",
"You're the first person I want to tell good news to and the one I need when the day goes wrong. Thank you for being my home.",
"Happy Valentine's Day to my girlfriend, my partner in everything and the reason I smile at nothing in particular."]),
("Funny Valentine's messages for girlfriend",[
"I love you even when you steal the blanket. That's real love.",
"Happy Valentine's Day to the only person allowed to eat my fries.",
"You're cute, you're clever and you put up with me. Clearly you're a keeper.",
"Roses are red, I'm not good with rhymes, I love you a lot and I'll say it ten times.",
"I'd share my dessert with you. Don't tell anyone, they'll think I've gone soft.",
"Happy Valentine's Day to the woman who says she's not hungry and then eats half my food. I wouldn't have it any other way.",
"Thank you for laughing at my jokes, especially the bad ones. So, all of them.",
"You're my Valentine, my snack buddy and my favourite person to do absolutely nothing with."]),
("Valentine's messages for a new girlfriend",[
"I'm really glad we found each other. Happy first Valentine's Day.",
"We're still new, but I already look forward to every time I see you.",
"Thanks for making the past few months so easy and so much fun. Happy Valentine's Day.",
"I like who I am when I'm with you. Here's to getting to know each other even more.",
"No pressure, no big speeches. Just happy I get to spend Valentine's Day with you.",
"You were a nice surprise, and you keep getting better. Happy Valentine's Day."]),
("Long-distance Valentine's messages for her",[
"The miles are annoying, but you're worth every one of them. Happy Valentine's Day, love.",
"I'm counting down the days until I can hug you instead of my phone.",
"Distance means I can't bring you flowers today, but my heart is right there with you.",
"Same moon, different cities. I'm looking at it and thinking of you.",
"Every call with you is the best part of my day. Happy Valentine's Day from far away.",
"One day soon this will be a dinner for two, not a video call. Until then, I love you."]),
("Valentine's messages for a long-term girlfriend",[
"Years in and you still give me butterflies. Happy Valentine's Day, my love.",
"We've grown up together, and I love who we've become. Here's to many more Februaries.",
"Thank you for the patience, the adventures and the thousand cups of tea. I love you.",
"You've seen me at my best and my messiest, and you stayed. That means everything to me.",
"Happy Valentine's Day to the woman who knows my coffee order and my heart."]),
],"""
## How to write a Valentine's message for your girlfriend

| Your relationship | What to say |
| --- | --- |
| New (under 6 months) | Keep it light: how glad you are you met and what you enjoy doing together |
| Steady (1 to 3 years) | A memory you love, a quality you admire, a plan for the year |
| Long-term | Thank her, name what she's given you and say what you're looking forward to |
| Long distance | The countdown to your next visit and how she makes the distance worth it |

## Tips for a message she'll keep

- **Be specific.** "I love how you sing in the car" beats "you're amazing".
- **Add a plan.** A dinner, a trip or a lazy Sunday you'll spend together.
- **Write it by hand.** Even one line in your own handwriting feels more personal than a long printed verse.

More Valentine's messages: [Valentine's Day messages](/valentines-day-messages/), [Valentine's messages for boyfriend](/valentines-day-messages-for-boyfriend/), [Valentine's messages for wife](/valentines-day-messages-for-wife/) and [Galentine's Day messages](/galentines-day-messages/). Planning the night? See [Valentine's Day dinner ideas](https://dinnerideas.click/valentines-day-dinner-ideas/).
""")

# ---------- Anniversary wishes for husband ----------
page("anniversary-wishes-for-husband","Anniversary wishes for husband: two glasses of sparkling wine, a blank card and a gift tied with a navy ribbon on a wooden table",
"Anniversary Wishes for Husband: {n} Romantic and Sweet Messages","Anniversary wishes for husband",
"{n} anniversary wishes for your husband: romantic card messages, short texts, funny lines and words for a first, 10th or 25th wedding anniversary.",
"Anniversary wishes",
"A good anniversary message for your husband thanks him, remembers your story and looks ahead, for example: Happy anniversary to the man I'd marry all over again. Thank you for every laugh, every hard day we got through together and every ordinary evening I wouldn't trade for anything.",
[("What do I write in an anniversary card for my husband?","Open with Happy anniversary and his name or nickname, mention a memory from your wedding or the past year, thank him for something specific and end with what you're excited about for the year ahead."),
("What should I write for our first wedding anniversary?","Focus on how the first year felt: settling into married life, a highlight you shared and how happy you are that you said yes. Keep it personal rather than formal."),
("How long should an anniversary message be?","A text can be one or two lines. A card can be three to six sentences. For a big milestone such as a 10th or 25th anniversary, a longer handwritten letter is worth the effort."),
("Can I send a funny anniversary message?","Yes, if humour is part of your relationship. A joke about his snoring or your shared love of takeaway makes a card feel like you. Add one sincere line at the end so he knows you mean it.")],
"Whether it's your first anniversary or your 30th, these messages are ready to copy. Pick one that sounds like the two of you and make it yours with a name, a date or a memory.",[
("Short anniversary wishes for husband",[
"Happy anniversary to my favourite person.",
"It was always going to be you. Happy anniversary.",
"Another year of loving you. My favourite habit.",
"Best yes I ever said. Happy anniversary, husband.",
"Thank you for another year of us.",
"You're my home. Happy anniversary, love.",
"I'd marry you again tomorrow.",
"Here's to us, and to many more years like this one.",
"Lucky in love, lucky in you. Happy anniversary.",
"My husband, my hero, my favourite hello."]),
("Romantic anniversary messages for husband",[
"Happy anniversary to the man who still holds my hand in the car park. I love you more today than the day I walked towards you.",
"Every year with you teaches me something new about love: that it's patient, it's funny and it shows up with coffee in the morning.",
"You've been my calm in the busy seasons and my biggest supporter in every new start. Thank you for being my husband.",
"When I think about our wedding day, I remember how sure I felt. Years later, I'm even more sure.",
"Thank you for building a life with me that feels like a safe place to land. Happy anniversary, my love.",
"I love the man you are and the way you love me. Happy anniversary to my partner, my best friend and my forever.",
"Our story isn't perfect, but it's ours, and it's still my favourite. Happy anniversary.",
"Looking back on this year, my favourite moments all have you in them."]),
("Funny anniversary wishes for husband",[
"Happy anniversary to the man who still can't find things in the fridge. I love you anyway.",
"Another year of you pretending to listen and me pretending not to notice. Perfect match.",
"Thanks for sharing your life, your home and, very reluctantly, your dessert with me.",
"Happy anniversary! You're still the only person I'd want to be stuck in traffic with.",
"I promised to love you for better or worse. You snore, so I'd say I'm doing great.",
"Congratulations on surviving another year with me. You deserve a medal, but you're getting a card.",
"You've put up with my playlists for another year. If that's not love, I don't know what is."]),
("First anniversary messages for husband",[
"Happy first anniversary, husband. Still getting used to saying that word, and still loving it.",
"One year married, a lifetime to go. I couldn't be happier that it's with you.",
"Our first year as husband and wife was full of firsts. Thank you for making every one of them special.",
"A year ago I married my best friend. Today I love him even more.",
"Happy first anniversary. Here's to many more years of inside jokes, late-night talks and Sunday mornings.",
"Twelve months ago you said I do. Thank you for doing it every day since."]),
("Milestone anniversary wishes (10th, 25th and beyond)",[
"Ten years married and you still make me laugh until I cry. Happy 10th anniversary, my love.",
"A decade of adventures, setbacks, celebrations and quiet nights in. I'd do every bit of it again with you.",
"Happy 25th anniversary to the man who has shared half my life. The best half.",
"Twenty-five years, one home, countless memories and a love that keeps growing. Thank you for all of it.",
"Thirty years ago we made a promise. Thank you for keeping it every single day.",
"We've grown older together, and I wouldn't change a single year. Happy anniversary to my husband of so many years."]),
("Anniversary messages with a faith touch",[
"I thank God for the gift of you every day. Happy anniversary, my husband.",
"May the Lord keep blessing our marriage with love, patience and laughter for many years to come.",
"Happy anniversary. I'm grateful that God brought our paths together and has guided us ever since.",
"Praying that this new year of marriage brings us closer to each other and to Him."]),
],"""
## How to write an anniversary message for your husband

| Anniversary | What to focus on |
| --- | --- |
| 1st | How the first year felt and the firsts you shared |
| 5th | What you've built together: a home, routines, maybe a family |
| 10th | A decade of memories and how your love has changed and grown |
| 25th and beyond | Gratitude, the life you've shared and what's still ahead |

## Tips for a card he'll keep

- **Bring back one memory.** The first dance, the rainy honeymoon day or the night you stayed up talking.
- **Thank him for something real.** The school runs, the cups of tea, the way he stood by you.
- **Look forward.** Mention a trip, a project or simply growing old together.

More anniversary and love messages: [anniversary wishes for wife](/anniversary-wishes-for-wife/), [Valentine's messages for husband](/valentines-day-messages-for-husband/) and [birthday wishes for husband](/birthday-wishes-for-husband/).
""")
