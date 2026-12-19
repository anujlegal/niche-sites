// Generates "5 letter words with double letters" and "4 letter words starting with X" from real dictionary packages.
// usage: TODAY=YYYY-MM-DD node seed/words_double_and_four.mjs double:239 A:240 B:241   (target:order)
import {words} from '../node_modules/popular-english-words/index.js';
import {createRequire} from 'module';
import fs from 'fs';
const require = createRequire(import.meta.url);
const WL = require('wordlist-english');
const dict = new Set([...WL['english/10'], ...WL['english/20'], ...WL['english/35']]);
const BLOCK = new Set(['pussy','horny','booby','sissy','kinky','bitch','butch','hussy','slutty','penis','semen','sperm','dildo','whore','tramp','crude','pubic','titty','booze','lynch','prick','spank','chink','booty','fatty','paddy','nappy','anal','anus','butt','butts','boob','boobs','arse','bras','boos',
  'cock','crap','rape','orgy','puss','damn','gonna','wanna','gimme','lemme','dunno','asses']);
const RARE_BLOCK = new Set(['kike','john','jess','jill','jane','jock']);
const pop = words.getMostPopular(1e7);
const pick = (n, test) => [...new Set(pop.filter(w => w.length === n && /^[a-z]+$/.test(w) && dict.has(w) && !BLOCK.has(w) && test(w)))].map(w => w.toUpperCase());
const today = process.env.TODAY || new Date().toISOString().slice(0, 10);
const by = (arr, f) => arr.reduce((o, w) => { const k = f(w); (o[k] ||= []).push(w); return o; }, {});
const mono = l => `<p class="mono" style="word-spacing:12px;line-height:2.1;font-size:17px">${l.join(' ')}</p>\n\n`;
const VAL = {}, TILES = {};
[['AEILNORSTU',1],['DG',2],['BCMP',3],['FHVWY',4],['K',5],['JX',8],['QZ',10]].forEach(([s, v]) => [...s].forEach(c => VAL[c] = v));
Object.assign(TILES, {A:9,B:2,C:2,D:4,E:12,F:2,G:3,H:2,I:9,J:1,K:1,L:4,M:2,N:6,O:8,P:2,Q:1,R:6,S:4,T:6,U:4,V:2,W:2,X:1,Y:2,Z:1});
// score with tiles only: extra copies beyond the bag must be blanks worth 0
const score = w => { const used = {}; let s = 0, blank = 0; for (const c of w) { used[c] = (used[c] || 0) + 1; if (used[c] > TILES[c]) blank++; else s += VAL[c]; } return {s, blank}; };
const q = s => `'${s.replace(/'/g, "''")}'`;
function page(slug, fm, body) {
  const f = `sites/dailyanswers/content/${slug}.md`;
  if (fs.existsSync(f)) return console.log('exists', f);
  const head = ['---', ...Object.entries(fm).filter(([k]) => k !== 'faq').map(([k, v]) => `${k}: ${typeof v === 'number' ? v : k === 'date' ? v : q(v)}`), 'faq:', ...fm.faq.flatMap(([a, b]) => [`- q: ${q(a)}`, `  a: ${q(b)}`]), '---', ''].join('\n');
  fs.writeFileSync(f, head + '\n' + body); console.log(f);
}
const img = alt => ({image: '/images/5-letter-words.webp', imageAlt: alt, imageW: 1200, imageH: 675});

function dbl(order) {
  const all = pick(5, () => true), list = all.filter(w => /(.)\1/.test(w)), rep = all.filter(w => new Set(w).size < 5), n = list.length;
  const pair = w => w.match(/(.)\1/)[0];
  const P = Object.entries(by(list, pair)).sort((a, b) => b[1].length - a[1].length || a[0].localeCompare(b[0]));
  const pos = by(list, w => w.indexOf(pair(w)) + 1);
  const pct = Math.round(n / all.length * 100), rp = Math.round(rep.length / all.length * 100);
  const name = {1: 'first and second', 2: 'second and third', 3: 'third and fourth', 4: 'fourth and fifth'};
  const posSorted = Object.entries(pos).sort((a, b) => b[1].length - a[1].length);
  let body = `In our dictionary of ${all.length.toLocaleString('en-US')} common five-letter words, ${n} have the same letter twice in a row. That is about ${pct}%, or roughly 1 in ${Math.round(all.length / n)}. Here are all of them, most common first.\n\n` + mono(list);
  body += `## Which double letters are most common?\n\n| Double letter | Words | Examples |\n| --- | --- | --- |\n` + P.map(([p, a]) => `| ${p} | ${a.length} | ${a.slice(0, 4).join(', ')} |`).join('\n') + `\n\n${P[0][0]}, ${P[1][0]} and ${P[2][0]} cover ${P[0][1].length + P[1][1].length + P[2][1].length} of the ${n} words, so test those three pairs before anything else.\n\n`;
  body += `## Where does the double letter go?\n\n| Position | Words | Examples |\n| --- | --- | --- |\n` + posSorted.map(([p, a]) => `| ${name[p][0].toUpperCase() + name[p].slice(1)} | ${a.length} | ${a.slice(0, 4).join(', ')} |`).join('\n') + '\n\n';
  body += `## Full list by double letter\n\n` + P.map(([p, a]) => `### Words with ${p}\n\n${a.join(', ')}\n\n`).join('');
  body += `## How to spot a double letter in Wordle\n\n- **Guess the pair when you are stuck.** If you have three or four green letters and no new letter fits the gap, try repeating one you already have.\n- **Read the colours carefully.** If you guess a word with two of the same letter and only one turns green or yellow, the answer has just one of them. If both light up, it has at least two.\n- **Do not open with one.** A first guess with five different letters tests more. See the [best Wordle starting words](/best-wordle-starting-words/).\n- **Repeats are not always side by side.** Counting words such as ${rep.filter(w => !/(.)\1/.test(w)).slice(0, 3).join(', ')}, where the repeated letter is split up, ${rep.length.toLocaleString('en-US')} of our ${all.length.toLocaleString('en-US')} words (about ${rp}%) use a letter more than once.\n\nYou can enter your clues into the [Wordle helper](/wordle-helper/) to filter the options, or check the lists of [5-letter words ending in Y](/5-letter-words-ending-in-y/) and [ending in L](/5-letter-words-ending-in-l/), where double letters turn up often.\n`;
  page('5-letter-words-with-double-letters', {title: `5 Letter Words With Double Letters: ${n} Words`, listTitle: 'Double letters', description: `All ${n} common five-letter words with double letters, grouped by pair (LL, EE, OO, SS) and position, with the most common first. Useful for Wordle.`, category: 'Word lists', order,
    answer: `Common five-letter words with double letters include ${list.slice(0, 8).join(', ')}. This page lists ${n} from a standard English dictionary. The most frequent pairs are ${P.slice(0, 4).map(([p, a]) => `${p} (${a.length} words)`).join(', ')}, and the pair sits in the ${name[posSorted[0][0]]} spots most often.`, date: today,
    faq: [['Can Wordle answers have double letters?', 'Yes. Wordle answers can repeat a letter, either side by side or split apart, and the game does not warn you. If you have ruled out most new letters, consider a repeat.'],
      ['What is the most common double letter in 5-letter words?', `${P[0][0]}, with ${P[0][1].length} words in our common-word list, followed by ${P[1][0]} with ${P[1][1].length} and ${P[2][0]} with ${P[2][1].length}.`],
      ['How does Wordle colour a guess with double letters?', 'Each tile is coloured on its own. If the answer has the letter once and you guess it twice, only one tile turns green or yellow and the other stays grey.'],
      ['What 5-letter words end in a double letter?', `From this list: ${pos[4].slice(0, 10).join(', ')}.`]], ...img('Letter tiles spelling five-letter words, word list for words with double letters')}, body);
}

function four(L, order) {
  const list = pick(4, w => w.startsWith(L.toLowerCase())), n = list.length, lo = L.toLowerCase();
  const g = by(list, w => w[1]), ks = Object.keys(g).sort(), bigKs = [...ks].sort((a, b) => g[b].length - g[a].length);
  const uniq = list.filter(w => new Set(w).size === 4), E = by(list, w => w[3]), eks = Object.keys(E).sort((a, b) => E[b].length - E[a].length);
  const sc = list.map(w => ({w, ...score(w)})).sort((a, b) => b.s - a.s || a.w.localeCompare(b.w)), top = sc.filter(x => !x.blank).slice(0, 10);
  const ties = top.filter(x => x.s === top[0].s).map(x => x.w);
  const vow = list.filter(w => [...w].filter(c => 'AEIOU'.includes(c)).length >= 3), dl = list.filter(w => /(.)\1/.test(w));
  let body = `These ${n} common four-letter words start with ${L}. The most widely used come first, so start at the top if you are stuck on a puzzle.\n\n` + mono(list);
  body += `## ${L} words grouped by second letter\n\nThe most common second letter is ${bigKs[0]} (${g[bigKs[0]].length} words), then ${bigKs[1]} (${g[bigKs[1]].length}) and ${bigKs[2]} (${g[bigKs[2]].length}).\n\n` + ks.map(k => `### Starting with ${L}${k}\n\n${g[k].join(', ')}\n\n`).join('');
  body += `## 4-letter ${L} words by last letter\n\n| Last letter | Words | List |\n| --- | --- | --- |\n` + eks.filter(k => E[k].length > 1).map(k => `| ${k} | ${E[k].length} | ${E[k].slice(0, 12).join(', ')}${E[k].length > 12 ? ', ...' : ''} |`).join('\n') + '\n\n';
  body += `## Highest-scoring 4-letter ${L} words in Scrabble\n\nFace value of the English tiles, before any bonus squares.\n\n| Word | Points |\n| --- | --- |\n` + top.map(x => `| ${x.w} | ${x.s} |`).join('\n') + '\n\n';
  const bl = sc.filter(x => x.blank); if (bl.length) body += `${bl.map(x => x.w).join(', ')} ${bl.length > 1 ? 'are' : 'is'} left out of the table because the bag does not hold enough of one letter to spell ${bl.length > 1 ? 'them' : 'it'} without a blank.\n\n`;
  body += L === 'A' ? `## ${L} words with three vowels\n\nGood for clearing a rack full of vowels: ${vow.join(', ')}.\n\n` : `## ${L} words with a double letter\n\nEasy to miss in a crossword or word grid: ${dl.join(', ')}.\n\n`;
  // short letters (I, J, K...) also get the next tiers of the same dictionary package
  const rare = n < 40 ? [...new Set(['40', '50', '55'].flatMap(t => WL['english/' + t]))].filter(w => w.length === 4 && w[0] === lo && /^[a-z]+$/.test(w) && !dict.has(w) && !BLOCK.has(w) && !RARE_BLOCK.has(w)).sort().map(w => w.toUpperCase()) : [];
  if (rare.length) body += `## Less common 4-letter ${L} words\n\nThese ${rare.length} come from the rarer sections of the same dictionary. They are handy for crosswords and Scrabble, but a daily puzzle is less likely to use them: ${rare.join(', ')}.\n\n`;
  // link to the neighbouring letters that already have a page (or are being generated in this run)
  const inRun = process.argv.slice(2).map(a => a.split(':')[0]);
  const has = c => inRun.includes(c) || fs.existsSync(new URL(`../sites/dailyanswers/content/4-letter-words-starting-with-${c.toLowerCase()}.md`, import.meta.url));
  const AZ = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', i0 = AZ.indexOf(L), other = [AZ[i0 + 1], AZ[i0 - 1], 'A', 'B'].find(c => c && c !== L && has(c));
  body += `## How to use this list\n\n- **Crosswords:** use the second-letter groups when a crossing word gives you that square.\n- **Scrabble and similar games:** check the last-letter table to find a word that hooks onto the board. Always confirm a word in the dictionary your game uses.\n- **Four-letter daily puzzles:** open with a word that has four different letters, such as ${uniq.slice(0, 4).join(', ')}.\n\nNext: [4-letter words starting with ${other}](/4-letter-words-starting-with-${other.toLowerCase()}/), or move up a size with [5-letter words starting with ${L}](/5-letter-words-starting-with-${lo}/). Playing Wordle? The [Wordle helper](/wordle-helper/) filters five-letter words by your clues.\n`;
  page(`4-letter-words-starting-with-${lo}`, {title: `4 Letter Words Starting With ${L}: ${n} Common Words`, listTitle: `4 letters: ${L}`, description: `${n} common four-letter words that start with ${L}, most used first, grouped by second and last letter, plus the top Scrabble scores. For crosswords and word games.`, category: 'Word lists', order,
    answer: `Common four-letter words starting with ${L} include ${list.slice(0, 10).join(', ')}. This page lists ${n} from a standard English dictionary, most common first, then groups them by second letter and last letter. ${ties.length > 1 ? `The highest Scrabble score in the list is ${top[0].s} points, shared by ${ties.join(', ')}` : `The highest Scrabble score in the list is ${top[0].w} at ${top[0].s} points`}.`, date: today,
    faq: [[`How many 4-letter words start with ${L}?`, `This page lists ${n} common ones. Full Scrabble dictionaries allow many more, but most of the extras are rare words you seldom see outside word games.`],
      [`What are the most common 4-letter words starting with ${L}?`, `The most common are ${list.slice(0, 6).join(', ')}.`],
      [`What 4-letter words start with ${L} and end in E?`, `From this list: ${E.E.slice(0, 12).join(', ')}.`],
      [`What is the best 4-letter ${L} word for Scrabble?`, ties.length > 1 ? `By tile value, ${ties.join(', ')} all score ${top[0].s} points. Bonus squares can change which word is best on your turn.` : `By tile value, ${top[0].w} scores ${top[0].s} points, followed by ${top[1].w} with ${top[1].s} and ${top[2].w} with ${top[2].s}. Bonus squares can change which word is best on your turn.`]], ...img(`Letter tiles on a table, list of 4-letter words starting with ${L}`)}, body);
}
for (const a of process.argv.slice(2)) { const [t, o] = a.split(':'); t === 'double' ? dbl(+o) : four(t, +o); }
