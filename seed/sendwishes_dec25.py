import html, glob, re, os, yaml, datetime
OUT="/home/claude/niche-sites/sites/sendwishes/content/"
MINE={"valentines-day-messages-for-coworkers","farewell-messages-for-coworker"}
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
    fm["date"]="2026-12-25"
    text="---\n"+yaml.safe_dump(fm,sort_keys=False,allow_unicode=True,width=10000)+"---\n\n"+"\n".join(b)+"\n"
    assert "—" not in text and "–" not in text
    open(OUT+slug+".md","w").write(text); print(slug,n,len(fm["description"]),len(answer.split()),len(fm["title"]))




# ---------- Valentine's Day messages for coworkers ----------
page("valentines-day-messages-for-coworkers","Valentine's Day messages for coworkers: pink envelopes, heart-shaped cookies, tulips and cups of coffee on a white table",
"Valentine's Day Messages for Coworkers: {n} Friendly, Work-Safe Lines","Valentine's messages for coworkers",
"{n} Valentine's Day messages for coworkers: friendly, work-safe lines for cards, treats, team chats and your boss, plus funny notes that won't be awkward.",
"Holiday wishes",
"A good Valentine's message for a coworker is friendly, short and clearly not romantic. Thank them for something, wish them a nice day and keep it the same for everyone on the team, for example: Happy Valentine's Day! Thanks for making Mondays easier and meetings more fun. Enjoy the treats.",
[("Is it OK to give coworkers Valentine's cards?","Yes, if it's friendly and the same for everyone. Treats for the whole team or a group card in the kitchen work better than singling one person out. Follow any gift rules your workplace has."),
("What do you write in a Valentine's card for a coworker?","Keep it about work and friendship: thank them for help on a project, mention that they make the team better, and add a light wish such as Enjoy your weekend. Avoid compliments on looks and anything that sounds like a date."),
("When is Valentine's Day 2027?","Sunday, February 14, 2027. Because it falls on a weekend, most offices will share treats or cards on Friday, February 12."),
("Should I send a Valentine's message to my boss?","Only as part of a team gesture, like a group card or treats for everyone. A short thank-you in the team chat is enough; a personal card to your manager alone can look odd.")],
"Valentine's Day 2027 falls on Sunday, February 14, so most teams will mark it on Friday the 12th. Every message here is friendly and work-safe: pick one, copy it and add a name.",[
("Short Valentine's messages for coworkers",[
"Happy Valentine's Day to a great teammate!",
"Thanks for being one of the good ones at work. Happy Valentine's Day.",
"Sending you a little Valentine's sugar for the week ahead.",
"Happy Valentine's Day! You make this place better.",
"To my favourite desk neighbour: happy Valentine's Day.",
"A sweet treat for a sweet colleague. Enjoy!",
"Happy Valentine's Day from your fellow coffee addict.",
"Glad we're on the same team. Happy Valentine's Day!",
"Happy Valentine's Day! Thanks for the teamwork and the laughs.",
"A little something to sweeten your Friday. Happy Valentine's Day!"]),
("Funny Valentine's messages for coworkers",[
"You're the only reason I don't mute the team chat. Happy Valentine's Day.",
"Roses are red, deadlines are tight, thanks for helping me get through it all right.",
"Happy Valentine's Day to the person who always knows where the stapler is.",
"I like you more than I like reply-all emails, and that's saying something.",
"You're my favourite colleague. Please don't tell the others.",
"Happy Valentine's Day! I promise these cookies are not a bribe for your help on Monday. Mostly.",
"Thanks for laughing at my jokes in meetings. Nobody else does.",
"Valentine's fact: you are 100 percent more fun than a spreadsheet."]),
("Thank-you Valentine's messages for colleagues",[
"Happy Valentine's Day! Thank you for always being willing to help, even on your busiest days.",
"Working with you makes the hard weeks feel shorter. Thanks for being such a great colleague.",
"I really appreciate how you look out for the whole team. Wishing you a lovely Valentine's Day.",
"Thank you for your patience, your ideas and your snacks. Happy Valentine's Day!",
"You make collaboration easy. Thanks for being part of this team.",
"Happy Valentine's Day to someone who always brings good energy into the room.",
"Thanks for every time you covered for me, answered a silly question or just listened. It means a lot."]),
("Valentine's messages for the whole team",[
"Happy Valentine's Day, team! Thanks for all the hard work and good humour. Treats are in the kitchen.",
"To the best team I've worked with: happy Valentine's Day. Help yourselves to chocolate.",
"A little love for the people who make this job fun. Happy Valentine's Day, everyone.",
"Happy Valentine's Day to a team that shows up for each other. Enjoy the weekend.",
"We don't say it enough: you're a great group to work with. Happy Valentine's Day!",
"Spreading a bit of Valentine's cheer across the office. Grab a cookie before they disappear."]),
("Valentine's messages for your boss or manager",[
"Happy Valentine's Day from all of us. Thanks for being a manager who listens.",
"Wishing you a relaxing Valentine's weekend. Thank you for supporting the team.",
"Happy Valentine's Day! We appreciate the way you lead and the way you have our backs.",
"Thank you for making this a place people enjoy working. Happy Valentine's Day from the team.",
"A small treat from the team with a big thank you. Happy Valentine's Day."]),
("Valentine's messages for remote coworkers",[
"Happy Valentine's Day from the other side of the screen!",
"Even over video calls, you're a joy to work with. Happy Valentine's Day.",
"Sending virtual chocolates and real thanks. Happy Valentine's Day!",
"Can't hand you a cookie, so here's a Valentine's thank-you instead. You're a great teammate.",
"Happy Valentine's Day to my favourite little square on the team call."])],
"""
## Tips for Valentine's messages at work

- **Keep it the same for everyone.** Cards or treats for the whole team avoid awkwardness.
- **Make it about work.** Thank people for help, ideas or good humour, not for how they look.
- **Watch the extras.** Skip roses, hearts with personal notes and anything that could read as flirting.
- **Check the rules.** Some workplaces limit gifts or decorations, so follow your HR guidance.

More work messages: [New Year wishes for coworkers](/new-year-wishes-for-coworkers/), [farewell messages for a coworker](/farewell-messages-for-coworker/) and [birthday wishes for your boss](/birthday-wishes-for-boss/). For friends, try [Galentine's Day messages](/galentines-day-messages/) or our main page of [Valentine's Day messages](/valentines-day-messages/).
""")

# ---------- Farewell messages for coworker ----------
page("farewell-messages-for-coworker","Farewell messages for a coworker: a blank card on a desk with yellow flowers and a small cake",
"Farewell Messages for Coworkers: {n} Goodbye Card Ideas","Farewell messages for a coworker",
"{n} farewell messages for a coworker who is leaving: short goodbye card lines, heartfelt notes, funny send-offs and messages for a boss or a new job.",
"Work messages",
"A good farewell message for a coworker thanks them for something specific, wishes them well in their next step and leaves the door open to stay in touch, for example: It's been a real pleasure working with you. Thank you for all your help, and good luck in the new job. Let's keep in touch.",
[("What do you write in a farewell card for a coworker?","Use their name, mention one thing you'll miss or a project you did together, wish them luck in what comes next and add how to reach you. Two or three sentences is plenty in a shared card."),
("How do you say goodbye to a coworker you didn't know well?","Keep it short and warm: Wishing you all the best in your next role. It was good working with you. That's polite and sincere without pretending to be close."),
("What do you write to a boss who is leaving?","Thank them for a specific way they supported you, such as giving you a chance on a project or backing you in a tough week, then wish them success. Avoid jokes about the company or gossip."),
("Is it OK to be funny in a farewell card?","Yes, if you know the person and the joke is kind. Inside jokes about the coffee machine or endless meetings work well; jokes about the company, other colleagues or why they're leaving don't.")],
"Saying goodbye to a coworker is easier with the right words. Pick a message, copy it into the card or a chat message, and add one detail only you would know.",[
("Short farewell messages for a coworker",[
"It won't be the same without you. Good luck!",
"Thanks for everything. You'll be missed.",
"Wishing you all the best in your next adventure.",
"Goodbye, good luck and please keep in touch.",
"So glad I got to work with you. Go get them!",
"The office just got a lot quieter. Best of luck.",
"Onwards and upwards. Congratulations on the new role!",
"You made work better. Thank you and good luck."]),
("Heartfelt goodbye messages for a colleague",[
"Working with you has been one of the best parts of this job. Thank you for your kindness, your patience and your good sense. I'll miss you.",
"You taught me more than you realise, from how to handle tricky clients to how to stay calm on a bad day. Thank you, and good luck.",
"I'm sad to see you go but excited for what's ahead of you. They're lucky to have you.",
"Thank you for always having my back. Colleagues like you are rare, and I'm grateful our paths crossed.",
"You've made a real difference here, and your work will be felt long after you've gone. Wishing you every success.",
"I'll miss our morning chats and your way of making a hard week feel lighter. Please stay in touch.",
"It's been a privilege to work beside you. Whatever comes next, I know you'll be brilliant at it."]),
("Funny farewell messages for a coworker",[
"Who am I supposed to complain about meetings with now?",
"Good luck at the new place. I hope their coffee is as bad as ours, so you miss us.",
"Congratulations on escaping! Send us a rope.",
"You were the only one who knew how the printer worked. We're doomed.",
"I'm not crying, it's just the office air conditioning.",
"Wishing you a new job with fewer emails and more cake.",
"Thanks for all the snacks you never knew I took from your desk.",
"Remember us when you're famous. Or at least when you need a reference."]),
("Farewell messages for a boss or manager",[
"Thank you for being a manager who listened, encouraged and believed in me. I've learned so much from you.",
"Your support made a huge difference to my work and my confidence. Wishing you every success in your new role.",
"You set the bar high and made us want to reach it. Thank you for leading with fairness and humour.",
"It's rare to find a boss who is also a great mentor. Thank you for everything, and good luck.",
"The team won't be the same without you. Thank you for building something we were all proud to be part of.",
"Thank you for giving me opportunities to grow. I hope your next team knows how lucky they are."]),
("Goodbye messages for a coworker starting a new job",[
"Congratulations on the new job! They've made a great hire.",
"New desk, new team, same brilliant you. Good luck!",
"Here's to a fantastic first day and an even better first year.",
"You earned this. Enjoy every bit of the new challenge.",
"Wishing you a smooth start, friendly colleagues and a boss who appreciates you.",
"Go show them what we already know. Congratulations!"]),
("Farewell messages when you are the one leaving",[
"Thank you all for making this such a great place to work. I'll miss you more than I can say.",
"It's been a joy working with every one of you. Please keep in touch.",
"I'm leaving with great memories and better friends. Thank you for everything.",
"Thank you for the support, the laughs and the patience. I'll be cheering you on from wherever I land.",
"Goodbye for now, not forever. You know where to find me.",
"Leaving is hard when the people are this good. Thank you, all of you."])],
"""
## Tips for writing a farewell message

- **Be specific.** One real memory beats three generic compliments.
- **Keep it kind.** A farewell card isn't the place for complaints about the company.
- **Make it easy to stay in touch.** Add your personal email or LinkedIn if you'd like to keep the connection.
- **Match the card.** A shared card needs one or two lines; a personal note can be longer.

More work messages: [retirement wishes](/retirement-wishes/), [congratulations messages](/congratulations-messages/) and [New Year wishes for coworkers](/new-year-wishes-for-coworkers/). Saying goodbye around the holidays? See [Christmas messages for coworkers and your boss](/christmas-messages-for-coworkers-and-boss/).
""")
