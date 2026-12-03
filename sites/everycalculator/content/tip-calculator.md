---
title: 'Tip Calculator: Tip and Split the Bill'
listTitle: Tip calculator
description: Work out the tip and each person's share of a restaurant bill in seconds. Choose 15, 18, 20 or a custom tip percentage.
category: Money
featured: true
order: 6
appCategory: UtilitiesApplication
answer: Multiply the bill by the tip percentage and divide by 100 to get the tip, add it to the bill, then divide by the number of people. On a $84 bill, a 20% tip is $16.80, so the total is $100.80, or $25.20 each for four people.
type: tool
date: 2026-12-01
faq:
- q: How much should I tip at a restaurant in the US?
  a: 15% to 20% of the pre-tax bill is the usual range for table service, with 20% common for good service.
- q: Should I tip on the total before or after tax?
  a: Etiquette guides usually say before tax, but tipping on the total is common and only adds a little.
- q: How do I split a bill with a tip?
  a: Add the tip to the bill, then divide the total by the number of people. The calculator above does both steps.
---

<div class="tool">
<div class="row"><label>Bill amount<input id="b" type="number" value="84"></label><label>Tip %<input id="t" type="number" value="20"></label><label>People<input id="p" type="number" value="4" min="1"></label></div><div class="result" id="out"></div></div>
<script>function n(id){return parseFloat(document.getElementById(id).value)||0}function f(x,d){return x.toLocaleString("en-US",{minimumFractionDigits:d??2,maximumFractionDigits:d??2})}
function c(){var b=n("b"),t=b*n("t")/100,p=Math.max(1,n("p"));document.getElementById("out").innerHTML="Each person pays<span class=big>"+f((b+t)/p)+"</span>Tip "+f(t)+" · Total "+f(b+t)}
document.querySelectorAll(".tool input").forEach(function(i){i.addEventListener("input",c)});c();</script>

## Tipping shortcut

For 20%, move the decimal point one place left and double it: on a 64 bill, 6.40 × 2 = 12.80. For 15%, take 10% and add half of it again.
