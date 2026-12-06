// Generates "5 letter words ending in X" pages from real dictionary packages.
// usage: node seed/words_ending.mjs E Y T
import {words} from '../node_modules/popular-english-words/index.js';
import {createRequire} from 'module';
import fs from 'fs';
const require = createRequire(import.meta.url);
const WL = require('wordlist-english');
const dict = new Set([...WL['english/10'], ...WL['english/20'], ...WL['english/35']]);
const pop = words.getMostPopular(1e7);
const seen = new Set();
const BLOCK = new Set(['pussy','horny','booby','sissy','kinky','bitch','butch','hussy','slutty','penis','semen','sperm','dildo','whore','tramp','crude','pubic','titty','booze','lynch','prick','spank','chink']);
const w5 = pop.filter(w => /^[a-z]{5}$/.test(w) && dict.has(w) && !BLOCK.has(w) && !seen.has(w) && seen.add(w)).map(w => w.toUpperCase());
const CAP = 240, today = process.env.TODAY || new Date().toISOString().slice(0, 10);
const letters = process.argv.slice(2);
let order = Number(process.env.ORDER || 230);
const notes = {
  E: 'Silent E endings are very common, second only to plural S endings, so E is a strong letter to test in the last position early.',
  Y: 'Many of these end in -LY, -RY or -TY, and Y often acts as the only vowel sound at the end.',
  T: 'Common endings include -ST, -NT, -HT and -RT, so pair the T with one of those consonants when you guess.',
  H: 'Almost every word here ends in a two-letter pair: -CH, -SH, -TH or -GH. If H is green in the fifth spot, test C, S and T in the fourth spot first.',
  K: 'Most of these end in -CK, -NK, -AK or -RK, so the fourth letter is usually C, N, A or R.',
  L: 'Many of these end in -AL, -EL or -LL, so a vowel or a second L is the usual partner in the fourth spot.',
  R: 'Most of these end in -ER, with -AR, -OR and -IR far behind, so E is the first letter to test in the fourth spot.',
  S: 'Many words ending in S are plurals or verb forms of four-letter words (TIMES, LOOKS). Wordle rarely uses those as answers, so the words with five different letters and the non-plural endings like -SS and -US are better bets.'
};
const extraFaq = {
  E: {q: 'What are the most common last letters in 5-letter words?', a: 'In our common-word list, E is the most frequent final letter, ahead of S, Y and T.'},
  Y: {q: 'What 5-letter words end in LY?', a: null},
  T: {q: 'What 5-letter words end in ST?', a: null},
  H: {q: 'What 5-letter words end in CH?', a: null},
  K: {q: 'What 5-letter words end in CK?', a: null},
  L: {q: 'What 5-letter words end in AL?', a: null},
  R: {q: 'What 5-letter words end in ER?', a: null},
  S: {q: 'What 5-letter words end in SS?', a: null}
};
for (const L of letters) {
  const all = w5.filter(w => w.endsWith(L));
  const list = all.slice(0, CAP);
  const n = list.length;
  const uniq = list.filter(w => new Set(w).size === 5);
  const byStart = {};
  for (const w of list) (byStart[w[0]] ||= []).push(w);
  const ex = extraFaq[L];
  if (L === 'Y') ex.a = `From this list: ${list.filter(w => w.endsWith('LY')).slice(0, 10).join(', ')}.`;
  if (L === 'T') ex.a = `From this list: ${list.filter(w => w.endsWith('ST')).slice(0, 10).join(', ')}.`;
  for (const [K, end] of [['H', 'CH'], ['K', 'CK'], ['L', 'AL'], ['R', 'ER'], ['S', 'SS']]) if (L === K) ex.a = `From this list: ${list.filter(w => w.endsWith(end)).slice(0, 10).join(', ')}.`;
  if (L === 'E') {
    const counts = {};
    for (const w of w5) counts[w[4]] = (counts[w[4]] || 0) + 1;
    const top = Object.entries(counts).sort((a, b) => b[1] - a[1]).slice(0, 4).map(x => x[0]);
    ex.a = `In our common-word list of ${w5.length.toLocaleString('en-US')} five-letter words, the most frequent final letters are ${top.join(', ')}, in that order.`;
  }
  const lower = L.toLowerCase();
  const fm = [
    '---',
    `title: '5 Letter Words Ending in ${L}: ${n} Common Words'`,
    `listTitle: Ending in ${L}`,
    `description: A list of ${n} common five-letter words that end in ${L}, most common first, grouped by first letter. Handy for Wordle when you know the last letter.`,
    'category: Word lists',
    `order: ${order++}`,
    `answer: Common five-letter words ending in ${L} include ${list.slice(0, 8).join(', ')}. The full list below has ${n} words from a standard English dictionary, sorted with the most common first and grouped by first letter.`,
    `date: ${today}`,
    'faq:',
    `- q: How many 5-letter words end in ${L}?`,
    `  a: This page lists ${n} common five-letter words ending in ${L}. Full Scrabble dictionaries include more, but most extra entries are rare words that Wordle does not use as answers.`,
    `- q: What are the most common 5-letter words ending in ${L}?`,
    `  a: The most common are ${list.slice(0, 6).join(', ')}.`,
    `- q: Which 5-letter words ending in ${L} are good Wordle guesses?`,
    `  a: 'Words with five different letters test the most letters at once. From this list: ${uniq.slice(0, 8).join(', ')}.'`,
    `- q: ${ex.q}`,
    `  a: '${ex.a}'`,
    'image: /images/5-letter-words.webp',
    `imageAlt: Letter tiles spelling five-letter words, word list for words ending in ${L}`,
    'imageW: 1200',
    'imageH: 675',
    '---',
    ''
  ].join('\n');
  let body = `<p class="mono" style="word-spacing:12px;line-height:2.1;font-size:17px">${list.join(' ')}</p>\n\n`;
  body += `## Words ending in ${L} by first letter\n\n${notes[L]}\n\n`;
  for (const k of Object.keys(byStart).sort()) body += `### Starting with ${k}\n\n${byStart[k].join(', ')}\n\n`;
  body += `## Ending in ${L} with five different letters\n\n${uniq.join(', ')}\n\n`;
  body += `## How to use this list\n\nIf your Wordle clue shows ${L} in green in the fifth spot, scan the groups above for words that also fit your yellow letters. Combine it with a starting letter from our lists of [5-letter words starting with S](/5-letter-words-starting-with-s/) or [starting with C](/5-letter-words-starting-with-c/), see the [best Wordle starting words](/best-wordle-starting-words/), or enter every clue into the [Wordle helper](/wordle-helper/) to filter automatically.\n`;
  const f = `sites/dailyanswers/content/5-letter-words-ending-in-${lower}.md`;
  if (fs.existsSync(f)) { console.log('exists', f); continue; }
  fs.writeFileSync(f, fm + '\n' + body);
  console.log(f, n, 'of', all.length);
}
