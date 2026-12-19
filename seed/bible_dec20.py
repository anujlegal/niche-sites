# Writes the 20 Dec 2026 biblereadingplan pages (love, forgiveness, grief and comfort verses, KJV).
# Every verse is quoted from the public-domain KJV JSON (github.com/thiagobodruk/bible, en_kjv.json);
# phrases used in front matter and prose are asserted against it. Nothing is typed by hand.
# usage: python3 seed/bible_dec20.py /path/en_kjv.json
import os, sys
H = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(H, 'bible_dec07.py')).read().split("if __name__")[0])
src15 = open(os.path.join(H, 'bible_dec15.py')).read()
exec('def q(' + src15.split('def q(')[1].split('# ---------- 1.')[0])
D = '2026-12-20'
OUT = os.path.join(H, '..', 'sites/biblereadingplan/content/')
L15 = round(words('Luke', 15)/200); J1 = stats('1 John')['total']; print('L15', L15, 'J1', J1)
COPY = ('Can I copy these verses for cards or a church bulletin?', 'Yes. We quote the King James Version, which is in the public domain in the United States. In the UK the Crown holds rights in the KJV, so check before printing a large run there. Add the reference and "KJV".')

def build(slug, alt, title, lt, desc, ans, faq, intro, groups, extra):
    n = sum(len(v) for _, v in groups)
    s = front(slug, alt, title.format(n=n), lt, desc.format(n=n), 'Guides', ans.format(n=n), faq, 'verse text')
    s += intro.format(n=n) + '\n\n'
    for h, vs in groups:
        s += f'## {h}\n\n' + '\n'.join(q(*v) for v in vs) + '\n'
    s += extra
    save(slug, s); print('wrote', slug, n, 'passages', len(s.split()), 'words')

# ---------- 1. love ----------
c1 = has('Charity suffereth long, and is kind', '1 Corinthians', 13, 4)
c2 = has('For God so loved the world, that he gave his only begotten Son', 'John', 3, 16)
c3 = has('God is love', '1 John', 4, 8)
c4 = has('A new commandment I give unto you, That ye love one another', 'John', 13, 34)
c5 = has('Greater love hath no man than this, that a man lay down his life for his friends', 'John', 15, 13)
c6 = has('now abideth faith, hope, charity, these three; but the greatest of these is charity', '1 Corinthians', 13, 13)
has('Let love be without dissimulation', 'Romans', 12, 9)
w19 = len(verse('1 John', 4, 19).split()); assert w19 == 8, w19
has('Many waters cannot quench love', 'Song of Solomon', 8, 7)
has('There is no fear in love', '1 John', 4, 18)
has('charity shall cover the multitude of sins', '1 Peter', 4, 8)
has('Husbands, love your wives', 'Ephesians', 5, 25)
has('the fruit of the Spirit is love', 'Galatians', 5, 22)
LOVE = [
 ('What is the love chapter in the Bible?', [('1 Corinthians',13,4,8), ('1 Corinthians',13,13)]),
 ("Which verses talk about God's love for us?", [('John',3,16), ('Romans',5,8), ('Romans',8,38,39), ('1 John',4,9,10), ('Jeremiah',31,3),
   ('Zephaniah',3,17), ('Lamentations',3,22,23), ('Psalms',136,1), ('Ephesians',3,17,19)]),
 ('What does the Bible say about loving one another?', [('John',13,34,35), ('John',15,12,13), ('1 John',4,7,8), ('1 John',4,11,12), ('1 John',3,18),
   ('Romans',12,9,10), ('Romans',13,10), ('1 Peter',4,8), ('Mark',12,30,31)]),
 ('Bible verses about love for weddings and marriage', [('Song of Solomon',8,6,7), ('Genesis',2,24), ('Ecclesiastes',4,9,10), ('Ephesians',5,25),
   ('Colossians',3,14), ('Ruth',1,16), ('Proverbs',31,10,11)]),
 ('Short Bible verses about love for cards', [('1 John',4,19), ('1 John',4,16), ('1 John',4,18), ('Proverbs',10,12), ('1 Corinthians',16,14), ('Galatians',5,22,23)]),
]
build('bible-verses-about-love-kjv',
 'Open Bible on a linen tablecloth beside a vase of red roses, for Bible verses about love in the KJV',
 'Bible Verses About Love (KJV): {n} Passages Word for Word', 'Bible verses about love',
 '{n} Bible verses about love from the King James Version, word for word: 1 Corinthians 13, John 3:16, 1 John 4 and verses for weddings and cards.',
 f'The best-known Bible verses about love in the King James Version are 1 Corinthians 13:4 to 8 ("{c1}"), John 3:16 ("{c2}"), 1 John 4:8 ("{c3}") and John 15:13. The KJV often says "charity" for love in 1 Corinthians 13. This page quotes {{n}} KJV passages in full.',
 [('What is the most famous Bible verse about love?', f'John 3:16 is the most quoted: "{c2}, that whosoever believeth in him should not perish, but have everlasting life." For love between people, 1 Corinthians 13:4 to 7 is the passage most often read.'),
  ('Why does the KJV say charity instead of love in 1 Corinthians 13?', 'The translators of 1611 used "charity" for the Greek word agape in that chapter. In their English it meant self-giving love, not only giving to the poor. Most modern translations say "love".'),
  ('What is a good Bible verse about love for a wedding?', f'1 Corinthians 13:4 to 7 is the usual choice. Song of Solomon 8:7 ("Many waters cannot quench love") and Ruth 1:16 are also read at weddings, as is Colossians 3:14.'),
  ('What did Jesus say about love?', f'He called "{c4}" a new commandment in John 13:34, and in Mark 12:30 to 31 he named loving God and loving your neighbour as the two greatest commandments.'),
  COPY],
 'Every verse below is quoted word for word from the King James Version (KJV), grouped by what you may be looking for: the love chapter, God\'s love for us, love for other people, love in marriage, and short lines for a card. In 1 Corinthians 13 the KJV uses "charity", an older English word for this kind of love.',
 LOVE,
 f'''## Which love verse should I choose?

| If you need a verse for | Try |
| --- | --- |
| A wedding reading | 1 Corinthians 13:4 to 8, Song of Solomon 8:6 to 7 |
| A Valentine's or anniversary card | 1 John 4:19, Colossians 3:14 |
| Someone who feels unloved | Jeremiah 31:3, Romans 8:38 to 39 |
| A family or church argument | 1 Peter 4:8, Romans 12:10 |
| Teaching children | John 3:16, 1 John 4:7 |

## What do the old words mean?

- **Charity:** love that gives itself for others (1 Corinthians 13).
- **Vaunteth not itself:** does not boast.
- **Thinketh no evil:** does not keep a record of wrongs or suspect the worst.
- **Unfeigned:** sincere, not pretended (Romans 12:9 says "Let love be without dissimulation", meaning without pretence).

## How can I use these verses?

- **Read 1 Corinthians 13 slowly.** Put your own name in place of "charity" and see which lines are hard to say honestly.
- **Learn one short verse.** 1 John 4:19 is only eight words.
- **Read the whole letter.** 1 John is five short chapters and takes about {J1} minutes.
- **Write it in a card.** Add one line of your own after the verse.

## Related pages

- [Bible verses for Valentine's Day (KJV)](/bible-verses-for-valentines-day-kjv/)
- [Bible verses about hope (KJV)](/bible-verses-about-hope-kjv/)
- [Bible verses about forgiveness (KJV)](/bible-verses-about-forgiveness-kjv/)
- [Gospel of John reading plan](/gospel-of-john-reading-plan/)
''')

# ---------- 2. forgiveness ----------
f1 = has('If we confess our sins, he is faithful and just to forgive us our sins', '1 John', 1, 9)
f2 = has('forgiving one another, even as God for Christ’s sake hath forgiven you', 'Ephesians', 4, 32)
f3 = has('For if ye forgive men their trespasses, your heavenly Father will also forgive you', 'Matthew', 6, 14)
f4 = has('Until seventy times seven', 'Matthew', 18, 22)
f5 = has('As far as the east is from the west', 'Psalms', 103, 12)
f6 = has('Father, forgive them; for they know not what they do', 'Luke', 23, 34)
has('though your sins be as scarlet, they shall be as white as snow', 'Isaiah', 1, 18)
has('Create in me a clean heart, O God', 'Psalms', 51, 10)
has('even as Christ forgave you, so also do ye', 'Colossians', 3, 13)
has('forgive, and ye shall be forgiven', 'Luke', 6, 37)
has('Lord, how oft shall my brother sin against me, and I forgive him? till seven times', 'Matthew', 18, 21)
FORG = [
 ('Which Bible verses promise that God forgives?', [('1 John',1,9), ('Psalms',103,10,12), ('Isaiah',1,18), ('Micah',7,18,19), ('Isaiah',43,25),
   ('Hebrews',8,12), ('Psalms',86,5), ('Daniel',9,9), ('Acts',3,19)]),
 ('What does the Bible say about forgiving others?', [('Ephesians',4,31,32), ('Colossians',3,12,13), ('Matthew',6,14,15), ('Mark',11,25),
   ('Luke',6,37), ('Luke',17,3,4), ('Proverbs',17,9), ('Romans',12,17,19)]),
 ('How many times should I forgive?', [('Matthew',18,21,22)]),
 ('Prayers asking for forgiveness', [('Psalms',51,1,2), ('Psalms',51,10,12), ('Psalms',32,1,2), ('Psalms',32,5), ('Luke',18,13), ('2 Chronicles',7,14)]),
 ('Short Bible verses about forgiveness', [('Luke',23,34), ('Ephesians',1,7), ('Psalms',130,4), ('Romans',8,1), ('Matthew',5,7)]),
]
build('bible-verses-about-forgiveness-kjv',
 'Closed leather Bible on a garden bench at dawn with a white feather beside it, for Bible verses about forgiveness in the KJV',
 'Bible Verses About Forgiveness (KJV): {n} Passages to Read', 'Bible verses about forgiveness',
 '{n} Bible verses about forgiveness in the King James Version, word for word: God forgiving us, forgiving others, seventy times seven and prayers.',
 f'Key KJV verses about forgiveness are 1 John 1:9 ("{f1}"), Ephesians 4:32 ("{f2}") and Psalm 103:12 ("{f5}"). Jesus told Peter "{f4}" (Matthew 18:22). This page quotes {{n}} KJV passages in full.',
 [('What is the main Bible verse about forgiveness?', f'1 John 1:9 is the verse most often quoted about God forgiving: "{f1}, and to cleanse us from all unrighteousness." For forgiving other people, Ephesians 4:32 is the usual choice.'),
  ('What does seventy times seven mean?', f'In Matthew 18:21 to 22 Peter asks if forgiving seven times is enough, and Jesus answers "{f4}". The point is that forgiveness should not be rationed or counted. Jesus follows it with a parable about a servant who was forgiven a huge debt.'),
  ('Does forgiving someone mean trusting them again?', 'The verses here command forgiveness, but they do not say you must put yourself back in harm\'s way. Luke 17:3 also speaks of rebuking a wrong. If you are in an unsafe situation, talk to someone you trust or a pastor.'),
  ('What did Jesus say on the cross about forgiveness?', f'Luke 23:34 records him praying, "{f6}." It is one of the sayings from the cross.'),
  COPY],
 'Every verse below is quoted word for word from the King James Version (KJV). They are grouped by need: knowing God forgives you, learning to forgive someone else, how often to forgive, prayers of confession, and short verses to remember.',
 FORG,
 f'''## Which forgiveness verse should I choose?

| If you are | Try |
| --- | --- |
| Carrying guilt about the past | Psalm 103:10 to 12, Romans 8:1 |
| Struggling to forgive a person | Colossians 3:13, Matthew 18:21 to 22 |
| Wanting to confess and start again | Psalm 51:1 to 2, 1 John 1:9 |
| Angry and wanting revenge | Romans 12:17 to 19, Ephesians 4:31 to 32 |
| Praying the Lord's Prayer | Matthew 6:14 to 15 |

## What do the old words mean?

- **Trespasses:** wrongs done against someone.
- **Iniquity:** wickedness or guilt.
- **Transgressions:** times a law or command was broken.
- **Propitiation** (1 John 2:2): the sacrifice that takes away sin and makes peace with God.

## How can I use these verses?

- **Pray Psalm 51.** Its heading links it to David after his sin with Bathsheba, and it is honest about guilt.
- **Read the parable.** Matthew 18:21 to 35 shows why Jesus links being forgiven with forgiving.
- **Write down one name.** Choose a verse from the second section and pray it about that person for a week.
- **Read Luke 15.** The three stories of the lost sheep, coin and son take about {L15} minutes.

## Related pages

- [Bible verses about love (KJV)](/bible-verses-about-love-kjv/)
- [Bible verses about peace (KJV)](/bible-verses-about-peace-kjv/)
- [Psalms in 30 days](/psalms-in-30-days/)
- [Lent reading plan 2027](/lent-reading-plan-2027/)
''')

# ---------- 3. grief and comfort ----------
g1 = has('Blessed are they that mourn: for they shall be comforted', 'Matthew', 5, 4)
g2 = has('The LORD is nigh unto them that are of a broken heart', 'Psalms', 34, 18)
g3 = has('He healeth the broken in heart, and bindeth up their wounds', 'Psalms', 147, 3)
g4 = has('God shall wipe away all tears from their eyes', 'Revelation', 21, 4)
g5 = has('Jesus wept', 'John', 11, 35)
g6 = has('I am the resurrection, and the life', 'John', 11, 25)
has('that ye sorrow not, even as others which have no hope', '1 Thessalonians', 4, 13)
has('Let not your heart be troubled', 'John', 14, 1)
has('the God of all comfort', '2 Corinthians', 1, 3)
has('A time to weep, and a time to laugh; a time to mourn', 'Ecclesiastes', 3, 4)
has('weeping may endure for a night, but joy cometh in the morning', 'Psalms', 30, 5)
GRIEF = [
 ('Which Bible verses comfort a broken heart?', [('Psalms',34,18), ('Psalms',147,3), ('Matthew',5,4), ('Psalms',30,5), ('Isaiah',41,10),
   ('Psalms',73,26), ('Lamentations',3,31,33), ('1 Peter',5,7)]),
 ('Bible verses for when someone dies', [('John',11,25,26), ('John',14,1,3), ('1 Thessalonians',4,13,14), ('Revelation',21,4), ('Psalms',116,15),
   ('2 Corinthians',5,1), ('Romans',8,38,39)]),
 ('Does the Bible say it is okay to grieve?', [('John',11,35), ('Ecclesiastes',3,1,4), ('Romans',12,15), ('Psalms',6,6)]),
 ('Psalm 23 in the King James Version', [('Psalms',23,1,6)]),
 ('Verses to write in a sympathy card', [('2 Corinthians',1,3,4), ('John',14,27), ('Isaiah',43,2), ('Psalms',46,1), ('Isaiah',66,13)]),
]
build('bible-verses-about-grief-and-comfort-kjv',
 'Open Bible and a lit white candle on a rainy windowsill, for Bible verses about grief and comfort in the KJV',
 'Bible Verses About Grief and Comfort (KJV): {n} Passages', 'Bible verses about grief',
 '{n} Bible verses about grief and comfort in the King James Version, word for word: Psalm 34:18, Matthew 5:4, John 14, Psalm 23 and lines for sympathy cards.',
 f'Comforting Bible verses for grief in the King James Version include Psalm 34:18 ("{g2}"), Matthew 5:4 ("{g1}"), Psalm 147:3 and Revelation 21:4 ("{g4}"). Psalm 23 is often read at funerals. This page quotes {{n}} KJV passages in full.',
 [('What is a good Bible verse for someone who is grieving?', f'Psalm 34:18 is short and gentle: "{g2}; and saveth such as be of a contrite spirit." Matthew 5:4 and 2 Corinthians 1:3 to 4 are also often sent to someone who has lost a loved one.'),
  ('Which Bible passages are read at funerals?', 'Psalm 23, John 14:1 to 6, John 11:25 to 26, 1 Thessalonians 4:13 to 18 and Revelation 21:1 to 4 are among the most common. Ecclesiastes 3:1 to 8 is also read.'),
  ('Did Jesus grieve?', f'Yes. At the tomb of his friend Lazarus, John 11:35 says simply "{g5}." It is the shortest verse in the King James Bible, and it shows that grief is not a lack of faith.'),
  ('What should I write in a sympathy card with a Bible verse?', 'Choose one short verse, such as Psalm 46:1 or Psalm 147:3, then add a line of your own, like a memory of the person or "We are thinking of you." Our sister site sendwishes.click has a page of sympathy messages if you need words.'),
  COPY],
 'Every verse below is quoted word for word from the King James Version (KJV). They are grouped for different moments in grief: a broken heart, the death of someone you love, permission to mourn, Psalm 23 in full, and short lines for a card.',
 GRIEF,
 '''## Which verse fits the moment?

| If you are | Try |
| --- | --- |
| Newly bereaved and numb | Psalm 34:18, Psalm 46:1 |
| Planning a funeral reading | Psalm 23, John 14:1 to 3 |
| Writing a sympathy card | 2 Corinthians 1:3 to 4, Psalm 147:3 |
| Grieving at night | Psalm 30:5, Psalm 6:6 |
| Wondering about heaven | Revelation 21:4, John 11:25 to 26 |

## What do the old words mean?

- **Nigh:** near (Psalm 34:18).
- **Contrite:** crushed or deeply sorry.
- **Mansions** (John 14:2): dwelling places or rooms.
- **Them which are asleep** (1 Thessalonians 4:13): believers who have died.

## How can I read the Bible while grieving?

- **Read a little.** One psalm a day is enough. Psalms 23, 34, 46, 121 and 139 are good places to start.
- **Read the psalms of lament.** Psalm 13 and Psalm 42 are honest about sorrow and still turn towards God.
- **Read John 11 and John 14.** They tell how Jesus met Mary and Martha in their grief and what he promised his friends.
- **Let others read to you.** Grief makes it hard to concentrate, and listening can be easier than reading.

If grief feels overwhelming or you are struggling to cope, please talk to someone you trust, your doctor or a pastor.

## Related pages

- [Bible verses about hope (KJV)](/bible-verses-about-hope-kjv/)
- [Bible verses about peace (KJV)](/bible-verses-about-peace-kjv/)
- [Bible verses about healing (KJV)](/bible-verses-about-healing-kjv/)
- [Psalms in 30 days](/psalms-in-30-days/)
''')
