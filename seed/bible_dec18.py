# Writes the 18 Dec 2026 biblereadingplan pages (Mark in 16 days, Luke in 24 days, beginners plan).
# Verse text, counts and minutes are computed from the public-domain KJV JSON
# (github.com/thiagobodruk/bible, en_kjv.json). Quotes and claims are asserted against it.
# usage: python3 seed/bible_dec18.py /path/en_kjv.json
import os, sys
H = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(H, 'bible_dec07.py')).read().split("if __name__")[0])
src15 = open(os.path.join(H, 'bible_dec15.py')).read()
exec('def q(' + src15.split('def q(')[1].split('# ---------- 1.')[0])
D = '2026-12-18'
OUT = os.path.join(H, '..', 'sites/biblereadingplan/content/')
COPY = ('Can I print this plan for a small group?', 'Yes. The plan is free to print, and the King James Version quotes are public domain in the United States. In the UK the Crown holds rights in the KJV, so check before printing a large run there.')
NT = NAMES[NAMES.index('Matthew'):]
def bw(b): return sum(words(b, c) for c in range(1, len(B[NAMES.index(b)]['chapters'])+1))
def put(slug, s):
    assert '\u2014' not in s and '\u2013' not in s, slug
    open(OUT + slug + '.md', 'w').write(s); print('wrote', slug, len(s.split()), 'words')

# ---------- 1. Mark ----------
m = stats('Mark')
assert min(('Matthew', 'Mark', 'Luke', 'John'), key=bw) == 'Mark'
assert m['longest'] == 14
a1 = has('The time is fulfilled, and the kingdom of God is at hand', 'Mark', 1, 15)
has('Peace, be still', 'Mark', 4, 39); has('Thou art the Christ', 'Mark', 8, 29)
s = front('gospel-of-mark-reading-plan', 'Open Bible, notebook and coffee on a wooden desk in morning light, for the Gospel of Mark reading plan',
 'Gospel of Mark Reading Plan: Read Mark in 16 Days', 'Mark in 16 days',
 f'Read the Gospel of Mark in 16 days, one chapter a day, {m["lo"]} to {m["hi"]} minutes each. Free checklist, key verses in the KJV and what to look for in each week.',
 'Reading plan',
 f'Mark has 16 chapters, so the simplest plan is one chapter a day for 16 days. In the King James Version that is {m["verses"]} verses and about {m["words"]:,} words, so each day takes roughly {m["lo"]} to {m["hi"]} minutes at 200 words a minute. Mark is the shortest of the four Gospels, about {m["total"]} minutes in total.',
 [('How long does it take to read the Gospel of Mark?', f'About {m["total"]} minutes in the King James Version at 200 words a minute. That makes it the quickest Gospel to read from start to finish, even in a single sitting.'),
  ('What is the longest chapter in Mark?', 'Mark 14, which covers the anointing at Bethany, the Last Supper, Gethsemane, the arrest and Peter\'s denial. Allow about 8 minutes for it.'),
  ('Why is Mark a good Gospel to start with?', 'It is the shortest Gospel and moves quickly from one event to the next, so new readers see the whole story of Jesus in about two weeks.'),
  ('What should I read after Mark?', 'Try Luke in 24 days for a fuller account with more parables, or the Gospel of John in 21 days.'),
  COPY], 'chapter, verse and word counts and quotes')
s += f'''The Gospel of Mark is the shortest of the four Gospels and the fastest moving. At one chapter a day you can read the whole book in just over two weeks, with most days taking 5 minutes or less.

## How does the 16-day plan work?

Read one chapter each day and tick it off. Verse counts and minutes come from the King James Version, estimated at 200 words a minute. If you miss a day, carry on from where you stopped.

| Days | Chapters | What happens |
| --- | --- | --- |
| Days 1 to 5 | Mark 1 to 5 | John the Baptist, the first disciples, healings, parables, the storm stilled |
| Days 6 to 10 | Mark 6 to 10 | Five thousand fed, Peter's confession, the transfiguration, the road to Jerusalem |
| Days 11 to 16 | Mark 11 to 16 | Entry into Jerusalem, temple teaching, the Last Supper, the cross and the empty tomb |

## What do I read each day?

{plan('Mark')}

## How does Mark begin?

{q('Mark', 1, 1)}
{q('Mark', 1, 15)}
## Key verses to notice in Mark

{q('Mark', 4, 39)}
{q('Mark', 8, 29)}
{q('Mark', 10, 45)}
{q('Mark', 16, 6)}
## Tips for reading Mark in 16 days

- **Read it in one go first, if you can.** At about {m["total"]} minutes, Mark is short enough for a quiet afternoon. Then use the daily plan to go slower.
- **Watch the turning point.** Mark 8, where Peter says "Thou art the Christ", is the hinge of the book. After it, Jesus heads for Jerusalem.
- **Give Mark 14 and 15 extra time.** They are the longest stretch of the plan and cover the last day before the crucifixion.
- **Keep one question in mind:** who do the people in each chapter say Jesus is?

## Related plans

- [Gospel of Luke in 24 days](/gospel-of-luke-reading-plan/)
- [Gospel of John in 21 days](/gospel-of-john-reading-plan/)
- [Gospels in 30 days](/gospels-in-30-days/)
- [Bible reading plan for beginners](/bible-reading-plan-for-beginners/)
'''
has('The beginning of the gospel of Jesus Christ', 'Mark', 1, 1); has('five thousand', 'Mark', 6, 44)
has('transfigured', 'Mark', 9, 2); has('Bethany', 'Mark', 14, 3); has('Gethsemane', 'Mark', 14, 32)
put('gospel-of-mark-reading-plan', s)

# ---------- 2. Luke ----------
l = stats('Luke')
assert max(NT, key=bw) == 'Luke'
assert l['longest'] == 1
has('Theophilus', 'Luke', 1, 3); has('a certain Samaritan', 'Luke', 10, 33); has('Zacch\u00e6us', 'Luke', 19, 2)
has('Emmaus', 'Luke', 24, 13); has('lost, and is found', 'Luke', 15, 24); has('a Saviour, which is Christ the Lord', 'Luke', 2, 11)
s = front('gospel-of-luke-reading-plan', 'Open Bible on linen beside bread, an olive branch and a clay oil lamp, for the Gospel of Luke reading plan',
 'Gospel of Luke Reading Plan: Read Luke in 24 Days', 'Luke in 24 days',
 f'Read the Gospel of Luke in 24 days, one chapter a day, {l["lo"]} to {l["hi"]} minutes each. Free checklist, KJV key verses and the parables only Luke records.',
 'Reading plan',
 f'Luke has 24 chapters, so the simplest plan is one chapter a day for 24 days. In the King James Version that is {l["verses"]} verses and about {l["words"]:,} words, the longest book in the New Testament. Each day takes roughly {l["lo"]} to {l["hi"]} minutes at 200 words a minute, about {l["total"]} minutes in all.',
 [('How long does it take to read the Gospel of Luke?', f'About {l["total"]} minutes in the King James Version at 200 words a minute, or a little over two hours. Spread over 24 days, that is {l["lo"]} to {l["hi"]} minutes a day.'),
  ('Is Luke the longest book in the New Testament?', 'Yes, by word count in the KJV. Acts, which Luke also addresses to Theophilus, comes second.'),
  ('Which parables are only in Luke?', 'The good Samaritan (Luke 10) and the prodigal son (Luke 15) are two of the best known. Luke also tells of Zacchaeus (Luke 19) and the road to Emmaus (Luke 24).'),
  ('When is a good time to read Luke?', 'Advent and Christmas suit it, because Luke 1 and 2 hold the fullest account of Jesus\' birth. A January start finishes before February.'),
  COPY], 'chapter, verse and word counts and quotes')
s += f'''Luke wrote his Gospel as an orderly account for a man called Theophilus. It is the longest book in the New Testament and has the fullest story of Jesus' birth, which makes it a good plan for the Christmas season or the new year.

## How does the 24-day plan work?

Read one chapter a day and tick it off. Minutes are estimated from the King James Version at 200 words a minute. Luke 1 is the longest chapter, so day one is the heaviest.

| Days | Chapters | What happens |
| --- | --- | --- |
| Days 1 to 4 | Luke 1 to 4 | Births of John and Jesus, the shepherds, Jesus' baptism and temptation |
| Days 5 to 9 | Luke 5 to 9 | First disciples, the sermon on the plain, healings, the twelve sent out |
| Days 10 to 19 | Luke 10 to 19 | The journey to Jerusalem: the good Samaritan, the lost sheep, coin and son, Zacchaeus |
| Days 20 to 24 | Luke 20 to 24 | Teaching in the temple, the Last Supper, the cross, the empty tomb and Emmaus |

## What do I read each day?

{plan('Luke')}

## Why did Luke write his Gospel?

{q('Luke', 1, 3, 4)}
## Key verses to notice in Luke

{q('Luke', 1, 37)}
{q('Luke', 2, 11)}
{q('Luke', 15, 24)}
{q('Luke', 19, 10)}
{q('Luke', 24, 6)}
## Tips for reading Luke in 24 days

- **Start in December if you can.** Luke 1 and 2 are the Christmas story, so reading them close to Christmas Day fits well.
- **Read Luke 15 slowly.** It holds three stories about lost things: a sheep, a coin and a son.
- **Note who Jesus eats with.** Luke records many meals, from Levi's feast to the supper at Emmaus.
- **Keep going into Acts.** Luke's second book picks up where this one ends. Our [Acts in 28 days](/book-of-acts-reading-plan/) plan follows straight on.

## Related plans

- [Gospel of Mark in 16 days](/gospel-of-mark-reading-plan/)
- [Christmas Bible verses (KJV)](/christmas-bible-verses-kjv/)
- [Gospels in 30 days](/gospels-in-30-days/)
'''
has('Theophilus', 'Acts', 1, 1); has('Levi made him a great feast', 'Luke', 5, 29)
assert 'sheep' in ' '.join(ch('Luke', 15)) and 'pieces of silver' in ' '.join(ch('Luke', 15))
put('gospel-of-luke-reading-plan', s)

# ---------- 3. Beginners ----------
P = [('Genesis',1,'God creates the world'),('Genesis',2,'Adam and Eve in the garden'),('Genesis',3,'The first sin'),
 ('Genesis',12,'God calls Abram'),('Genesis',15,'God\'s promise to Abram'),('Exodus',3,'Moses and the burning bush'),
 ('Exodus',14,'Crossing the Red Sea'),('Exodus',20,'The Ten Commandments'),('Joshua',1,'Be strong and of a good courage'),
 ('1 Samuel',17,'David and Goliath'),('Psalms',23,'The Lord is my shepherd'),('Psalms',51,'A prayer for forgiveness'),
 ('Proverbs',3,'Trust in the Lord'),('Isaiah',53,'The suffering servant'),('Daniel',6,'Daniel in the lions\' den'),
 ('Jonah',1,'Jonah runs from God'),('Luke',2,'The birth of Jesus'),('Matthew',5,'The Sermon on the Mount begins'),
 ('Matthew',6,'The Lord\'s Prayer'),('Matthew',7,'Building on the rock'),('John',3,'Jesus and Nicodemus'),
 ('Luke',15,'The prodigal son'),('John',11,'Lazarus raised'),('Luke',23,'The crucifixion'),('Luke',24,'The resurrection'),
 ('Acts',2,'The church begins at Pentecost'),('Acts',9,'Saul meets Jesus'),('Romans',8,'Nothing can separate us from God\'s love'),
 ('1 Corinthians',13,'Love is patient and kind'),('Revelation',21,'A new heaven and a new earth')]
for x, y, z in [('Genesis',1,'In the beginning'),('Genesis',12,'Abram'),('Exodus',3,'bush'),('Exodus',14,'sea'),('Exodus',20,'Thou shalt'),
 ('Joshua',1,'good courage'),('1 Samuel',17,'Goliath'),('Psalms',23,'shepherd'),('Proverbs',3,'Trust in the LORD'),('Daniel',6,'lions'),
 ('Jonah',1,'Tarshish'),('Luke',2,'swaddling'),('Matthew',6,'Our Father'),('Matthew',7,'rock'),('John',3,'Nicodemus'),('John',11,'Lazarus'),
 ('Luke',23,'crucified'),('Luke',24,'risen'),('Acts',2,'Pentecost'),('Acts',9,'Saul'),('Romans',8,'separate us'),('1 Corinthians',13,'charity'),
 ('Revelation',21,'new heaven')]:
    assert y in [c for b, c, _ in P if b == x] and z in ' '.join(ch(x, y)), (x, y, z)
tm = sum(mins(b, c) for b, c, _ in P); mx = max(mins(b, c) for b, c, _ in P); mn = min(mins(b, c) for b, c, _ in P)
rows = ''.join(f'<tr><td><input type="checkbox" aria-label="Day {k} done"></td><td>Day {k}</td><td>{"Psalm" if b=="Psalms" else b} {c}</td><td>{t}</td><td>{mins(b,c)}</td></tr>\n' for k, (b, c, t) in enumerate(P, 1))
tab = '<table class="left plan"><tr><th></th><th>Day</th><th>Read</th><th>What it is</th><th>Minutes</th></tr>\n' + rows + '</table>'
s = front('bible-reading-plan-for-beginners', 'New Bible with a ribbon on an armchair beside a journal, pens and tea, for a Bible reading plan for beginners',
 'Bible Reading Plan for Beginners: 30 Days, One Chapter a Day', 'Beginners plan',
 f'A 30-day Bible reading plan for beginners: one well-known chapter a day, {mn} to {mx} minutes each, from Genesis 1 to Revelation 21, with a printable checklist.',
 'Reading plan',
 f'A good Bible reading plan for beginners is one chapter a day from the best-known parts of the Bible. This 30-day plan goes from Genesis 1 to Revelation 21, taking in Moses, David, the Psalms, the life of Jesus and the early church. Each day takes {mn} to {mx} minutes, about {tm} minutes in total in the KJV.',
 [('Where should a beginner start reading the Bible?', 'Many people start with a Gospel, such as Mark or John, to meet Jesus first. This plan gives a quick tour of the whole Bible instead, so you see how the story fits together before reading whole books.'),
  ('How long should I read the Bible each day?', f'Five to ten minutes is plenty to start. Every reading in this plan is one chapter, between {mn} and {mx} minutes in the KJV at 200 words a minute.'),
  ('Which Bible translation should a beginner use?', 'Any translation you understand and will keep reading. The quotes on this site use the King James Version, which is public domain; the World English Bible is a free modern alternative.'),
  ('What should I do after this 30-day plan?', 'Read a whole book next. Mark in 16 days or John in 21 days are good second steps, then the New Testament in 90 days.'),
  COPY], 'minutes and quotes')
s += f'''The Bible is a library of 66 books, and starting at page one is where many new readers get stuck. This plan picks 30 of the best-known chapters, in story order, so you get the big picture in a month.

## How does the 30-day beginners plan work?

Read one chapter a day. The plan follows the Bible's story from creation to the new creation, with the life of Jesus in the middle. Minutes are estimated from the King James Version at 200 words a minute.

| Days | Section | What you cover |
| --- | --- | --- |
| Days 1 to 10 | Beginnings | Creation, Abraham, Moses, Joshua and David |
| Days 11 to 16 | Poems and prophets | Psalms, Proverbs, Isaiah, Daniel and Jonah |
| Days 17 to 25 | Jesus | His birth, teaching, death and resurrection |
| Days 26 to 30 | The early church and the end | Pentecost, Paul, love, hope and the new creation |

## What do I read each day?

{tab}

## Verses to remember from the plan

{q('Genesis', 1, 1)}
{q('Psalms', 23, 1)}
{q('Proverbs', 3, 5, 6)}
{q('John', 3, 16)}
{q('Romans', 8, 38, 39)}
## Tips for beginners

- **Pick a time and place.** The same chair and the same time each day makes it a habit.
- **Ask three questions.** What happens? What does it show about God? What is one thing I can take into today?
- **Do not worry about the hard bits.** Some chapters raise questions. Write them down and keep going.
- **Missed a day?** Pick up where you left off. The plan has no dates, so you cannot fall behind.
- **Use a notebook.** One sentence a day is enough.

## Related plans

- [Gospel of Mark in 16 days](/gospel-of-mark-reading-plan/)
- [How many books are in the Bible?](/how-many-books-in-the-bible/)
- [How long does it take to read the Bible?](/how-long-does-it-take-to-read-the-bible/)
- [New Testament in 90 days](/new-testament-in-90-days/)
'''
assert len(B) == 66
has('In the beginning God created', 'Genesis', 1, 1); has('The LORD is my shepherd', 'Psalms', 23, 1)
put('bible-reading-plan-for-beginners', s)
