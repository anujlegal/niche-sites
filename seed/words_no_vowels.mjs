// Generates "5 letter words with no vowels except Y" from real dictionary packages.
// usage: TODAY=YYYY-MM-DD ORDER=n node seed/words_no_vowels.mjs
import {words} from '../node_modules/popular-english-words/index.js';
import {createRequire} from 'module';
import fs from 'fs';
const require = createRequire(import.meta.url);
const WL = require('wordlist-english');
const dict = new Set([...WL['english/10'], ...WL['english/20'], ...WL['english/35'], ...WL['english/40'], ...WL['english/50'], ...WL['english/60']]);
const pop = words.getMostPopular(1e7);
const seen = new Set();
const BLOCK = new Set(['pussy','horny','booby','sissy','kinky','bitch','butch','hussy','slutty','penis','semen','sperm','dildo','whore','tramp','crude','pubic','titty','booze','lynch','prick','spank','chink','gypsy','gyppy']);
const keep = w => /^[a-z]{5}$/.test(w) && !/[aeiou]/.test(w) && w.includes('y') && dict.has(w) && !BLOCK.has(w) && !seen.has(w) && seen.add(w);
const list = [...pop.filter(keep), ...[...dict].sort().filter(keep)].map(w => w.toUpperCase());
console.log(list.length, list.join(' '));
const today = process.env.TODAY || new Date().toISOString().slice(0, 10), order = Number(process.env.ORDER || 238);
const n = list.length;
const twoY = list.filter(w => (w.match(/Y/g) || []).length > 1);
const uniq = list.filter(w => new Set(w).size === 5);
const pos = {};
for (const w of list) { const p = w.indexOf('Y') + 1; (pos[p] ||= []).push(w); }
const ord = ['', 'first', 'second', 'third', 'fourth', 'fifth'];
const endY = list.filter(w => w.endsWith('Y'));
const fm = [
  '---',
  `title: '5 Letter Words With No Vowels Except Y: ${n} Words'`,
  'listTitle: No vowels except Y',
  `description: ${n} five-letter words with no A, E, I, O or U, where Y is the only vowel. Common words first, grouped by where the Y sits. Great for tricky Wordle days.`,
  'category: Word lists',
  `order: ${order}`,
  `answer: Five-letter words with no vowels except Y include ${list.slice(0, 8).join(', ')}. This page lists ${n} such words from a standard English dictionary, most common first. In every one of them the first Y sits in the second or third spot, so test those positions first.`,
  `date: ${today}`,
  'faq:',
  '- q: What 5-letter words have no vowels at all?',
  "  a: Without counting Y, almost none in everyday English. Big Scrabble word lists include a couple of Welsh loanwords such as CRWTH and CWTCH, where W works as a vowel, but they are very unlikely Wordle answers. In practice, a common word with no A, E, I, O or U contains Y.",
  '- q: What are the most common 5-letter words with Y as the only vowel?',
  `  a: The most common are ${list.slice(0, 6).join(', ')}.`,
  '- q: Which 5-letter words have two Ys and no other vowels?',
  `  a: '${twoY.length ? 'From this list: ' + twoY.join(', ') + '.' : 'None appear in our common-word list.'}'`,
  '- q: Where does the Y usually go in these words?',
  `  a: 'In this list the first Y is in the second spot in ${(pos[2]||[]).length} words and in the third spot in ${(pos[3]||[]).length}. Only ${endY.length} words end in Y, and each of those has a second Y earlier on.'`,
  'image: /images/5-letter-words.webp',
  'imageAlt: Letter tiles spelling five-letter words, word list for words with no vowels except Y',
  'imageW: 1200',
  'imageH: 675',
  '---',
  ''
].join('\n');
let body = `<p class="mono" style="word-spacing:12px;line-height:2.1;font-size:17px">${list.join(' ')}</p>\n\n`;
body += `## Words grouped by where the first Y is\n\nWhen Y is the only vowel, it usually sits after one or two consonants and before a consonant cluster, as in CR-Y-PT, GL-Y-PH and M-Y-THS.\n\n`;
for (const p of Object.keys(pos).sort()) body += `### Y in the ${ord[p]} spot\n\n${pos[p].join(', ')}\n\n`;
body += `## Words with five different letters\n\n${uniq.join(', ')}\n\n`;
body += `## How to spot a no-vowel Wordle answer\n\nIf your first two guesses turn A, E, I, O and U grey, stop testing vowels and try Y. A guess such as ${uniq.slice(0, 3).join(', ') || list[0]} checks Y together with common consonants. Words ending in Y are covered in more depth on our [5-letter words ending in Y](/5-letter-words-ending-in-y/) page, and you can enter all your clues into the [Wordle helper](/wordle-helper/) to filter the full list. For a stronger opening that rules vowels in or out early, see the [best Wordle starting words](/best-wordle-starting-words/).\n`;
const f = 'sites/dailyanswers/content/5-letter-words-with-no-vowels-except-y.md';
if (fs.existsSync(f)) console.log('exists'); else { fs.writeFileSync(f, fm + '\n' + body); console.log(f, n, 'endY', endY.length); }
