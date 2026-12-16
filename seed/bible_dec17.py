# Writes the 17 Dec 2026 biblereadingplan pages (faith verses, anxiety verses, Psalms in 30 days).
# Verse text, counts, minutes and the 30-day morning/evening split are computed from the public-domain KJV JSON
# (github.com/thiagobodruk/bible, en_kjv.json). Short quotes are asserted against it.
# usage: python3 seed/bible_dec17.py /path/en_kjv.json
import os, sys
H = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(H, 'bible_dec07.py')).read().split("if __name__")[0])
src15 = open(os.path.join(H, 'bible_dec15.py')).read()
exec('def split(' + src15.split('def split(')[1].split('def label(')[0])
exec('def daymins(' + src15.split('def daymins(')[1].split('# ---------- 1.')[0])
def has(t, b, c, v):
    assert t in verse(b, c, v).replace('\u2019', "'"), (t, b, c, v, verse(b, c, v)); return t
OUT = os.path.join(H, '..', 'sites/biblereadingplan/content/')
D = '2026-12-17'
def put(slug, s):
    assert '\u2014' not in s and '\u2013' not in s, slug
    open(OUT + slug + '.md', 'w').write(s); print('wrote', slug, len(s.split()), 'words')
def groups(G):
    refs = [x for _, v in G for x in v]; assert len(set(refs)) == len(refs), 'repeat'
    return len(refs), ''.join(f'## {h}\n\n' + '\n'.join(q(*v) for v in vs) + '\n' for h, vs in G)
def cardtable(rows): return '| Line | Reference | Good for |\n| --- | --- | --- |\n' + ''.join(f'| {has(t,b,c,v)} | {"Psalm" if b=="Psalms" else b} {c}:{v} | {w} |\n' for t, b, c, v, w in rows)
COPY = ('Can I copy these verses for cards or a church bulletin?', 'Yes. The King James Version is in the public domain in the United States. In the UK, rights in it are held by the Crown, so check with the publisher before printing a large run there. Add the reference and "KJV".')

# ---------- 1. faith ----------
G = [
 ('What does the Bible say faith is?', [('Hebrews',11,1),('Hebrews',11,6),('2 Corinthians',5,7),('Romans',10,17),('Romans',1,17),('Hebrews',11,3)]),
 ('What did Jesus say about faith?', [('Matthew',17,20),('Mark',11,22,24),('Mark',9,23,24),('Luke',17,5,6),('Matthew',9,29),('Mark',5,34),('John',20,29),('Matthew',14,31)]),
 ('Bible verses about having faith in hard times', [('James',1,2,3),('1 Peter',1,7),('Psalms',56,3),('Proverbs',3,5,6),('Habakkuk',2,4),('Ephesians',6,16),('Isaiah',26,4),('Job',13,15)]),
 ('Which verses say we are saved by faith?', [('Ephesians',2,8,9),('Romans',5,1),('Romans',10,9,10),('Galatians',2,20),('John',3,16),('Acts',16,31)]),
 ('What does the Bible say about faith and works?', [('James',2,17),('James',2,26),('Galatians',5,6),('1 Corinthians',13,2)]),
 ('Verses about keeping and sharing your faith', [('2 Timothy',4,7),('1 Timothy',6,12),('1 Corinthians',16,13),('Hebrews',12,1,2),('Romans',1,12),('1 John',5,4)]),
]
N, body = groups(G)
a1 = has('faith is the substance of things hoped for, the evidence of things not seen', 'Hebrews', 11, 1)
a2 = has('we walk by faith, not by sight', '2 Corinthians', 5, 7); a3 = has('faith cometh by hearing, and hearing by the word of God', 'Romans', 10, 17)
a4 = has('Lord, I believe; help thou mine unbelief', 'Mark', 9, 24); has('as a grain of mustard seed', 'Matthew', 17, 20)
s = front('bible-verses-about-faith-kjv', 'Old leather Bible beside a jar of mustard seeds and a green seedling, for Bible verses about faith in the KJV',
 f'Bible Verses About Faith (KJV): {N} Verses by Theme', 'Bible verses about faith',
 f'{N} Bible verses about faith from the King James Version, word for word: Hebrews 11:1, 2 Corinthians 5:7, the mustard seed and short lines for cards.',
 'Guides',
 f'The best-known Bible verse about faith is Hebrews 11:1: "Now {a1}." Others are 2 Corinthians 5:7 ("{a2}"), Romans 10:17 ("{a3}") and Matthew 17:20, about faith like a mustard seed. This page quotes {N} passages in full from the King James Version.',
 [('What is the Bible\'s definition of faith?', f'Hebrews 11:1 comes closest to a definition. It calls faith "the substance of things hoped for", which means being sure of something you cannot see yet. The rest of the chapter gives examples, such as Noah, Abraham and Moses.'),
  ('What is the mustard seed verse?', 'Matthew 17:20. Jesus says faith the size of a mustard seed can move a mountain. Luke 17:6 has a similar saying about a sycamine tree. The point is that even small faith counts.'),
  ('Which verse helps when I am struggling to believe?', f'Mark 9:24. A father asking Jesus to heal his son says, "{a4}." He brings his doubt to Jesus openly, and his son is healed.'),
  ('Do James and Paul disagree about faith and works?', 'Christians have discussed this for centuries. A common reading is that Paul is explaining how a person is made right with God, while James is describing what real faith looks like in daily life.'),
  COPY], 'verse text')
for n in ('Noah', 'Abraham', 'Moses'): assert any(n in clean(x) for x in ch('Hebrews', 11))
has('sycamine tree', 'Luke', 17, 6)
s += f'''The Bible talks about faith a great deal, so the hard part is choosing. These {N} passages are quoted word for word from the King James Version (KJV) and sorted by the question people usually bring.

{body}## Short Bible verses about faith for cards and texts

''' + cardtable([('we walk by faith, not by sight','2 Corinthians',5,7,'A big decision'),('help thou mine unbelief','Mark',9,24,'A friend with doubts'),('Have faith in God','Mark',11,22,'Anyone'),('According to your faith be it unto you','Matthew',9,29,'Encouragement'),('What time I am afraid, I will trust in thee','Psalms',56,3,'Illness or worry'),('I have kept the faith','2 Timothy',4,7,'A retirement or memorial'),('The just shall live by faith','Galatians',3,11,'A confirmation or baptism')]) + f'''
## Which chapters about faith should I read in full?

| Chapter | What it covers | Minutes |
| --- | --- | --- |
''' + ''.join(f'| {b} {c} | {t} | {mins(b,c)} |\n' for b, c, t in [('Hebrews',11,'People in the Old Testament who trusted God'),('Romans',4,'Abraham, and why his faith mattered'),('James',2,'Faith that shows in what you do'),('Mark',5,'Two stories of healing and faith'),('Genesis',22,"Abraham and Isaac, the story behind part of Hebrews 11")]) + '''
Minutes are for the whole chapter at 200 words a minute.

## How do I use these verses well?

- **Read the lines around the verse.** Matthew 17:20 answers a question from the disciples after they failed to heal a boy. It is not a general promise about getting whatever you want.
- **Learn one by heart.** 2 Corinthians 5:7 is only eight words in the KJV.
- **Pray the honest ones.** Mark 9:24 and Luke 17:5 are already short prayers.
- **Put it next to a job to do.** James would approve: choose one small act that fits the verse.

## Related pages

- [Bible verses about hope (KJV)](/bible-verses-about-hope-kjv/)
- [Bible verses about strength (KJV)](/bible-verses-about-strength-kjv/)
- [Romans reading plan](/romans-reading-plan/)
- [Bible verses for anxiety (KJV)](/bible-verses-for-anxiety-kjv/)
'''
assert len(re.sub(r'[():,;.]', '', verse('2 Corinthians',5,7)).split()) == 8, verse('2 Corinthians',5,7)
has('Why could not we cast him out', 'Matthew', 17, 19); has('Increase our faith', 'Luke', 17, 5)
put('bible-verses-about-faith-kjv', s)

# ---------- 2. anxiety ----------
G = [
 ('What did Jesus say about worry?', [('Matthew',6,25,27),('Matthew',6,28,30),('Matthew',6,33,34),('Luke',12,25,26),('John',14,1),('John',14,27),('Matthew',11,28,30)]),
 ('Bible verses for anxiety right now', [('Philippians',4,6,7),('1 Peter',5,7),('Psalms',55,22),('Psalms',94,19),('Psalms',56,3),('Isaiah',41,10),('2 Timothy',1,7),('Psalms',34,4)]),
 ('Bible verses for worry at night', [('Psalms',4,8),('Psalms',3,5),('Proverbs',3,24),('Psalms',63,6,7),('Psalms',121,3,4)]),
 ('Bible verses for worry about money or the future', [('Philippians',4,19),('Jeremiah',17,7,8),('Psalms',37,5),('Proverbs',3,5,6),('Lamentations',3,22,23),('Hebrews',13,5)]),
 ('Psalms for when you feel overwhelmed', [('Psalms',61,2),('Psalms',23,4),('Psalms',46,1,2),('Psalms',42,11),('Psalms',139,23,24),('Psalms',34,18)]),
]
N, body = groups(G)
b1 = has('Be careful for nothing', 'Philippians', 4, 6); b2 = has('Casting all your care upon him; for he careth for you', '1 Peter', 5, 7)
b3 = has('What time I am afraid, I will trust in thee', 'Psalms', 56, 3); has('Take therefore no thought for the morrow', 'Matthew', 6, 34)
b4 = has('I will both lay me down in peace, and sleep', 'Psalms', 4, 8); has('Heaviness in the heart of man maketh it stoop', 'Proverbs', 12, 25)
s = front('bible-verses-for-anxiety-kjv', 'Leather Bible, cup of tea and knitted blanket by a rainy window, for Bible verses for anxiety in the KJV',
 f'Bible Verses for Anxiety and Worry (KJV): {N} Verses', 'Bible verses for anxiety',
 f'{N} Bible verses for anxiety and worry from the King James Version: verses for right now, for night time, for money worries, and short lines to remember.',
 'Guides',
 f'Good Bible verses for anxiety include Philippians 4:6 to 7 ("{b1}; but in every thing by prayer"), 1 Peter 5:7 ("{b2}"), Psalm 56:3 ("{b3}") and Matthew 6:34, where Jesus says not to worry about tomorrow. This page quotes {N} KJV passages in full, sorted by what is worrying you.',
 [('What does "be careful for nothing" mean in Philippians 4:6?', 'In older English, "careful" meant full of care, or anxious. The verse means do not be anxious about anything, and bring it to God in prayer. It is not telling you to be careless.'),
  ('What is a short Bible verse for a panicky moment?', f'Psalm 56:3: "{b3}." It is ten words, so you can say it in one slow breath. It also admits the fear instead of denying it.'),
  ('What Bible verse should I read when I cannot sleep?', f'Psalm 4:8: "{b4}: for thou, LORD, only makest me dwell in safety." Psalm 121 is a good full chapter to read in bed.'),
  ('Is it a sin to feel anxious?', 'Many people in the Bible were afraid, and the Psalms say so openly. Psalm 94:19 and Psalm 42:11 are both prayers from someone who is troubled. Churches explain the commands about worry in different ways, so a pastor or priest is a good person to ask.'),
  ('Can Bible verses replace treatment for anxiety?', 'No. They can comfort you and sit alongside other help. If worry is affecting your sleep, work or relationships, speak to a doctor or a counsellor as well.')], 'verse text')
has('in every thing by prayer', 'Philippians', 4, 6); has('for thou, LORD, only makest me dwell in safety', 'Psalms', 4, 8)
assert len(verse('Psalms',56,3).split()) == 10
s += f'''If you are anxious today, start with one verse and read it slowly, twice. Each passage here is quoted word for word from the King James Version (KJV). You do not need to read the whole page.

{body}## Short verses to remember when you are worried

''' + cardtable([('What time I am afraid, I will trust in thee','Psalms',56,3,'A frightening moment'),('he careth for you','1 Peter',5,7,'Feeling alone'),('Let not your heart be troubled','John',14,1,'A text to a friend'),('Fear thou not; for I am with thee','Isaiah',41,10,'A hospital visit or exam'),('lead me to the rock that is higher than I','Psalms',61,2,'Too much at once'),('Sufficient unto the day is the evil thereof','Matthew',6,34,'Worry about next week')]) + f'''
## What do the old words mean?

The KJV was first printed in 1611, and some of its words about worry have changed since.

| KJV phrase | Where | In today's English |
| --- | --- | --- |
| {has('Be careful for nothing','Philippians',4,6)} | Philippians 4:6 | Do not be anxious about anything |
| {has('Take therefore no thought for the morrow','Matthew',6,34)} | Matthew 6:34 | Do not worry about tomorrow |
| {has('Sufficient unto the day is the evil thereof','Matthew',6,34)} | Matthew 6:34 | Each day has enough trouble of its own |
| {has('why art thou disquieted within me','Psalms',42,11)} | Psalm 42:11 | Why are you so unsettled inside me? |

## A seven-day reading plan for anxious weeks

| Day | Read | Minutes |
| --- | --- | --- |
''' + ''.join(f'| {i} | {"Psalm" if b=="Psalms" else b} {c} | {mins(b,c)} |\n' for i, (b, c) in enumerate([('Psalms',23),('Matthew',6),('Psalms',121),('Philippians',4),('Psalms',46),('John',14),('Psalms',34)], 1)) + '''
Minutes are for the whole chapter at 200 words a minute. Missed a day? Carry on from where you stopped.

## How can I use a verse when anxiety starts?

- **Say it out loud.** Hearing your own voice can slow you down.
- **Pair it with your breathing.** Psalm 56:3 has two halves, one for breathing in and one for breathing out.
- **Write the worry next to the verse.** 1 Peter 5:7 talks about handing your care over, and a list makes that feel real.
- **Tell someone.** Proverbs 12:25 says "Heaviness in the heart of man maketh it stoop: but a good word maketh it glad."

Verses are not a test of how strong your faith is. If worry does not lift, or it is getting in the way of daily life, please talk to a doctor, a counsellor or someone you trust. If you ever feel unsafe, contact your local emergency number or a crisis line straight away.

## Related pages

- [Bible verses about peace (KJV)](/bible-verses-about-peace-kjv/)
- [Bible verses about hope (KJV)](/bible-verses-about-hope-kjv/)
- [Psalms in 30 days](/psalms-in-30-days/)
'''
has('but a good word maketh it glad', 'Proverbs', 12, 25)
put('bible-verses-for-anxiety-kjv', s)

# ---------- 3. Psalms in 30 days ----------
sp = split(['Psalms'], 30); M = daymins(sp); nv = lambda d: sum(len(ch(*x)) for x in d)
assert [x for d in sp for x in d] == [('Psalms', c) for c in range(1, 151)]
W = lambda d: sum(words(*x) for x in d)
def lb(d): a, z = d[0][1], d[-1][1]; return f'Psalm {a}' if a == z else f'Psalms {a} {"and" if z == a+1 else "to"} {z}'
def half(d):
    if len(d) == 1:
        c = d[0][1]; n = len(ch('Psalms', c)); v = [len(clean(x).split()) for x in ch('Psalms', c)]
        k = min(range(1, n), key=lambda i: abs(sum(v[:i]) - sum(v)/2))
        if c == 119: k = min(range(8, n, 8), key=lambda i: abs(sum(v[:i]) - sum(v)/2))
        return f'Psalm {c}:1 to {k}', f'Psalm {c}:{k+1} to {n}'
    k = min(range(1, len(d)), key=lambda i: abs(W(d[:i]) - W(d)/2)); return lb(d[:k]), lb(d[k:])
tot = round(W([x for d in sp for x in d])/200); avg = tot/30
rows = ''.join(f'<tr><td><input type="checkbox" aria-label="Day {i} done"></td><td>Day {i}</td><td>{half(d)[0]}</td><td>{half(d)[1]}</td><td>{nv(d)}</td><td>{m}</td></tr>\n' for i, (d, m) in enumerate(zip(sp, M), 1))
d119 = next(i for i, d in enumerate(sp, 1) if ('Psalms', 119) in d); lm = max(range(30), key=lambda i: W(sp[i]))+1
day = lambda c: next(i for i, d in enumerate(sp, 1) if ('Psalms', c) in d)
longest = max(range(1, 151), key=lambda c: len(ch('Psalms', c))); short = min(range(1, 151), key=lambda c: len(ch('Psalms', c)))
assert (longest, short) == (119, 117)
for c, v in ((41,13),(72,19),(89,52),(106,48)): has('Amen', 'Psalms', c, v)
s = front('psalms-in-30-days', 'Open old Bible and small wooden harp on a stone wall above a sheep pasture, for a Psalms in 30 days reading plan',
 'Psalms in 30 Days: Free Reading Plan, Morning and Evening', 'Psalms in 30 days',
 f'Read all 150 Psalms in 30 days with this free plan: about {round(avg)} minutes a day, split into morning and evening readings, with a checklist and psalms by mood.',
 'Reading plan',
 f'To read the Psalms in 30 days, read about five a day, or around {round(avg)} minutes. This free plan covers all 150 Psalms in order and balances the days by length, so days with short Psalms have more of them. Each day is split into a morning and an evening reading. The longest is Day {lm}, at about {M[lm-1]} minutes.',
 [('How many Psalms should I read a day to finish in a month?', f'Five a day finishes all 150 in exactly 30 days. The Psalms vary from 2 verses to 176, though, so this plan balances the days by word count and gives you between {min(len(d) for d in sp)} and {max(len(d) for d in sp)} a day.'),
  ('How long does it take to read the whole book of Psalms?', f'About {tot/60:.1f} hours at 200 words a minute, based on the King James Version. Reading aloud or stopping to pray will take longer.'),
  ('What is the longest Psalm?', f'Psalm 119, with 176 verses. It is on Day {d119} in this plan. The shortest is Psalm 117, with 2 verses.'),
  ('Can I start the plan on any day of the month?', 'Yes. It uses day numbers, not dates. If you start on the 1st, the day number matches the date, which makes it easy to repeat each month.'),
  ('Do Catholic and Orthodox Bibles number the Psalms differently?', 'Some do. Bibles that follow the older Greek numbering are one number behind for most of the book, so the shepherd Psalm is 22 instead of 23. This plan uses the numbering in the King James Version and most modern English Bibles.')],
 'verse counts, reading times, daily split and quotes computed')
cnt = lambda a, b: b-a+1
s += f'''The Psalms are songs and prayers, so they suit short, regular readings. This plan takes you through the whole book in order, with {sum(len(c) for c in B[NAMES.index('Psalms')]['chapters']):,} verses over 30 days. Use both halves of the day, or read them together.

## Psalms in 30 days: the full plan

<table class="left plan"><tr><th></th><th>Day</th><th>Morning</th><th>Evening</th><th>Verses</th><th>Minutes</th></tr>
{rows}</table>

Minutes are for the whole day, estimated from the King James Version at 200 words a minute. Any translation will work.

## How does the plan work?

- **In order, 1 to 150.** You will not need to flip around.
- **Balanced by length.** The shortest day is about {min(M)} minutes and the longest is about {max(M)}.
- **Two short sittings.** Morning and evening are split as evenly as possible without cutting a Psalm, except where one long Psalm fills the day.
- **Easy to repeat.** Start again next month and you will notice different lines.

## What are the five books of Psalms?

The Psalms are divided into five parts. Books one to four each end with a line of praise and an "Amen".

| Book | Psalms | How many | Starts on |
| --- | --- | --- | --- |
''' + ''.join(f'| {n} | {a} to {b} | {cnt(a,b)} | Day {day(a)} |\n' for n, a, b in [('One',1,41),('Two',42,72),('Three',73,89),('Four',90,106),('Five',107,150)]) + f'''
## Which Psalm should I read today?

If you want one Psalm for a particular moment, try these.

| When you feel | Psalm | A line from it |
| --- | --- | --- |
''' + ''.join(f'| {m} | Psalm {c} | {has(t,"Psalms",c,v)} (verse {v}) |\n' for m, c, v, t in [
 ('Afraid',27,1,'The LORD is my light and my salvation; whom shall I fear?'),('Tired or lost',23,3,'He restoreth my soul'),('Guilty',51,10,'Create in me a clean heart, O God'),
 ('Thankful',103,2,'Bless the LORD, O my soul, and forget not all his benefits'),('Low',42,11,'Why art thou cast down, O my soul?'),('Unable to sleep',4,8,'I will both lay me down in peace, and sleep'),
 ('In need of help',121,2,'My help cometh from the LORD, which made heaven and earth'),('Amazed by nature',19,1,'The heavens declare the glory of God'),('Forgotten by God',13,1,'How long wilt thou forget me, O LORD? for ever?')]) + f'''
## What should I know before I start?

- **Some Psalms are angry.** Psalms 58, 109 and 137 ask God to punish enemies in strong words. They are prayers from people in pain, not instructions.
- **Many Psalms change mood halfway.** Psalm 13 starts with "How long" and ends with singing. Read to the last verse.
- **Lines come in pairs.** The second line often repeats or sharpens the first, so slow down and read both.
- **Psalm 119 is a long poem about God's word.** Day {d119} is the one to plan for.

## What can I do after the 30 days?

- Add a chapter of wisdom each day with [Psalms and Proverbs in a month](/psalms-and-proverbs-in-a-month/).
- Read [Proverbs in 31 days](/proverbs-in-31-days/) next.
- Move to the life of Jesus with the [Gospels in 30 days](/gospels-in-30-days/).
- Worried at the moment? See our [Bible verses for anxiety](/bible-verses-for-anxiety-kjv/), many of them from the Psalms.
'''
has('I will sing unto the LORD', 'Psalms', 13, 6)
put('psalms-in-30-days', s)
for i, (d, m) in enumerate(zip(sp, M), 1): print(i, half(d), nv(d), m)
