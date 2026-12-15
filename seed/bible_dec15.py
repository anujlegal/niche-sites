# Writes the 15 Dec 2026 biblereadingplan pages (strength verses, Paul's letters in 30 days, Genesis in 30 days).
# Verse text, counts, minutes and the day splits are computed from the public-domain KJV JSON
# (github.com/thiagobodruk/bible, en_kjv.json). Quotes in front matter are asserted against it.
# usage: python3 seed/bible_dec15.py /path/en_kjv.json
import os, sys
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bible_dec07.py')).read().split("if __name__")[0])
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sites/biblereadingplan/content/')
D = '2026-12-15'
PAUL = ['Romans','1 Corinthians','2 Corinthians','Galatians','Ephesians','Philippians','Colossians','1 Thessalonians',
        '2 Thessalonians','1 Timothy','2 Timothy','Titus','Philemon']

def split(books, days):
    """Contiguous split of chapters into days, minimising squared distance from the mean word count."""
    cs = [(b, c) for b in books for c in range(1, len(B[NAMES.index(b)]['chapters'])+1)]
    w = [words(*x) for x in cs]; n = len(cs); t = sum(w)/days
    pre = [0]
    for x in w: pre.append(pre[-1]+x)
    INF = float('inf'); best = [[INF]*(n+1) for _ in range(days+1)]; back = [[0]*(n+1) for _ in range(days+1)]
    best[0][0] = 0
    for d in range(1, days+1):
        for j in range(d, n+1):
            for i in range(d-1, j):
                if best[d-1][i] < INF:
                    v = best[d-1][i] + (pre[j]-pre[i]-t)**2
                    if v < best[d][j]: best[d][j] = v; back[d][j] = i
    out = []; j = n
    for d in range(days, 0, -1):
        i = back[d][j]; out.append(cs[i:j]); j = i
    return out[::-1]

def label(day):
    parts = []
    for b in dict.fromkeys(b for b, _ in day):
        c = [x for y, x in day if y == b]
        one = len(B[NAMES.index(b)]['chapters']) == 1
        parts.append(b if one else f'{b} {c[0]}' + (f' to {c[-1]}' if len(c) > 1 else ''))
    return '; '.join(parts)

def table(sp):
    t = '<table class="left plan"><tr><th></th><th>Day</th><th>Read</th><th>Verses</th><th>Minutes</th></tr>\n'
    for k, day in enumerate(sp, 1):
        vs = sum(len(ch(*x)) for x in day); m = max(1, round(sum(words(*x) for x in day)/200))
        t += (f'<tr><td><input type="checkbox" aria-label="Day {k} done"></td><td>Day {k}</td>'
              f'<td>{label(day)}</td><td>{vs}</td><td>{m}</td></tr>\n')
    return t + '</table>'

def daymins(sp): return [max(1, round(sum(words(*x) for x in d)/200)) for d in sp]
def q(b, c, v, v2=None, name=None):
    v2 = v2 or v
    ref = f'{name or ("Psalm" if b == "Psalms" else b)} {c}:{v}' + (f' to {v2}' if v2 != v else '')
    return f'**{ref}** (KJV)\n\n> ' + ' '.join(verse(b, c, i) for i in range(v, v2+1)) + '\n'
def has(text, b, c, v):
    assert text in verse(b, c, v), (text, b, c, v, verse(b, c, v)); return text
def front(slug, alt, title, lt, desc, cat, ans, faq, src):
    assert 120 <= len(desc) <= 175, (slug, len(desc)); e = lambda s: s.replace('"', '\\"')
    print(slug, 'title', len(title), 'desc', len(desc), 'answer words', len(ans.split()))
    return (f'---\nimage: "/images/{slug}.webp"\nimageAlt: "{alt}"\nimageW: 1200\nimageH: 675\ntitle: "{title}"\nlistTitle: "{lt}"\n'
            f'description: "{e(desc)}"\ncategory: {cat}\nanswer: "{e(ans)}"\nfaq:\n'
            + ''.join(f'  - q: "{e(a)}"\n    a: "{e(b)}"\n' for a, b in faq)
            + f'sources:\n  - title: "King James Version (1769 text), public domain; {src} from en_kjv.json"\n'
              f'    url: "https://github.com/thiagobodruk/bible"\ndate: {D}\n---\n\n')
def save(slug, s):
    assert '—' not in s and '–' not in s, slug
    open(OUT + slug + '.md', 'w').write(s)

# ---------- 1. strength ----------
G = [
 ('Which Bible verses say God is my strength?', [('Psalms',28,7),('Psalms',46,1),('Psalms',18,2),('Psalms',73,26),('Psalms',27,1),
   ('Psalms',118,14),('Exodus',15,2),('Isaiah',12,2),('Habakkuk',3,19),('2 Samuel',22,33),('Nehemiah',8,10)]),
 ('Which verses help when you are tired or weak?', [('Isaiah',40,28,31),('2 Corinthians',12,9,10),('Matthew',11,28,30),('2 Corinthians',4,16),
   ('Psalms',119,28),('Psalms',138,3),('Galatians',6,9)]),
 ('Which verses are about strength and courage?', [('Joshua',1,9),('Deuteronomy',31,6),('Isaiah',41,10),('Psalms',27,14),('Psalms',31,24),
   ('1 Corinthians',16,13),('2 Timothy',1,7)]),
 ('What does the New Testament say about strength in Christ?', [('Philippians',4,13),('Ephesians',3,16),('Ephesians',6,10,11),('Colossians',1,11),
   ('2 Timothy',4,17),('1 Peter',5,10)]),
 ('Short Bible verses about strength for cards and texts', [('Psalms',29,11),('Proverbs',18,10),('1 Chronicles',16,11),('Zechariah',4,6),('Psalms',105,4)]),
]
N = sum(len(v) for _, v in G)
a1 = has('I can do all things through Christ which strengtheneth me', 'Philippians', 4, 13)
a2 = has('they that wait upon the LORD shall renew their strength', 'Isaiah', 40, 31)
a3 = has('God is our refuge and strength', 'Psalms', 46, 1)
a4 = has('My grace is sufficient for thee: for my strength is made perfect in weakness', '2 Corinthians', 12, 9)
a5 = has('the joy of the LORD is your strength', 'Nehemiah', 8, 10)
a6 = has('Be strong and of a good courage', 'Joshua', 1, 9)
s = front('bible-verses-about-strength-kjv', 'Closed leather Bible on a mountain rock at sunrise, for Bible verses about strength in the KJV',
 f'Bible Verses About Strength (KJV): {N} Verses for Hard Days', 'Bible verses about strength',
 f'{N} Bible verses about strength from the King James Version, word for word: Philippians 4:13, Isaiah 40:31, Psalm 46:1 and more, grouped for hard days.',
 'Guides',
 f'The best-known Bible verses about strength in the King James Version are Philippians 4:13 ("{a1}"), Isaiah 40:31 ("{a2}"), Psalm 46:1 ("{a3}") and 2 Corinthians 12:9 ("my strength is made perfect in weakness"). This page quotes {N} KJV passages in full, grouped by theme.',
 [('What is the most famous Bible verse about strength?', f'Philippians 4:13 is probably the most quoted: "{a1}." Paul wrote it while talking about being content whether he had plenty or little.'),
  ('What does Isaiah 40:31 mean by renewing strength?', 'The verses before it say that even young people grow tired, but God does not. Strength is described as something received by waiting on the LORD, not only by effort.'),
  ('Where does the Bible say the joy of the LORD is your strength?', f'Nehemiah 8:10. Nehemiah says it to people who were weeping after hearing the law read aloud: "{a5}."'),
  ('What is a good verse for someone who is ill or grieving?', 'Psalm 73:26 and 2 Corinthians 12:9 both speak honestly about weakness. Psalm 46:1 is short enough to write in a card.'),
  ('Can I copy these verses for cards or a church bulletin?', 'Yes. We quote the King James Version, which is in the public domain in the United States. Add the reference and "KJV".')],
 'verse text')
s += ('Every verse below is quoted word for word from the King James Version (KJV). They are grouped by what you might need today: a reminder that God is strong, help when you are worn out, courage for something difficult, or a short line for a card.\n\n')
for h, vs in G:
    s += f'## {h}\n\n' + '\n'.join(q(*v) for v in vs) + '\n'
s += f'''## Which strength verse should I choose?

| If you are facing | Try |
| --- | --- |
| Tiredness or burnout | Isaiah 40:28 to 31, Matthew 11:28 to 30 |
| Illness or weakness | 2 Corinthians 12:9 to 10, Psalm 73:26 |
| Fear about the future | Joshua 1:9, Isaiah 41:10 |
| An exam, interview or new job | Philippians 4:13, 2 Timothy 1:7 |
| A long wait | Psalm 27:14, Galatians 6:9 |

## How can I use these verses?

- **Pick one for the week.** Write it on a card and read it each morning. Psalm 46:1 is an easy one to start with.
- **Read the whole chapter.** Isaiah 40 and Psalm 46 both say more when you read them from the start.
- **Turn it into a prayer.** Psalm 119:28 and Psalm 138:3 are already written as words to God.
- **Share it.** If you are sending a verse to someone who is struggling, add one line of your own too.

## Related pages

- [Bible verses about hope (KJV)](/bible-verses-about-hope-kjv/)
- [Bible verses about peace (KJV)](/bible-verses-about-peace-kjv/)
- [Bible verses for New Year](/bible-verses-for-new-year/)
- [Paul's letters in 30 days](/pauls-letters-in-30-days/)
'''
save('bible-verses-about-strength-kjv', s)

# ---------- 2. Paul ----------
sp = split(PAUL, 30); m = daymins(sp)
nch = sum(stats(b)['chapters'] for b in PAUL); nv = sum(stats(b)['verses'] for b in PAUL); nw = sum(stats(b)['words'] for b in PAUL)
assert nch == 87 and sum(len(d) for d in sp) == 87
def span(b):
    d = [i for i, x in enumerate(sp, 1) if any(y == b for y, _ in x)]; return f'{d[0]}' if d[0] == d[-1] else f'{d[0]} to {d[-1]}'
about = {'Romans':'Faith, grace and daily life','1 Corinthians':'Problems in a young church, and love','2 Corinthians':'Comfort, weakness and generosity',
 'Galatians':'Freedom in Christ','Ephesians':'The church and the armour of God','Philippians':'Joy in hard times','Colossians':'Christ above all',
 '1 Thessalonians':'Encouragement and hope','2 Thessalonians':'Standing firm','1 Timothy':'Leading a church','2 Timothy':'Staying faithful',
 'Titus':'Good works and sound teaching','Philemon':'A plea for Onesimus'}
hrs = nw/200/60
s = front('pauls-letters-in-30-days', "Leather book, parchment scroll and quill on a desk by a window, for reading Paul's letters in 30 days",
 "Paul's Letters in 30 Days: A Daily Reading Plan", "Paul's letters in 30 days",
 f"Read all 13 of Paul's letters in 30 days, Romans to Philemon: a free daily checklist of {min(m)} to {max(m)} minutes a day, with verse counts and a guide to each letter.",
 'Reading plan',
 f"To read Paul's letters in 30 days, read about 3 chapters a day. The 13 letters from Romans to Philemon have {nch} chapters and {nv:,} verses in the King James Version. At 200 words a minute that is about {hrs:.1f} hours in total, so this plan takes {min(m)} to {max(m)} minutes a day.",
 [("How many letters did Paul write?", "Thirteen New Testament letters carry Paul's name, from Romans to Philemon. Many scholars debate whether he wrote all of them himself. Hebrews does not name its author, so it is not in this plan."),
  ("What is the longest of Paul's letters?", f"By words in the KJV it is 1 Corinthians ({stats('1 Corinthians')['words']:,} words), just ahead of Romans ({stats('Romans')['words']:,}). Both have 16 chapters."),
  ("What is Paul's shortest letter?", f"Philemon, with one chapter of {stats('Philemon')['verses']} verses. It takes about two minutes to read."),
  ("Are Paul's letters in the order he wrote them?", "No. In the Bible the letters to churches come first and the letters to individuals last, and each group runs roughly from longest to shortest."),
  ("Should I read Acts first?", "It helps. Acts tells the story of Paul's journeys, so you meet many of the places he later writes to.")],
 'chapter, verse and word counts and quotes')
s += f'''Paul's letters make up 13 of the 27 books of the New Testament, and most can be read in one sitting. This plan goes through them in Bible order in a month, with the days balanced by length so none of them drags.

## How does the 30-day plan work?

Tick off one reading a day. Days hold between {min(len(d) for d in sp)} and {max(len(d) for d in sp)} chapters because the split is by word count, not chapter count. Minutes are estimates from the King James Version at 200 words a minute.

| Letter | Chapters | Days | What it is about |
| --- | --- | --- | --- |
''' + ''.join(f"| {b} | {stats(b)['chapters']} | {span(b)} | {about[b]} |\n" for b in PAUL) + f'''
That is **{nch} chapters and {nv:,} verses**.

## What do I read each day?

{table(sp)}

## Which are the key verses in Paul's letters?

''' + '\n'.join(q(*v) for v in [('Romans',8,28),('1 Corinthians',13,13),('2 Corinthians',5,17),('Galatians',5,22,23),('Ephesians',2,8,9),('Philippians',4,13),('Colossians',3,23),('1 Thessalonians',5,16,18),('2 Timothy',4,7)]) + '''
## Who was Paul writing to?

- **Churches:** Rome, Corinth, Galatia, Ephesus, Philippi, Colosse and Thessalonica. These are the letters from Romans to 2 Thessalonians.
- **People:** Timothy, Titus and Philemon. The last four letters are named after the person who received them.

## Tips for reading Paul's letters

- **Read the greeting and the ending.** They name real people and show why the letter was sent.
- **Look for the turn.** In Romans and Ephesians the first part is teaching and the second part is how to live it.
- **Reread one short letter.** Philippians has only four chapters, so it is a good one to go back to at the weekend.
- **Missed a day?** Carry on from where you stopped. The checklist works from any start date.

## Related plans

- [Romans in 16 days](/romans-reading-plan/)
- [Acts in 28 days](/book-of-acts-reading-plan/)
- [New Testament in 90 days](/new-testament-in-90-days/)
- [Gospels in 30 days](/gospels-in-30-days/)
'''
save('pauls-letters-in-30-days', s)

# ---------- 3. Genesis ----------
sp = split(['Genesis'], 30); m = daymins(sp); g = stats('Genesis')
def dspan(a, b):
    d = [i for i, x in enumerate(sp, 1) if any(a <= c <= b for _, c in x)]; return f'{d[0]} to {d[-1]}' if d[0] != d[-1] else str(d[0])
SEC = [(1,2,'Creation and the Garden of Eden'),(3,5,'The fall, Cain and Abel, and the line to Noah'),(6,9,'Noah and the flood'),(10,11,'The nations and the tower of Babel'),
 (12,25,'Abraham and Sarah, up to Abraham\'s death'),(26,36,'Isaac, Jacob and Esau'),(37,50,'Joseph and the move to Egypt')]
s = front('genesis-reading-plan', 'Leather Bible with a ribbon beside an olive branch and clay cup, for a Genesis reading plan',
 'Genesis Reading Plan: Read Genesis in 30 Days', 'Genesis in 30 days',
 f'A free Genesis reading plan: all {g["chapters"]} chapters in 30 days at {min(m)} to {max(m)} minutes a day, with a daily checklist, an outline of the stories and key KJV verses.',
 'Reading plan',
 f'Genesis has {g["chapters"]} chapters and {g["verses"]:,} verses, so you can read it in 30 days at 1 to {max(len(d) for d in sp)} chapters a day. In the King James Version it is about {round(g["words"],-2):,} words, roughly {g["total"]/60:.1f} hours at 200 words a minute, which makes each day {min(m)} to {max(m)} minutes. One chapter a day takes 50 days.',
 [('How long does it take to read Genesis?', f'About {g["total"]/60:.1f} hours in total at 200 words a minute, based on the KJV word count. Slower or out-loud reading takes longer.'),
  ('What is the longest chapter in Genesis?', f'Genesis {g["longest"]}, where Abraham\'s servant finds Rebekah as a wife for Isaac. It has {len(ch("Genesis",24))} verses and takes about {mins("Genesis",24)} minutes.'),
  ('Who are the main people in Genesis?', 'Adam and Eve, Cain and Abel, Noah, Abraham and Sarah, Isaac and Rebekah, Jacob with Leah and Rachel, and Joseph and his brothers.'),
  ('Is Genesis a good place to start the Bible?', 'Yes, if you like stories. It introduces people and promises the rest of the Bible refers back to. If you would rather start with Jesus, begin with the Gospel of John.'),
  ('What comes after Genesis?', 'Exodus. It picks up with the family of Jacob in Egypt, where Genesis ends.')],
 'chapter, verse and word counts and quotes')
s += f'''Genesis is the first book of the Bible and one of the easiest to keep reading, because most of it is family stories. This plan covers all {g["chapters"]} chapters in 30 days, with long chapters given more room.

## How does the 30-day plan work?

Each day has 1 to {max(len(d) for d in sp)} chapters, split by word count so the days are close in length. Minutes are estimates from the King James Version at 200 words a minute. Prefer a slower pace? Read one chapter a day and finish in 50 days.

| Chapters | Story | Days |
| --- | --- | --- |
''' + ''.join(f'| Genesis {a} to {b} | {t} | {dspan(a,b)} |\n' for a, b, t in SEC) + f'''
## What do I read each day?

{table(sp)}

## Which are the key verses in Genesis?

''' + '\n'.join(q('Genesis', *v) for v in [(1,1),(1,27),(2,7),(9,13),(12,1,2),(15,6),(18,14),(28,15),(50,20)]) + f'''
## What is Genesis about?

Chapters 1 to 11 cover the beginning of the world: creation, the first sin, the flood and Babel. From chapter 12 the story narrows to one family. God makes a promise to Abraham, and it passes to Isaac, then Jacob, then Jacob's twelve sons. The last section follows Joseph, who is sold by his brothers and ends up saving them from famine.

## Tips for reading Genesis

- **Don't get stuck on the name lists.** Chapters 5, 10 and 36 are mostly genealogies. Read them quickly and move on.
- **Give chapter 24 its own day.** It is the longest chapter, and it is one complete story.
- **Track the promise.** Mark each place God repeats his promise to Abraham's family.
- **Expect flawed people.** Genesis reports lying, jealousy and violence without always commenting on it.

## Related plans

- [Bible in a year reading plan](/bible-in-a-year-reading-plan/)
- [Books of the Bible in order](/books-of-the-bible-in-order/)
- [Proverbs in 31 days](/proverbs-in-31-days/)
- [Gospel of John in 21 days](/gospel-of-john-reading-plan/)
'''
save('genesis-reading-plan', s)
for d in (split(PAUL, 30), sp): print([label(x) for x in d], daymins(d))
