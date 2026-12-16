import html, glob, re, os, yaml
OUT="/home/claude/niche-sites/sites/sendwishes/content/"
MINE={"christmas-messages-for-neighbours","new-year-messages-for-boss","good-morning-messages"}
existing=set()
for f in glob.glob(OUT+"*.md"):
    if os.path.basename(f)[:-3] in MINE: continue
    for m in re.findall(r'<div class="copy"><p>(.*?)</p>',open(f).read()): existing.add(html.unescape(m).strip().lower())
seen=set()
def page(slug,alt,title,lt,desc,cat,answer,faq,intro,sections,outro):
    n=sum(len(m) for _,m in sections)
    b=[intro,""]
    for h,msgs in sections:
        b+=[f"## {h}",""]
        for m in msgs:
            k=m.strip().lower(); assert k not in existing and k not in seen,m; seen.add(k)
            b.append(f'<div class="copy"><p>{html.escape(m)}</p><button type="button">Copy</button></div>')
        b.append("")
    b.append(outro.strip())
    fm={"image":f"/images/{slug}.webp","imageAlt":alt,"imageW":1200,"imageH":675,"title":title.format(n=n),"listTitle":lt,"description":desc.format(n=n),"category":cat,"answer":answer,"faq":[{"q":q,"a":a} for q,a in faq],"date":"2026-12-16"}
    text="---\n"+yaml.safe_dump(fm,sort_keys=False,allow_unicode=True,width=10000)+"---\n\n"+"\n".join(b)+"\n"
    assert "—" not in text and "–" not in text
    open(OUT+slug+".md","w").write(text); print(slug,n,len(fm["description"]),len(answer.split()),len(fm["title"]))

page("christmas-messages-for-neighbours","Christmas card messages for neighbours: wrapped cookies with a red ribbon and a blank card on a snowy doorstep beside wreaths",
"Christmas Card Messages for Neighbours: {n} Warm and Short","Christmas messages for neighbours",
"{n} Christmas card messages for neighbours (or neighbors): short lines, thank-you notes, funny wishes, words for new neighbours and gift tags, ready to copy.",
"Holiday wishes",
"A good Christmas card message for a neighbour is short, friendly and thanks them for something real. For example: Merry Christmas from next door! Thank you for every wave, every parcel you took in and every chat over the fence. Wishing you a cosy Christmas and a happy New Year. Sign it with your first names and house number.",
[("What do you write in a Christmas card to neighbours you barely know?","Keep it simple: wish them a merry Christmas, say it is nice living near them, and sign with your names and house number so they can place you."),
("Should I write Merry Christmas or Happy Holidays to a neighbour?","Use Merry Christmas if you know they celebrate it. If you are not sure, Happy Holidays or warm wishes for the season is friendly and safe."),
("What is a good small Christmas gift for a neighbour?","Home baking, a candle, a small plant or a jar of something nice all work. List the ingredients on anything homemade in case of allergies."),
("When should I give neighbours their Christmas cards?","Any time in the two weeks before Christmas is fine. Dropping it off by December 23 gives you a good chance of catching people before they travel.")],
"A card through the door takes two minutes and can change how a whole street feels. Pick a message, add your names, and mention one thing your neighbour did this year.",[
("Short Christmas messages for neighbours",[
"Merry Christmas from all of us next door!",
"Warm Christmas wishes from our front door to yours.",
"Merry Christmas to the best neighbours on the street.",
"Wishing you a cosy Christmas, just over the fence.",
"Happy Christmas, neighbour! So glad you live here.",
"Peace, joy and a quiet street to you this Christmas.",
"Sending Christmas cheer a few steps down the road.",
"Merry Christmas! Our home is happier with you nearby.",
"Season's greetings from the house with the crooked lights.",
"Have a lovely Christmas and a very happy New Year next door."]),
("Thank-you Christmas messages for kind neighbours",[
"Merry Christmas from next door! Thank you for every wave, every parcel you took in and every chat over the fence.",
"Thank you for keeping an eye on our place this year. It let us relax every time we went away. Merry Christmas.",
"You fed the cat, watered the plants and never once complained. Wishing you a very merry Christmas.",
"Your kindness this year meant more than you know. We hope Christmas brings plenty of it back to you.",
"Thank you for lending us half your toolbox this year. Merry Christmas, and yes, the ladder is coming back.",
"Good neighbours are hard to find and we got lucky. Have a wonderful Christmas.",
"You were there when we needed a hand, and we won't forget it. Merry Christmas to you and your family.",
"Thank you for being so patient during our building work. Wishing you a peaceful, drill-free Christmas."]),
("Funny Christmas messages for neighbours",[
"Merry Christmas! Your lights are better than ours and we have made our peace with it.",
"Wishing you a merry Christmas from the family you can definitely hear through the wall.",
"If Santa lands on the wrong roof, please send him one house over.",
"Merry Christmas! May your bins be collected on time all through the holidays.",
"We made you cookies. If they're terrible, please just wave politely as usual.",
"Merry Christmas to the only people who know how often we order takeaway.",
"Sorry in advance for the karaoke. Merry Christmas from next door!",
"Happy Christmas from the house that always takes its tree down in February."]),
("Christmas messages for new neighbours",[
"Merry Christmas and welcome to the street! We hope your first one here is a happy one.",
"First Christmas in the new house! Wishing you warm rooms and unpacked boxes.",
"We're so pleased you moved in. Knock any time if you need anything over the holidays. Merry Christmas.",
"Welcome and merry Christmas. We're at the house with the red door, and the kettle is usually on.",
"We haven't had a proper chat yet, so let's fix that in the new year. Until then, merry Christmas!",
"Moving is hard work. We hope Christmas gives you a proper rest in your new home."]),
("Christmas wishes for elderly neighbours",[
"Merry Christmas! It's always a pleasure to see you out and about. Please call on us if you need anything at all.",
"Wishing you a warm and happy Christmas. We'd love for you to join us for a mince pie this week.",
"Your stories about this street are one of our favourite things about living here. Merry Christmas.",
"Thinking of you this Christmas and looking forward to another year of chats by the gate.",
"Merry Christmas from all of us. We'll clear your path if it snows, so stay in and keep warm."]),
("Happy holidays messages for neighbours",[
"Happy holidays from our family to yours. We're grateful to share a street with you.",
"However you spend this season, we hope it's restful and full of people you love.",
"Warm winter wishes from next door, and a bright start to the new year.",
"Wishing your home light, laughter and good food this holiday season.",
"Happy holidays, neighbour! Here's to a friendly, peaceful year ahead on our street."]),
("Gift tag messages for neighbours",[
"A little something from next door. Merry Christmas!",
"Baked with love, about twenty steps from your kitchen.",
"For the best parcel-taker-inner in town.",
"A small treat for a great neighbour."])],
"""## How to write a Christmas card to your neighbours

1. **Use their names** if you know them. Check with another neighbour if you are unsure of the spelling.
2. **Thank them for one thing**, even if it is only a friendly wave.
3. **Sign clearly** with first names and your house or flat number.
4. **Add your phone number** if you would like them to be able to reach you.

More Christmas messages: [Christmas wishes for friends](/christmas-wishes-for-friends/), [Christmas wishes for family](/christmas-wishes-for-family/) and [Christmas messages for teachers](/christmas-messages-for-teachers/).""")

page("new-year-messages-for-boss","Happy New Year messages for boss: a blank white card on an office desk with a gold pen, coffee and gold confetti",
"Happy New Year Messages for Boss: {n} Professional Wishes","New Year messages for boss",
"{n} happy New Year messages for your boss or manager: short texts, professional email lines, thank-you notes, light humour and group messages, ready to copy.",
"Holiday wishes",
"A good New Year message for your boss is short, sincere and professional. For example: Happy New Year! Thank you for your guidance and trust this year. I've learned a lot from working with you and look forward to what we take on next. Keep it to two or three sentences and mention one real thing they helped you with.",
[("Should I send my boss a New Year message?","It is optional, and a short one is usually welcome. If your workplace is formal, send it by work email or chat instead of to a personal number."),
("How do I wish my boss a happy New Year without flattering them?","Thank them for one specific thing, such as advice on a project or support in a busy month. Specific thanks sounds honest, while general praise can sound like flattery."),
("What should I not say in a New Year message to my boss?","Skip pay, promotions, complaints and jokes about other people. Those belong in a meeting, not a greeting."),
("Can the team send one New Year message to the boss?","Yes. A single card or message signed by everyone is thoughtful and saves your manager from answering ten separate notes.")],
"You don't need a long speech. Choose a line that fits how you normally talk to your boss, change one detail, and send it on the last or first working day of the year.",[
("Short happy New Year messages for boss",[
"Happy New Year! Thank you for your support this year.",
"Wishing you a happy, healthy New Year and a good rest before we start again.",
"Happy New Year, boss. I'm looking forward to another good year with the team.",
"All the best for the year ahead, and thank you for this one.",
"Happy New Year to you and your family.",
"Thank you for leading us through a busy year. Enjoy the break!",
"Wishing you success, good health and a calm January.",
"Happy New Year! It's good to work for someone who listens."]),
("Professional New Year messages for your manager",[
"Happy New Year! Thank you for your guidance and trust this year. I've learned a lot from working with you and look forward to what we take on next.",
"As the year closes, I wanted to thank you for your clear direction and steady support. Wishing you a successful new year.",
"Wishing you and your family a happy and prosperous New Year. I appreciate the opportunities you have given me this year.",
"Thank you for a year of good advice and fair feedback. I hope the year ahead brings you every success.",
"Happy New Year. I'm proud of what the team achieved under your leadership and ready for the next set of goals.",
"I hope you have a restful break and a strong start to the new year. Thank you for everything you do for the team.",
"Please accept my best wishes for the New Year. It has been a pleasure working with you.",
"Wishing you a year of good decisions, good health and good results. Happy New Year."]),
("Thank-you New Year messages for a great boss",[
"Thank you for backing me when it counted this year. I hope the new one is kind to you. Happy New Year!",
"You took the time to explain things when you were busiest. I noticed, and I'm grateful. Happy New Year.",
"Thank you for trusting me with more this year. It gave me confidence I didn't have last January.",
"I've grown more this year than in the last three, and a lot of that is down to you. Happy New Year.",
"Thank you for understanding when family had to come first. It made a hard time easier. Wishing you a wonderful New Year.",
"You share the credit and take the blame, and the whole team sees it. Happy New Year to a boss worth working for.",
"Thank you for always making time for a question, even the small ones. Have a very happy New Year."]),
("Light and funny New Year wishes for boss",[
"Happy New Year! My resolution is to reply to your emails before you ask if I saw them.",
"Wishing you a year of short meetings and long weekends.",
"Happy New Year, boss. May every spreadsheet add up the first time.",
"Here's to a new year, a clean inbox and at least one week before it fills up.",
"Happy New Year! I promise to bring you solutions this year, or at least better snacks.",
"May your coffee be strong and your calendar have gaps in it. Happy New Year!"]),
("New Year messages for boss from the team",[
"Happy New Year from all of us. Thank you for keeping the team together through a full and busy year.",
"To our boss: thank you for the trust, the patience and the occasional cake. Happy New Year from the whole team.",
"We're grateful for your leadership this year and ready for the next one. Warm New Year wishes from everyone.",
"You looked after us this year, so we hope someone looks after you over the break. Happy New Year from your team.",
"From every desk and every video call, happy New Year. We're glad you're the one running things."]),
("New Year wishes for a new or former boss",[
"Happy New Year! Thank you for the warm welcome. I'm excited for my first full year on your team.",
"I've only worked with you a short while, but I already feel supported. Wishing you a great New Year.",
"Happy New Year to the best manager I've had. I still use your advice most weeks.",
"We may not work together now, but I still think of you as a mentor. Wishing you a very happy New Year.",
"New job, same gratitude. Thank you for helping me get here, and happy New Year."]),
("New Year email lines for boss",[
"Before I sign off for the year, I wanted to say thank you and wish you a happy New Year.",
"I hope you get a proper break. I'll pick up our open items in the first week of January. Happy New Year!",
"Thank you for a good year. I'm looking forward to talking through our plans when we're both back."])],
"""## Example New Year email to your boss

**Subject:** Happy New Year

Hi [Name],

Before we finish for the year, I wanted to say thank you. Your help with [project] made a real difference, and I learned a lot from it.

I hope you have a restful break with your family. Happy New Year, and see you on [date].

[Your name]

## When should you send it?

The last working day before the break or the first day back both work well. At midnight on New Year's Eve, a message to your boss can wait until morning.

More work messages: [New Year wishes for coworkers](/new-year-wishes-for-coworkers/), [Christmas messages for coworkers and boss](/christmas-messages-for-coworkers-and-boss/) and [birthday wishes for boss](/birthday-wishes-for-boss/).""")

page("good-morning-messages","Good morning messages: a steaming cup of coffee, a folded note and wildflowers on a wooden tray in sunlit bed linen",
"Good Morning Messages: {n} Sweet, Funny and Short Texts","Good morning messages",
"{n} good morning messages to copy and send: short texts, sweet lines for him and her, messages for friends and family, funny wake-ups and Monday motivation.",
"Everyday messages",
"A good morning message works best when it is short and sounds like you. For example: Good morning! I hope today is kinder than yesterday and your coffee is exactly right. For a partner, add something personal, such as a plan for tonight. For a friend, mention what they have on that day and wish them luck.",
[("What is a cute way to say good morning?","Try something small and personal, like: Morning, sunshine. You were my first thought and coffee was a close second. One warm line is enough."),
("What can I text instead of good morning?","Ask about their day or mention it directly: Big day today, you're ready for this. It shows you remembered, which means more than a standard greeting."),
("Is it too much to text good morning every day?","It depends on the person. If they reply warmly, keep going. If replies are slow or short, send one now and then and let them start some mornings too."),
("What is a good morning message for someone having a hard time?","Keep it gentle and ask for nothing back: Good morning. Thinking of you today, no need to reply. An offer of one practical thing, like dinner, helps as well.")],
"Some mornings a two-line text is the best part of someone's day. Find a message below, tap copy, and change a word or two so it sounds like you.",[
("Short good morning messages",[
"Good morning! Hope your day starts gently.",
"Morning! Go and have a brilliant day.",
"Rise and shine. Today's a fresh page.",
"Good morning, sunshine. The day is lucky to have you.",
"Wishing you a calm morning and good news by lunch.",
"Morning! Breakfast first, worries later.",
"Good morning. You've got this, whatever this is.",
"New day, clean slate, hot coffee. Good morning!"]),
("Good morning messages for her",[
"Good morning, beautiful. I smiled before I even got out of bed and it was your fault.",
"Morning, my love. I hope today gives you back some of the kindness you give everyone else.",
"Good morning. I can't stop the alarm from ringing, but I can promise dinner tonight.",
"You looked so peaceful that I left quietly. Have a lovely day, and check the kitchen for breakfast.",
"Good morning to the woman who makes ordinary Tuesdays feel like plans.",
"Waking up knowing you're mine is still my favourite part of the day. Good morning.",
"Morning, gorgeous. Walk into today like you own the place."]),
("Good morning messages for him",[
"Good morning, handsome. Your side of the bed is already missed.",
"Morning, my love. Go and be great today, then come home and tell me all about it.",
"Good morning to the man who makes me feel safe and makes me laugh, often at the same time.",
"I hope your day goes smoothly and your team wins tonight. Good morning!",
"You were on my mind before the kettle boiled. Have a good day, love.",
"Good morning. I don't say it enough, but I'm proud of how hard you work.",
"Morning, you. Counting the hours until you're back on the sofa with me."]),
("Good morning messages for friends",[
"Morning, friend! Just checking you're awake and reminding you that you're brilliant.",
"Good morning! Today's goal: one good laugh. Call me if you need help with that.",
"Hope your day is full of green lights and short queues.",
"Good morning to my favourite person to send nonsense to before 9am.",
"Good luck today! I'm cheering for you from here. Text me when it's done.",
"Morning! It's been too long. Coffee this week?"]),
("Good morning messages for family",[
"Good morning, Mum. Hope you get to drink your tea while it's hot today.",
"Morning, Dad. Have a good day, and thank you for still answering when I call for advice.",
"Good morning, family! Wishing everyone a safe and happy day.",
"Morning, kiddo. Be kind, be curious and eat something other than toast.",
"Good morning from far away. I can almost smell the breakfast at home."]),
("Funny good morning messages",[
"Good morning! I've checked, and sadly it is not the weekend.",
"Morning. Please don't speak to me until one of us has had coffee. Ideally me.",
"Rise and shine! Or just rise. Shining is optional before ten.",
"Good morning to everyone except my alarm clock.",
"You survived getting out of bed. The hardest part of the day is done.",
"Morning! May your socks match and your phone be fully charged."]),
("Motivational and Monday good morning messages",[
"Good morning. You don't have to do it all today, just the next thing.",
"Happy Monday! Start small, keep going, and let the week catch up with you.",
"Yesterday is finished. Good morning, and good luck with the part you can still change.",
"Good morning. Small steps count, even the slow and sleepy ones.",
"It's Monday, but it's also a chance to make a good start. Have a strong week!"]),
("Good morning blessings",[
"Good morning. May God guide your steps and bring peace to your day.",
"This is a new day and a new gift. Wishing you a blessed morning.",
"I said a little prayer for you this morning. Have a day filled with grace.",
"Good morning! May your heart be light and your blessings easy to see today."])],
"""## How to write a good morning text

1. **Keep it to one or two lines**, so they can read it half awake.
2. **Mention their day**: an exam, a trip, a meeting or a day off.
3. **Don't expect a fast reply.** A morning message is a small gift, not a question they have to answer.

Looking for something for a special day? See [birthday wishes for husband](/birthday-wishes-for-husband/), [anniversary wishes for wife](/anniversary-wishes-for-wife/) and [funny birthday wishes for friends](/funny-birthday-wishes-for-friends/).""")
