# Writes the 19 Dec 2026 biblereadingplan pages (Isaiah in 33 days, healing verses, Old Testament in a year 2027).
# Verse text, counts and minutes are computed from the public-domain KJV JSON
# (github.com/thiagobodruk/bible, en_kjv.json). Quotes and claims are asserted against it.
# usage: python3 seed/bible_dec19.py /path/en_kjv.json
import os, sys, datetime
H = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(H, 'bible_dec07.py')).read().split("if __name__")[0])
src15 = open(os.path.join(H, 'bible_dec15.py')).read()
exec('def q(' + src15.split('def q(')[1].split('# ---------- 1.')[0])
D = '2026-12-19'
OUT = os.path.join(H, '..', 'sites/biblereadingplan/content/')
COPY = ('Can I print this plan for a small group?', 'Yes. The plan is free to print, and the King James Version quotes are public domain in the United States. In the UK the Crown holds rights in the KJV, so check before printing a large run there.')
def put(slug, s):
    assert '\u2014' not in s and '\u2013' not in s, slug
    open(OUT + slug + '.md', 'w').write(s); print('wrote', slug, len(s.split()), 'words')
def m(w): return max(1, round(w/200))

# ---------- 1. Isaiah in 33 days ----------
I = stats('Isaiah')
assert I['chapters'] == 66
days = [(2*d+1, 2*d+2) for d in range(33)]
dw = [words('Isaiah', a) + words('Isaiah', b) for a, b in days]
lo, hi = min(m(w) for w in dw), max(m(w) for w in dw)
rows = ''.join(f'<tr><td><input type="checkbox" aria-label="Day {i+1} done"></td><td>Day {i+1}</td><td>Isaiah {a} to {b}</td>'
               f'<td>{len(ch("Isaiah", a)) + len(ch("Isaiah", b))}</td><td>{m(dw[i])}</td></tr>\n' for i, (a, b) in enumerate(days))
tab = '<table class="left plan"><tr><th></th><th>Day</th><th>Read</th><th>Verses</th><th>Minutes</th></tr>\n' + rows + '</table>'
has('a virgin shall conceive', 'Isaiah', 7, 14); has('Wonderful, Counsellor', 'Isaiah', 9, 6)
has('Here am I; send me', 'Isaiah', 6, 8); has('they shall mount up with wings as eagles', 'Isaiah', 40, 31)
has('wounded for our transgressions', 'Isaiah', 53, 5); has('Comfort ye', 'Isaiah', 40, 1)
has('new heavens and a new earth', 'Isaiah', 65, 17); has('Cyrus', 'Isaiah', 45, 1)
has('Hezekiah', 'Isaiah', 36, 1); has('Hezekiah', 'Isaiah', 39, 1); has('Babylon', 'Isaiah', 39, 1); has('Immanuel', 'Isaiah', 7, 14)
s = front('isaiah-reading-plan', 'Open old Bible on a stone windowsill beside an olive branch, for the Isaiah reading plan',
 'Isaiah Reading Plan: Read Isaiah in 33 Days', 'Isaiah in 33 days',
 f'Read the book of Isaiah in 33 days, two chapters a day, about {lo} to {hi} minutes each. Free checklist, the three main sections and key KJV verses to look for.',
 'Reading plan',
 f'Isaiah has 66 chapters, so reading two chapters a day takes 33 days. In the King James Version that is {I["verses"]:,} verses and about {I["words"]:,} words, roughly {I["total"]} minutes in total, so most days take {lo} to {hi} minutes at 200 words a minute. The checklist below gives each day\'s chapters, verses and time.',
 [('How long does it take to read the book of Isaiah?', f'About {I["total"]} minutes in the King James Version at 200 words a minute, or a little over {I["total"]//60} hours. Spread over 33 days, that is about {round(I["total"]/33)} minutes a day.'),
  ('How many chapters are in Isaiah?', f'66 chapters and {I["verses"]:,} verses in the KJV. It is one of the longest books of the Bible.'),
  ('Where does Isaiah talk about the suffering servant?', 'The best-known passage runs from Isaiah 52:13 to the end of chapter 53. In this plan you read it on Days 26 and 27.'),
  ('Is Isaiah hard to read for beginners?', 'Some chapters about ancient nations are hard going. Read for the big promises, keep moving, and come back to the difficult parts later. Isaiah 40 is a good place to see the book\'s heart.'),
  COPY], 'chapter, verse and word counts and quotes')
s += f'''Isaiah is the longest of the prophets and one of the most quoted books in the New Testament. Two chapters a day takes you through it in just under five weeks.

## How does the 33-day plan work?

Read two chapters each day, in order, and tick the day off. Verse counts and minutes come from the King James Version at 200 words a minute. If you miss a day, pick up where you stopped.

| Days | Chapters | What it covers |
| --- | --- | --- |
| Days 1 to 18 | Isaiah 1 to 36 | Judgment and hope for Judah, the call of Isaiah, the child called Immanuel, messages to the nations, and the Assyrian threat to Jerusalem |
| Days 19 to 20 | Isaiah 37 to 39 (and 40) | King Hezekiah, his illness and the visit from Babylon |
| Days 20 to 33 | Isaiah 40 to 66 | "Comfort ye my people", the servant of the LORD, Cyrus, and the new heavens and new earth |

## What do I read each day?

{tab}

## Key verses to notice in Isaiah

{q('Isaiah', 6, 8)}
{q('Isaiah', 9, 6)}
{q('Isaiah', 40, 31)}
{q('Isaiah', 53, 5)}
{q('Isaiah', 65, 17)}
## Tips for reading Isaiah in 33 days

- **Watch the turn at chapter 40.** The first half is heavy with warning. From "Comfort ye, comfort ye my people" in 40:1, the tone shifts to rescue and return.
- **Chapters 36 to 39 are history.** They tell the story of King Hezekiah and read like 2 Kings, which makes a welcome change of pace.
- **Do not get stuck on the nations.** Chapters 13 to 23 are messages to Babylon, Moab, Egypt and others. Read them steadily rather than trying to place every name.
- **Read Isaiah 52:13 to 53:12 in one sitting** on Day 27, even though the plan splits it across two days.

## Related plans

- [Psalms in 30 days](/psalms-in-30-days/)
- [Advent reading plan](/advent-reading-plan/)
- [Christmas Bible verses (KJV)](/christmas-bible-verses-kjv/)
- [Bible in a year reading plan](/bible-in-a-year-reading-plan/)
'''
s = s.replace('Days 26 and 27', 'Days 26 and 27')
assert days[25] == (51, 52) and days[26] == (53, 54)
put('isaiah-reading-plan', s)

# ---------- 2. Healing verses ----------
V = [
 ('Which Bible verses ask God for healing?', [('Jeremiah', 17, 14, None, 'Heal me, O LORD'), ('Psalms', 6, 2, None, 'heal me'), ('Psalms', 30, 2, None, 'thou hast healed me'), ('Psalms', 41, 4, None, 'heal my soul')]),
 ('Which verses say God is the one who heals?', [('Exodus', 15, 26, None, 'I am the LORD that healeth thee'), ('Psalms', 103, 2, 3, 'who healeth all thy diseases'), ('Jeremiah', 30, 17, None, 'I will heal thee of thy wounds'), ('Psalms', 107, 20, None, 'healed them'), ('2 Kings', 20, 5, None, 'I will heal thee'), ('Malachi', 4, 2, None, 'healing in his wings')]),
 ('What does the Bible say about healing a broken heart?', [('Psalms', 147, 3, None, 'He healeth the broken in heart'), ('Psalms', 34, 18, None, 'broken heart'), ('Isaiah', 61, 1, None, 'to bind up the brokenhearted'), ('Matthew', 11, 28, None, 'I will give you rest'), ('Revelation', 21, 4, None, 'neither shall there be any more pain')]),
 ('Which verses link healing to Jesus?', [('Isaiah', 53, 5, None, 'with his stripes we are healed'), ('1 Peter', 2, 24, None, 'by whose stripes ye were healed'), ('Matthew', 4, 23, None, 'healing all manner of sickness'), ('Matthew', 8, 17, None, 'bare our sicknesses'), ('Mark', 5, 34, None, 'thy faith hath made thee whole'), ('Luke', 4, 18, None, 'heal the brokenhearted')]),
 ('What does the Bible say about praying for the sick?', [('James', 5, 14, 15, 'the prayer of faith shall save the sick'), ('James', 5, 16, None, 'that ye may be healed'), ('3 John', 1, 2, None, 'be in health'), ('Psalms', 41, 3, None, 'bed of languishing')]),
 ('Short healing verses for a card', [('Proverbs', 17, 22, None, 'A merry heart doeth good like a medicine'), ('Proverbs', 4, 20, 22, 'health to all their flesh'), ('Isaiah', 41, 10, None, 'Fear thou not; for I am with thee'), ('2 Corinthians', 12, 9, None, 'My grace is sufficient for thee')]),
]
n = sum(len(x[1]) for x in V)
body = ''
for h, vs in V:
    body += f'## {h}\n\n'
    for b, c, v, v2, t in vs:
        assert t in ' '.join(verse(b, c, i) for i in range(v, (v2 or v)+1)), (t, b, c, v)
        body += q(b, c, v, v2) + '\n'
a1 = has('Heal me, O LORD, and I shall be healed', 'Jeremiah', 17, 14)
a2 = has('He healeth the broken in heart, and bindeth up their wounds', 'Psalms', 147, 3)
a3 = has('with his stripes we are healed', 'Isaiah', 53, 5)
a4 = has('the prayer of faith shall save the sick', 'James', 5, 15)
s = front('bible-verses-about-healing-kjv', 'Closed leather Bible on a bedside table beside a glass of water in morning light, for Bible verses about healing in the KJV',
 f'Bible Verses About Healing (KJV): {n} Verses to Pray', 'Bible verses about healing',
 f'{n} Bible verses about healing from the King James Version, word for word: Jeremiah 17:14, Psalm 147:3, Isaiah 53:5, James 5:15 and more, for the sick and hurting.',
 'Guides',
 f'Well-known Bible verses about healing in the King James Version include Jeremiah 17:14 ("{a1}"), Psalm 147:3 ("{a2}"), Isaiah 53:5 ("{a3}") and James 5:15 ("{a4}"). This page quotes {n} KJV passages in full, grouped by need.',
 [('What is the best Bible verse for healing?', f'Jeremiah 17:14 is a short prayer many people use: "{a1}; save me, and I shall be saved: for thou art my praise."'),
  ('Where does the Bible say "by his stripes we are healed"?', 'Isaiah 53:5 says "with his stripes we are healed", and 1 Peter 2:24 repeats the thought: "by whose stripes ye were healed." Peter applies Isaiah\'s words to Jesus.'),
  ('Is there a Bible verse for emotional healing?', f'Psalm 147:3 speaks to grief and heartbreak: "{a2}." Psalm 34:18 says the LORD is nigh unto them that are of a broken heart.'),
  ('What verse should I write in a get well card?', '3 John 1:2 is a warm, short wish for health, and Proverbs 17:22 adds a gentle smile: "A merry heart doeth good like a medicine." Add the reference and "KJV".'),
  ('Can I copy these verses?', 'Yes. We quote the King James Version, which is in the public domain in the United States. Add the reference and "KJV".')],
 'verse text')
s += f'''Every verse below is quoted word for word from the King James Version (KJV). They are grouped by need: a prayer for healing, the promise that God heals, comfort for a broken heart, the healing ministry of Jesus, and praying for someone who is ill. Reading Scripture can bring comfort, but it is not a substitute for medical care, so please keep seeing your doctor too.

{body}## How to use these verses

- **Pray one verse a day.** Start with Jeremiah 17:14 and make it your own prayer.
- **Send one to a friend who is ill.** A single verse in a card or message often means more than a long note. Our sister site has [get well soon messages](https://sendwishes.click/get-well-soon-messages/) you can pair with it.
- **Read the stories behind them.** Mark 5 (the woman who touched Jesus' garment) and 2 Kings 20 (King Hezekiah) show healing in real lives.

## Related verse lists

- [Bible verses about strength (KJV)](/bible-verses-about-strength-kjv/)
- [Bible verses for anxiety (KJV)](/bible-verses-for-anxiety-kjv/)
- [Bible verses about hope (KJV)](/bible-verses-about-hope-kjv/)
- [Bible verses about peace (KJV)](/bible-verses-about-peace-kjv/)
'''
has('woman', 'Mark', 5, 25); has('Hezekiah', '2 Kings', 20, 1)
has('nigh unto them that are of a broken heart', 'Psalms', 34, 18)
put('bible-verses-about-healing-kjv', s)

# ---------- 3. Old Testament in a year 2027 ----------
OT = NAMES[:NAMES.index('Malachi')+1]
assert len(OT) == 39
chs = [(b, c, words(b, c)) for b in OT for c in range(1, len(B[NAMES.index(b)]['chapters'])+1)]
assert len(chs) == 929
tot = sum(w for _, _, w in chs)
cum, acc = [], 0
for x in chs: acc += x[2]; cum.append(acc)
ends, start = [], 0
for d in range(1, 366):
    if d == 365: e = len(chs)-1
    else:
        tgt = tot*d/365; e = start
        while e+1 < len(chs) and abs(cum[e+1]-tgt) < abs(cum[e]-tgt): e += 1
        e = min(e, len(chs)-(365-d)-1)
    ends.append((start, e)); start = e+1
assert start == len(chs)
def lab(a, e):
    parts, i = [], a
    while i <= e:
        b = chs[i][0]; j = i
        while j+1 <= e and chs[j+1][0] == b: j += 1
        nm = 'Psalms' if b == 'Psalms' and j > i else ('Psalm' if b == 'Psalms' else b)
        one = len(B[NAMES.index(b)]['chapters']) == 1
        parts.append(nm if one else (f'{nm} {chs[i][1]}' if j == i else f'{nm} {chs[i][1]} to {chs[j][1]}')); i = j+1
    return '; '.join(parts)
D0 = datetime.date(2027, 1, 1)
mins_day = [m(sum(chs[k][2] for k in range(a, e+1))) for a, e in ends]
avg = tot/200/365
months = ''
over = '| Month | Days | From | To |\n| --- | --- | --- | --- |\n'
for mo in range(1, 13):
    idx = [i for i in range(365) if (D0+datetime.timedelta(i)).month == mo]
    over += f'| {datetime.date(2027, mo, 1):%B} | Days {idx[0]+1} to {idx[-1]+1} | {lab(*ends[idx[0]]).split("; ")[0]} | {lab(*ends[idx[-1]]).split("; ")[-1]} |\n'
    months += f'### {datetime.date(2027, mo, 1):%B} 2027\n\n<table class="left plan"><tr><th></th><th>Day</th><th>Date</th><th>Read</th><th>Minutes</th></tr>\n'
    for i in idx:
        dt = D0+datetime.timedelta(i)
        months += f'<tr><td><input type="checkbox" aria-label="Day {i+1} done"></td><td>{i+1}</td><td>{dt:%a} {dt.day} {dt:%b}</td><td>{lab(*ends[i])}</td><td>{mins_day[i]}</td></tr>\n'
    months += '</table>\n\n'
def dayof(b, c): return next(i for i, (a, e) in enumerate(ends) if any(chs[k][0] == b and chs[k][1] == c for k in range(a, e+1)))
dpsa, dmal = dayof('Psalms', 1), dayof('Malachi', 1)
def dm(i): d = D0+datetime.timedelta(i); return f'{d:%A} {d.day} {d:%B}'
p119 = dayof('Psalms', 119)
s = front('old-testament-in-a-year', 'Open Bible with a pencil and a cup of tea on a wooden table, for the Old Testament in a year reading plan',
 'Old Testament in a Year: 2027 Daily Reading Plan', 'Old Testament in a year',
 f'Read the Old Testament in a year: all 929 chapters, Genesis to Malachi, in 365 days of about {round(avg)} minutes each. Free dated 2027 checklist, month by month.',
 'Reading plan',
 f'The Old Testament has 39 books and 929 chapters. Reading it in a year means about 2.5 chapters a day, or roughly {round(avg)} minutes at 200 words a minute in the King James Version. This plan balances each day by length, so long chapters get a day to themselves and short Psalms are grouped, from 1 January to 31 December 2027.',
 [('How many chapters a day to read the Old Testament in a year?', 'About 2.5. There are 929 chapters, and 929 divided by 365 is 2.55. This plan varies the number by length, so the reading time stays even.'),
  ('How long does it take to read the Old Testament?', f'About {round(tot/200/60)} hours in the King James Version at 200 words a minute, which is roughly {round(avg)} minutes a day over a year.'),
  ('When do I reach the Psalms in this plan?', f'On Day {dpsa+1}, {dm(dpsa)} 2027. Psalm 119, the longest chapter in the Bible, has Day {p119+1} to itself.'),
  ('Can I start on a different date?', 'Yes. Follow the day numbers instead of the dates. If you start late, you can also read two days at once at the weekend to catch up.'),
  COPY], 'chapter and word counts')
s += f'''This plan takes you through the whole Old Testament in the order it is printed, Genesis to Malachi, in one year. Each day is balanced by word count rather than by a fixed number of chapters, so no day is much longer than another.

## How does the plan work?

Read the passage for each date and tick it off. Minutes come from the King James Version at 200 words a minute. You finish Malachi on Day {dmal+1}, {dm(dmal)} 2027. If you miss a day, carry on with the next reading rather than skipping ahead.

## The plan at a glance

{over}
## Daily checklist for 2027

{months}## Tips for reading the Old Testament in a year

- **Expect slow stretches.** Leviticus, Numbers and the long lists in 1 Chronicles are where most people stop. Keep going: Joshua and Judges, and later the Psalms, move quickly.
- **Pair it with the New Testament if you like.** Our [New Testament in 90 days](/new-testament-in-90-days/) plan can run alongside for the first three months.
- **Read the history and the prophets together.** When you reach Isaiah and Jeremiah, glance back at 2 Kings to see who was on the throne.
- **Want the whole Bible instead?** Use the [Bible in a year reading plan](/bible-in-a-year-reading-plan/) or the [chronological Bible reading plan](/chronological-bible-reading-plan/).
'''
put('old-testament-in-a-year', s)
