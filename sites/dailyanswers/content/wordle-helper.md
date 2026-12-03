---
title: "Wordle Helper: Find Possible Answers From Your Clues"
listTitle: "Wordle helper"
description: "Enter your green, yellow and grey letters and see every matching five-letter word, most common first. A free word finder for Wordle and similar games."
category: "Tools"
type: "tool"
featured: true
order: 1
appCategory: "GameApplication"
answer: "Type green letters in their boxes, yellow letters in the yellow field (and under the positions where they were yellow), and grey letters in the grey field. The list updates instantly with every common five-letter word that still fits, most likely first."
faq:
  - q: "Does this tool show today's answer?"
    a: "No. It lists the words that fit your clues, so you still solve the puzzle yourself."
  - q: "Why are some words missing?"
    a: "The list uses about 3,500 common English five-letter words, which covers the kind of words daily puzzles use. Very rare words are left out."

date: 2026-12-01
---

<div class="tool" id="wh">
<label>Green letters (known position)</label><div class="row" style="grid-template-columns:repeat(5,1fr)"><input id="g0" maxlength="1" aria-label="Green letter 1" style="text-align:center;text-transform:uppercase;font-size:22px"><input id="g1" maxlength="1" aria-label="Green letter 2" style="text-align:center;text-transform:uppercase;font-size:22px"><input id="g2" maxlength="1" aria-label="Green letter 3" style="text-align:center;text-transform:uppercase;font-size:22px"><input id="g3" maxlength="1" aria-label="Green letter 4" style="text-align:center;text-transform:uppercase;font-size:22px"><input id="g4" maxlength="1" aria-label="Green letter 5" style="text-align:center;text-transform:uppercase;font-size:22px"></div>
<label>Yellow letters (in the word, wrong spot)</label><input id="y" placeholder="e.g. ra">
<div class="row" style="grid-template-columns:repeat(5,1fr);margin-top:6px"><input id="n0" aria-label="Yellow letters not in position 1" placeholder="not here" style="font-size:14px"><input id="n1" aria-label="Yellow letters not in position 2" placeholder="not here" style="font-size:14px"><input id="n2" aria-label="Yellow letters not in position 3" placeholder="not here" style="font-size:14px"><input id="n3" aria-label="Yellow letters not in position 4" placeholder="not here" style="font-size:14px"><input id="n4" aria-label="Yellow letters not in position 5" placeholder="not here" style="font-size:14px"></div>
<label>Grey letters (not in the word)</label><input id="x" placeholder="e.g. stoe">
<div class="result" id="res"></div></div>
<script src="/words5.js"></script><script src="/helper.js" defer></script>
## How to use it well

1. **Start with a strong first guess** that covers common letters. See our [best starting words](/best-wordle-starting-words/).
2. **Enter every clue**, including where each yellow letter was not. That is what cuts the list fastest.
3. **Pick a guess that splits the list**, not just a possible answer, when many options remain.
