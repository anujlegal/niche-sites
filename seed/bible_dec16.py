# Writes the 16 Dec 2026 biblereadingplan pages (chronological plan 2027, Valentine's Day verses, Easter plan 2027).
# Verse text, counts, minutes and the 365-day split are computed from the public-domain KJV JSON
# (github.com/thiagobodruk/bible, en_kjv.json). ORDER is an editorial chapter-level sequence; the script
# asserts that all 1,189 chapters appear exactly once.
# usage: python3 seed/bible_dec16.py /path/en_kjv.json
import os, sys, datetime as dt
H = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(H, 'bible_dec07.py')).read().split("if __name__")[0])
src15 = open(os.path.join(H, 'bible_dec15.py')).read()
exec('def q(' + src15.split('def q(')[1].split('# ---------- 1.')[0])
def has(t, b, c, v):
    assert t in verse(b, c, v).replace('\u2019', "'"), (t, b, c, v, verse(b, c, v)); return t
OUT = os.path.join(H, '..', 'sites/biblereadingplan/content/')
D = '2026-12-16'

# ---------- 1. chronological ----------
assert not any(w in verse('Job', c, v) for c in range(1, 43) for v in range(1, len(ch('Job', c))+1) for w in ('Israel', 'Moses'))
ORDER = [
('Creation to the Exodus', '''Genesis 1-11; Job 1-42; Genesis 12-50; Exodus 1-40; Leviticus 1-27; Numbers 1-14; Psalms 90; Numbers 15-36; Deuteronomy 1-34'''),
('Joshua, the judges and Ruth', '''Joshua 1-24; Judges 1-21; Ruth 1-4'''),
('Samuel, Saul and David', '''1 Samuel 1-16; Psalms 8,19,23,29; 1 Samuel 17-19; Psalms 59,11; 1 Samuel 20-21; Psalms 56,34; 1 Samuel 22; Psalms 52,57,142; 1 Samuel 23; Psalms 54,63;
 1 Samuel 24; Psalms 7; 1 Samuel 25-27; Psalms 12,13,17,31,35; 1 Samuel 28-31; 1 Chronicles 1-10; Psalms 22,25,27,28; 2 Samuel 1-4; Psalms 6,9,10,14,16; 2 Samuel 5; 1 Chronicles 11-14; 2 Samuel 6; 1 Chronicles 15-16;
 Psalms 24,96,105,106,15,68; 2 Samuel 7; 1 Chronicles 17; Psalms 2,110; 2 Samuel 8; 1 Chronicles 18; Psalms 60,108; 2 Samuel 9-10; 1 Chronicles 19; Psalms 20,21; 2 Samuel 11; 1 Chronicles 20; 2 Samuel 12; Psalms 51,32,38;
 Psalms 101,103,104,109; 2 Samuel 13-15; Psalms 3,4,5; 2 Samuel 16-18; Psalms 26,41,55,61,62,64,69,70,71; 2 Samuel 19-21; Psalms 53,58,65-67; 2 Samuel 22; Psalms 18; 2 Samuel 23-24; 1 Chronicles 21-22; Psalms 30; 1 Chronicles 23-25;
 Psalms 33,36,37,39,40,42-50,73,75-78,80-84,86,87,91-95,97-100; 1 Chronicles 26-27; 1 Kings 1; 1 Chronicles 28-29; Psalms 138-141,143-145; 1 Kings 2'''),
('Solomon and the temple', '''2 Chronicles 1; 1 Kings 3; Psalms 72; 1 Kings 4; Psalms 88,89; Song of Solomon 1-8; Proverbs 1-24; 1 Kings 5-6; 2 Chronicles 2-3; 1 Kings 7; 2 Chronicles 4; 1 Kings 8; 2 Chronicles 5-7;
 Psalms 111,112,135,136; 1 Kings 9-10; 2 Chronicles 8-9; 1 Kings 11; Ecclesiastes 1-12'''),
('Two kingdoms and the prophets', '''1 Kings 12-14; 2 Chronicles 10-12; 1 Kings 15; 2 Chronicles 13-16; 1 Kings 16-22; 2 Chronicles 17-20; 2 Kings 1-8; 2 Chronicles 21; 2 Kings 9-11; 2 Chronicles 22-23; 2 Kings 12; 2 Chronicles 24; Joel 1-3;
 2 Kings 13-14; 2 Chronicles 25; Jonah 1-4; Amos 1-9; Hosea 1-14; 2 Kings 15; 2 Chronicles 26; Isaiah 1-6; 2 Chronicles 27; Micah 1-7; 2 Kings 16; 2 Chronicles 28; Isaiah 7-12; 2 Kings 17; Isaiah 13-27; 2 Kings 18;
 2 Chronicles 29-31; Proverbs 25-31; Isaiah 28-37; 2 Kings 19; 2 Chronicles 32; 2 Kings 20; Isaiah 38-66; 2 Kings 21; 2 Chronicles 33; Nahum 1-3; Zephaniah 1-3'''),
('The fall of Jerusalem and the exile', '''2 Kings 22; 2 Chronicles 34; Jeremiah 1-6; 2 Kings 23; 2 Chronicles 35; Habakkuk 1-3; Jeremiah 26; Jeremiah 7-20; Jeremiah 22; Jeremiah 35; Jeremiah 25; Jeremiah 36; Jeremiah 45-49; Daniel 1-2; 2 Kings 24;
 Jeremiah 23-24; Jeremiah 27-29; Jeremiah 50-51; Ezekiel 1-24; Jeremiah 21; Jeremiah 34; Jeremiah 30-33; Jeremiah 37-38; 2 Kings 25; Jeremiah 39; Jeremiah 52; 2 Chronicles 36; Lamentations 1-5; Psalms 74,79; Obadiah 1; Jeremiah 40-44;
 Ezekiel 25-48; Psalms 102,137; Daniel 3-4; Daniel 7-8; Daniel 5; Daniel 9; Daniel 6'''),
('The return from exile', '''Ezra 1-3; Psalms 107; Daniel 10-12; Ezra 4; Haggai 1-2; Zechariah 1-14; Ezra 5-6; Psalms 85,113-118,120-134; Esther 1-10; Ezra 7-10; Psalms 119; Nehemiah 1-13; Psalms 1,146-150; Malachi 1-4'''),
('The life of Jesus', '''Luke 1; Matthew 1; Luke 2; Matthew 2-3; Mark 1; Luke 3; Matthew 4; Luke 4; John 1-4; Matthew 8; Mark 2; Luke 5; John 5; Matthew 12; Mark 3; Luke 6; Matthew 5-7; Luke 7; Matthew 11; Matthew 13; Mark 4; Luke 8; Mark 5;
 Matthew 9-10; Mark 6; Matthew 14; Luke 9; John 6; Matthew 15; Mark 7; Matthew 16; Mark 8; Matthew 17; Mark 9; Matthew 18; John 7-10; Luke 10-17; John 11; Luke 18; Matthew 19; Mark 10; Matthew 20; Luke 19; Matthew 21; Mark 11; John 12;
 Matthew 22; Mark 12; Luke 20; Matthew 23; Luke 21; Mark 13; Matthew 24-26; Mark 14; Luke 22; John 13-17; Matthew 27; Mark 15; Luke 23; John 18-19; Matthew 28; Mark 16; Luke 24; John 20-21'''),
('The early church', '''Acts 1-14; James 1-5; Galatians 1-6; Acts 15-17; 1 Thessalonians 1-5; 2 Thessalonians 1-3; Acts 18-19; 1 Corinthians 1-16; 2 Corinthians 1-13; Romans 1-16; Acts 20-28; Colossians 1-4; Ephesians 1-6; Philemon 1; Philippians 1-4;
 1 Timothy 1-6; Titus 1-3; 1 Peter 1-5; Hebrews 1-13; 2 Timothy 1-4; 2 Peter 1-3; Jude 1; 1 John 1-5; 2 John 1; 3 John 1; Revelation 1-22'''),
]
cs, era = [], []
for e, (_, t) in enumerate(ORDER):
    for seg in t.replace('\n', ' ').split(';'):
        b, rng = seg.strip().rsplit(' ', 1)
        for r in rng.split(','):
            a, z = (r.split('-') + [r])[:2] if '-' in r else (r, r)
            for c in range(int(a), int(z)+1): cs.append((b, c)); era.append(e)
allc = {(n, c) for n in NAMES for c in range(1, len(B[NAMES.index(n)]['chapters'])+1)}
from collections import Counter
dup = [k for k, v in Counter(cs).items() if v > 1]
assert not dup and set(cs) == allc and len(cs) == 1189, (dup, sorted(allc-set(cs)), set(cs)-allc)

def split_any(cs, days, win=14):
    w = [words(*x) for x in cs]; n = len(cs); t = sum(w)/days; pre = [0]
    for x in w: pre.append(pre[-1]+x)
    INF = float('inf'); best = [[INF]*(n+1) for _ in range(days+1)]; back = [[0]*(n+1) for _ in range(days+1)]; best[0][0] = 0
    for d in range(1, days+1):
        for j in range(d, n+1):
            for i in range(max(d-1, j-win), j):
                if best[d-1][i] < INF:
                    v = best[d-1][i] + (pre[j]-pre[i]-t)**2
                    if v < best[d][j]: best[d][j] = v; back[d][j] = i
    out, j = [], n
    for d in range(days, 0, -1): i = back[d][j]; out.append((i, j)); j = i
    assert j == 0; return out[::-1]
ONE = {b['name'] for b in B if len(b['chapters']) == 1}
def lab(day):
    runs = []
    for b, c in day:
        if runs and runs[-1][0] == b and runs[-1][2] == c-1: runs[-1][2] = c
        else: runs.append([b, c, c])
    out = []
    for b, a, z in runs:
        r = str(a) if a == z else f'{a} to {z}'
        if out and out[-1][0] == b: out[-1][1].append(r)
        else: out.append([b, [r]])
    def nm(b, rs): return 'Psalm' if b == 'Psalms' and len(rs) == 1 and 'to' not in rs[0] else b
    return '; '.join(b if b in ONE else f'{nm(b, rs)} {", ".join(rs)}' for b, rs in out)
sp = split_any(cs, 365); days = [cs[i:j] for i, j in sp]
M = [max(1, round(sum(words(*x) for x in d)/200)) for d in days]
tw = sum(words(*x) for x in cs); hrs = round(tw/200/60); avg = tw/200/365
start = dt.date(2027, 1, 1); date = lambda k: start + dt.timedelta(k)
dm = lambda d: f'{d.day} {d:%B}'
first = {e: next(k for k, (i, j) in enumerate(sp) if any(era[x] == e for x in range(i, j))) for e in range(len(ORDER))}
ot_end = max(k for k, d in enumerate(days) if any(NAMES.index(b) < 39 for b, _ in d))
nt_start = min(k for k, d in enumerate(days) if any(NAMES.index(b) >= 39 for b, _ in d))
def dayof(b, c): return next(k for k, d in enumerate(days) if (b, c) in d)
tabs = ''
for m in range(1, 13):
    ks = [k for k in range(365) if date(k).month == m]
    tabs += f'### {date(ks[0]):%B} 2027\n\n<table class="left plan"><tr><th></th><th>Day</th><th>Date</th><th>Read</th><th>Minutes</th></tr>\n'
    tabs += ''.join(f'<tr><td><input type="checkbox" aria-label="Day {k+1} done"></td><td>{k+1}</td><td>{date(k).day} {date(k):%b}</td><td>{lab(days[k])}</td><td>{M[k]}</td></tr>\n' for k in ks) + '</table>\n\n'
s = front('chronological-bible-reading-plan', 'Open antique book, hourglass and parchment scroll by a window, for a chronological Bible reading plan',
 'Chronological Bible Reading Plan 2027: 365 Days, Free', 'Chronological plan 2027',
 f'Free chronological Bible reading plan for 2027: all 1,189 chapters in the order events happened, about {round(avg)} minutes a day, with a dated checklist for all 365 days.',
 'Reading plan',
 f'A chronological Bible reading plan puts the Bible in the order events happened, not the order the books are printed. This free plan covers all 1,189 chapters in 365 days, from 1 January to 31 December 2027, at about {round(avg)} minutes a day. Job comes early in Genesis, many Psalms sit beside the life of David, and the four Gospels are read together.',
 [('Is it better to read the Bible chronologically?', 'It is better if you want to follow the story, because you see how the prophets and Psalms fit the history. Reading in printed order is simpler, and it keeps each book together.'),
  ('What is the first book of the Bible in chronological order?', f'Genesis. In this plan you read Genesis 1 to 11 and then Job, which many reading plans place in the time of Abraham, before going back to Genesis 12 on {dm(date(dayof("Genesis",12)))}.'),
  ('When does the New Testament start in this plan?', f'On {dm(date(nt_start))}, day {nt_start+1}. The Old Testament is about three quarters of the Bible, so it fills the first nine months or so.'),
  ('How many minutes a day does it take?', f'About {round(avg)} minutes on average at 200 words a minute, based on the King James Version word count. The longest day is about {max(M)} minutes.'),
  ('Can I start the plan later than 1 January?', 'Yes. Ignore the dates and follow the day numbers from Day 1. You will finish on your 365th day of reading.')],
 'chapter and word counts, reading times and daily split computed')
assert 0.7 < (nt_start/365) < 0.82, nt_start
s += f'''The Bible is a library, not a diary. Kings and Chronicles tell some of the same events, the prophets speak into stories told elsewhere, and the four Gospels overlap. This plan sorts all of it into one timeline, so each reading follows on from the last.

## How does the chronological plan work?

- **365 days, 1,189 chapters.** Every chapter appears once. Nothing is skipped or repeated.
- **Balanced by length.** Days are split by word count, so you may get one long chapter or several short ones.
- **Whole chapters only.** Some plans cut chapters in half to match events more closely. This one keeps them whole, which is easier to follow in any Bible.
- **Minutes are estimates** from the King James Version at 200 words a minute. The full plan is about {hrs} hours of reading.

## What order are the books of the Bible in?

| Part of the story | Starts | Day |
| --- | --- | --- |
''' + ''.join(f'| {n} | {dm(date(first[e]))} | {first[e]+1} |\n' for e, (n, _) in enumerate(ORDER)) + f'''
## Chronological Bible reading plan 2027, day by day

{tabs}## How certain is the order?

Parts of it are clear, and parts are a judgement call. The books of Kings give a firm outline, and many prophets name the king they served under. Other dates are debated. These are the main choices in this plan:

| Book | Where we put it | Why |
| --- | --- | --- |
| Job | After Genesis 11 | It does not mention Israel or Moses, so it is often read with the early stories |
| Psalms | Next to the event in the heading, where there is one | Psalm 51, for example, names David and Bathsheba. Psalms with no setting are spread through David's reign or placed by theme |
| Proverbs 25 to 31 | In Hezekiah's reign | Proverbs 25:1 says Hezekiah's men copied out these proverbs |
| Joel and Obadiah | Joel with the early kings, Obadiah after Jerusalem falls | Neither book gives a date, and scholars disagree |
| Gospels | Side by side, by chapter | The four writers do not always use the same order, so the match is approximate |
| Letters | Around the events in Acts | The order of several letters is debated |

So another chronological plan may differ from this one without either being wrong.

## Tips for finishing a chronological plan

- **Expect repeats in the Gospels.** You will meet the same event two or three times in a week. Look for what each writer adds.
- **Keep going through Leviticus and the early chapters of 1 Chronicles.** Laws and name lists are where many people stop. They pass within days.
- **Write the king's name in the margin.** It helps when you read the prophets.
- **Missed a few days?** Carry on from today's date and fill the gaps at a weekend.

## Related plans

- [Bible in a year, in printed order](/bible-in-a-year-reading-plan/)
- [Books of the Bible in order](/books-of-the-bible-in-order/)
- [New Testament in 90 days](/new-testament-in-90-days/)
- [How long does it take to read the Bible?](/how-long-does-it-take-to-read-the-bible/)
'''
has('copied out', 'Proverbs', 25, 1)
save('chronological-bible-reading-plan', s)
print('days', min(M), max(M), avg, 'NT', date(nt_start), 'OT end', date(ot_end), [ (n, dm(date(first[e]))) for e,(n,_) in enumerate(ORDER)])

# ---------- 2. Valentine's ----------
SN = 'Song of Solomon'
G = [
 ('Bible verses about romantic love', [(SN,8,7),(SN,8,6),(SN,6,3),(SN,2,10),(SN,3,4),(SN,4,7),('Genesis',29,20)]),
 ('What does the Bible say love is?', [('1 Corinthians',13,4,7),('1 Corinthians',13,13),('1 John',4,18),('Romans',13,10),('Proverbs',10,12)]),
 ('Bible verses for a husband or wife', [('Proverbs',18,22),('Proverbs',31,10),('Genesis',2,24),('Ephesians',5,25),('Colossians',3,14),('Ecclesiastes',4,9,10),('Ecclesiastes',4,12)]),
 ("Bible verses about God's love", [('John',3,16),('Jeremiah',31,3),('Romans',5,8),('Romans',8,38,39),('Zephaniah',3,17),('1 John',4,16),('1 John',4,19)]),
 ("Valentine's verses for friends and family", [('John',15,12,13),('Proverbs',17,17),('Ruth',1,16),('1 Peter',4,8),('1 John',4,7),('Philippians',1,3)]),
]
N = sum(len(v) for _, v in G)
b1 = has('Many waters cannot quench love', SN, 8, 7); b2 = has('We love him, because he first loved us', '1 John', 4, 19)
b3 = has('I am my beloved\'s, and my beloved is mine', SN, 6, 3); b4 = has('the greatest of these is charity', '1 Corinthians', 13, 13)
has('Charity suffereth long, and is kind', '1 Corinthians', 13, 4); has('A friend loveth at all times', 'Proverbs', 17, 17)
s = front('bible-verses-for-valentines-day-kjv', "Brown leather book with red roses and cream envelopes, for Bible verses for Valentine's Day in the KJV",
 f"Bible Verses for Valentine's Day: {N} KJV Verses on Love", "Valentine's Day Bible verses",
 f"{N} Bible verses for Valentine's Day from the King James Version, word for word: romantic love, marriage, God's love and friendship, with short lines for cards.",
 'Guides',
 f'Good Bible verses for Valentine\'s Day include Song of Solomon 8:7 ("{b1}"), Song of Solomon 6:3 ("{b3}"), 1 Corinthians 13:4 to 7 and 1 John 4:19 ("{b2}"). This page quotes {N} passages in full from the King James Version, grouped for a partner, a husband or wife, friends and family.',
 [('What is the most romantic verse in the Bible?', f'Many people choose Song of Solomon 8:7, "{b1}, neither can the floods drown it." Song of Solomon is a book of love poetry, so most of the romantic verses come from there.'),
  ('Why does the KJV say charity instead of love?', f'In 1 Corinthians 13 the King James translators used "charity" for the Greek word agape, so the chapter ends "{b4}." Most modern Bibles say "love". The meaning is unselfish love, not giving to a good cause.'),
  ("Is Valentine's Day in the Bible?", "No. The Bible does not mention it. The day takes its name from Saint Valentine, who is a figure of later church tradition."),
  ("What is a short Bible verse for a Valentine's card?", f'"{b3}" (Song of Solomon 6:3) suits a partner. For a friend, use "A friend loveth at all times" (Proverbs 17:17).'),
  ("When is Valentine's Day 2027?", "Sunday 14 February 2027, so many people will be in church that morning.")],
 'verse text')
has('neither can the floods drown it', SN, 8, 7)
s += f'''These verses are quoted word for word from the King James Version (KJV). They are sorted by who you are writing to, because a line for your wife is not the one you want for your aunt.

'''
for h, vs in G: s += f'## {h}\n\n' + '\n'.join(q(*v) for v in vs) + '\n'
cards = [('I am my beloved\'s, and my beloved is mine', SN, 6, 3, 'Partner'), ('Many waters cannot quench love', SN, 8, 7, 'Partner'), ('I have loved thee with an everlasting love', 'Jeremiah', 31, 3, 'Anyone, about God\'s love'),
 ('A friend loveth at all times', 'Proverbs', 17, 17, 'Friend'), ('I thank my God upon every remembrance of you', 'Philippians', 1, 3, 'Friend or family far away'), ('Two are better than one', 'Ecclesiastes', 4, 9, 'Husband or wife'), ('perfect love casteth out fear', '1 John', 4, 18, 'Someone having a hard year')]
s += "## Short Bible lines for a Valentine's card\n\n| Line | Reference | Good for |\n| --- | --- | --- |\n" + ''.join(f'| {has(t,b,c,v)} | {b} {c}:{v} | {w} |\n' for t, b, c, v, w in cards)
s += f'''
## How do I use a Bible verse in a Valentine's message?

- **Pick one verse, not five.** A single line is easier to remember.
- **Add your own sentence.** Say why you chose it: "This made me think of the year we moved house."
- **Include the reference.** It lets them look up the rest, and "KJV" explains the older wording.
- **Check the context.** Ruth 1:16 is often read at weddings, but Ruth is speaking to her mother-in-law, Naomi. It is lovely for family too.

## What should couples read together on Valentine's Day?

| Reading | What it is | Minutes |
| --- | --- | --- |
''' + ''.join(f'| {b} {c} | {t} | {mins(b, c)} |\n' for b, c, t in [(SN,2,'A spring love poem between a couple'),('1 Corinthians',13,'What love does and does not do'),('Ruth',1,'Loyalty in a hard time'),('1 John',4,"How God's love leads to ours")]) + '''
Minutes are for the whole chapter at 200 words a minute.

## Related pages

- [Bible verses about hope (KJV)](/bible-verses-about-hope-kjv/)
- [Bible verses about peace (KJV)](/bible-verses-about-peace-kjv/)
- [Lent reading plan 2027](/lent-reading-plan-2027/), which starts four days earlier on 10 February
'''
save('bible-verses-for-valentines-day-kjv', s)

# ---------- 3. Easter ----------
E = [('2027-03-21','Palm Sunday',[('Luke',19)],'Jesus rides into Jerusalem'),
 ('2027-03-22','Monday of Holy Week',[('Mark',11)],'He clears the temple'),
 ('2027-03-23','Tuesday of Holy Week',[('Matthew',22)],'Questions, and the greatest commandment'),
 ('2027-03-24','Wednesday of Holy Week',[('Matthew',26)],'The anointing, the plot and the last night'),
 ('2027-03-25','Maundy Thursday',[('John',13),('Luke',22)],'Foot washing, the Last Supper and the arrest'),
 ('2027-03-26','Good Friday',[('Mark',15),('Psalms',22)],'The crucifixion, and the Psalm Jesus quotes'),
 ('2027-03-27','Holy Saturday',[('Matthew',27)],'The burial and the guarded tomb'),
 ('2027-03-28','Easter Sunday',[('Matthew',28),('Luke',24)],'The empty tomb and the road to Emmaus'),
 ('2027-03-29','Easter Monday',[('John',20)],'Mary Magdalene and Thomas'),
 ('2027-03-30','Easter Tuesday',[('John',21)],'Breakfast on the shore'),
 ('2027-03-31','Easter Wednesday',[('1 Corinthians',15)],'What the resurrection means'),
 ('2027-04-01','Easter Thursday',[('Acts',1)],'The ascension'),
 ('2027-04-02','Easter Friday',[('Acts',2)],'Peter preaches the resurrection'),
 ('2027-04-03','Easter Saturday',[('Romans',6)],'New life'),
 ('2027-04-04','Sunday after Easter',[('Revelation',1)],'The risen Christ')]
em = [max(1, round(sum(words(*x) for x in r)/200)) for _, _, r, _ in E]; nc = sum(len(r) for _, _, r, _ in E)
assert dt.date(2027,3,28).weekday() == 6 and [dt.date.fromisoformat(d) for d, *_ in E] == [dt.date(2027,3,21)+dt.timedelta(i) for i in range(15)]
e1 = has('He is not here: for he is risen, as he said', 'Matthew', 28, 6)
s = front('easter-bible-reading-plan-2027', 'Wooden cross on a hill at sunrise with white lilies, for an Easter Bible reading plan 2027',
 'Easter Bible Reading Plan 2027: 15 Days of Readings', 'Easter reading plan 2027',
 f'A free Easter 2027 Bible reading plan from Palm Sunday, 21 March, to 4 April: {min(em)} to {max(em)} minutes a day through Holy Week, Good Friday, Easter Sunday and after.',
 'Reading plan',
 f'This Easter Bible reading plan runs for 15 days, from Palm Sunday, 21 March 2027, to Sunday 4 April. Read Luke 19 on Palm Sunday, John 13 and Luke 22 on Maundy Thursday, Mark 15 and Psalm 22 on Good Friday, then Matthew 28 and Luke 24 on Easter Sunday, 28 March. Days take {min(em)} to {max(em)} minutes.',
 [('What should I read in the Bible on Easter Sunday?', f'Matthew 28 and Luke 24 tell the resurrection story. If you only have time for one, Matthew 28 takes about {mins("Matthew",28)} minutes.'),
  ('What Bible chapter should I read on Good Friday?', 'Mark 15 covers the trial, crucifixion and burial in one chapter. Psalm 22 goes with it, because Jesus quotes its first line from the cross.'),
  ('When is Holy Week in 2027?', 'From Palm Sunday, 21 March, to Holy Saturday, 27 March. Easter Sunday is 28 March 2027.'),
  ('Can I use this plan for Orthodox Easter?', 'Yes. Orthodox Easter is 2 May 2027, so start on Sunday 25 April and follow the day names instead of the dates.'),
  ('Which Gospels tell the Easter story?', 'All four: Matthew 26 to 28, Mark 14 to 16, Luke 22 to 24 and John 18 to 21. This plan uses chapters from each one.')],
 'reading times computed and quotes')
s = s.replace(f'date: {D}\n', '''  - title: "Catholic Bishops' Conference of England and Wales, Liturgy Office: Calendar notes 2027"
    url: "https://www.liturgyoffice.org.uk/Calendar/2027/Ordo-2027.pdf"
''' + f'date: {D}\n', 1)
has('My God, my God, why hast thou forsaken me?', 'Psalms', 22, 1); has('My God, my God, why hast thou forsaken me?', 'Mark', 15, 34)
short = [('Matthew',26),('Mark',15),('Luke',24)]
s += f'''Easter is early in 2027, on 28 March. This plan starts a week before and carries on for a week after, so the story does not stop at the empty tomb. It has {nc} chapters over 15 days and takes about {sum(em)/60:.1f} hours in total.

## Easter reading plan 2027, day by day

<table class="left plan"><tr><th></th><th>Date</th><th>Day</th><th>Read</th><th>What happens</th><th>Minutes</th></tr>
''' + ''.join(f'<tr><td><input type="checkbox" aria-label="{d} done"></td><td>{dt.date.fromisoformat(d).day} {dt.date.fromisoformat(d):%b}</td><td>{n}</td><td>{lab(r)}</td><td>{t}</td><td>{m}</td></tr>\n' for (d, n, r, t), m in zip(E, em)) + f'''</table>

Minutes are estimates from the King James Version at 200 words a minute. The readings come from all four Gospels, so some events appear more than once, and one chapter can cover more than one day of Holy Week. The readings are matched to the main event of each day.

## What are the key Easter verses?

''' + '\n'.join(q(*v) for v in [('Luke',19,38),('John',13,34),('Mark',15,34),('Psalms',22,1),('Matthew',28,5,6),('Luke',24,6),('John',20,29),('1 Corinthians',15,55),('Romans',6,4)]) + f'''
## What if I only have one or three days?

| Time you have | Read | Minutes |
| --- | --- | --- |
| Easter Sunday only | Matthew 28 | {mins('Matthew',28)} |
| Good Friday and Easter Sunday | Mark 15, then Luke 24 | {mins('Mark',15)} and {mins('Luke',24)} |
| Thursday to Sunday | Matthew 26, Mark 15, Luke 24 | {', '.join(str(mins(*x)) for x in short[:2])} and {mins(*short[2])} |

With the last option, leave Holy Saturday free. It is a quiet day in the story too.

## How can I read this plan with children?

- **Choose one scene.** The colt in Luke 19, the foot washing in John 13 and the breakfast in John 21 all work well.
- **Read it aloud.** A few verses is enough.
- **Ask one question.** "Who in this story was surprised?" gets better answers than "What did you learn?"
- **Be gentle on Good Friday.** Mark 15 is violent in places, so pick your verses in advance.

## Should I do Lent first?

If you would like a longer run-up, our [Lent reading plan 2027](/lent-reading-plan-2027/) starts on Ash Wednesday, 10 February, and ends on Easter Sunday. You can do that one and then use days 9 to 15 here for the week after. For bank holiday and church dates, see [Easter 2027 dates](https://schoolholidays.click/easter-2027-dates/).

## Related plans

- [Gospels in 30 days](/gospels-in-30-days/)
- [Gospel of John in 21 days](/gospel-of-john-reading-plan/)
- [Book of Acts in 28 days](/book-of-acts-reading-plan/)
'''
save('easter-bible-reading-plan-2027', s); print('easter', em, sum(em))
