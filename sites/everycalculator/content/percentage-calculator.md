---
title: "Percentage Calculator: Percent Of, Change and Difference"
listTitle: "Percentage calculator"
description: "Three percentage calculators in one: what is X% of Y, X is what percent of Y, and percentage increase or decrease between two numbers, with the formulas."
category: Everyday
featured: true
order: 2
appCategory: UtilitiesApplication
answer: "To find X% of Y, multiply Y by X and divide by 100. To find what percent X is of Y, divide X by Y and multiply by 100. Percentage change is (new minus old) divided by old, times 100."
faq:
  - q: "How do I calculate 20% of a number?"
    a: "Multiply the number by 0.20. For example, 20% of 250 is 250 × 0.20 = 50."
  - q: "How do I calculate percentage increase?"
    a: "Subtract the old value from the new value, divide by the old value and multiply by 100."
type: tool
date: 2026-12-01
---

<div class="tool">
<label>What is X% of Y?</label><div class="row"><input id="a1" type="number" value="15" aria-label="Percent"><input id="a2" type="number" value="200" aria-label="Of number"></div><div class="result" id="r1"></div>
<label style="margin-top:24px">X is what percent of Y?</label><div class="row"><input id="b1" type="number" value="45" aria-label="Value"><input id="b2" type="number" value="60" aria-label="Total"></div><div class="result" id="r2"></div>
<label style="margin-top:24px">Percentage change from X to Y</label><div class="row"><input id="c1" type="number" value="80" aria-label="Old value"><input id="c2" type="number" value="100" aria-label="New value"></div><div class="result" id="r3"></div></div>
<script>function n(id){return parseFloat(document.getElementById(id).value)||0}function f(x,d){return x.toLocaleString("en-US",{minimumFractionDigits:d??2,maximumFractionDigits:d??2})}
function c(){document.getElementById("r1").innerHTML="<span class=big>"+f(n("a1")*n("a2")/100)+"</span>";
var t=n("b2");document.getElementById("r2").innerHTML="<span class=big>"+(t?f(n("b1")/t*100)+"%":"–")+"</span>";
var o=n("c1"),ch=o?(n("c2")-o)/Math.abs(o)*100:0;document.getElementById("r3").innerHTML="<span class=big>"+(o?(ch>=0?"+":"")+f(ch)+"%":"–")+"</span>"+(o?(ch>=0?"Increase":"Decrease"):"")}
document.querySelectorAll(".tool input").forEach(function(i){i.addEventListener("input",c)});c();</script>

## Percentage formulas

| Question | Formula | Example |
| --- | --- | --- |
| What is X% of Y? | Y × X ÷ 100 | 15% of 200 = 30 |
| X is what % of Y? | X ÷ Y × 100 | 45 of 60 = 75% |
| % change from X to Y | (Y − X) ÷ X × 100 | 80 to 100 = +25% |

A common mistake: a 50% rise followed by a 50% fall does not bring you back to the start. 100 rises to 150, then falls to 75.
