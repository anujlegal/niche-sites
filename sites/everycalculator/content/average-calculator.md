---
title: 'Average Calculator: Mean, Median, Mode and Range'
listTitle: Average calculator
description: "Paste a list of numbers to get the mean, median, mode and range at once, plus the sum, count and a weighted average. With the formulas and worked examples."
category: Everyday
type: tool
appCategory: UtilitiesApplication
featured: true
order: 31
answer: "To find the average (mean), add all the numbers and divide by how many there are: 4, 8, 6, 5 and 7 add up to 30, and 30 divided by 5 is 6. The median is the middle value once the list is sorted, the mode is the value that appears most often, and the range is the largest minus the smallest."
date: 2026-12-19
faq:
- q: Is the average the same as the mean?
  a: "In everyday use, yes. When people say average they nearly always mean the arithmetic mean: the total divided by the count. Median and mode are other kinds of average, so a maths question may ask for a specific one."
- q: How do I find the median of an even number of values?
  a: "Sort the values and take the two in the middle, then find their mean. For 2, 4, 9 and 11 the middle pair is 4 and 9, so the median is 6.5."
- q: Can a list have more than one mode, or none?
  a: "Yes. If two values tie for the most appearances, both are modes. If every value appears only once, there is no mode, and the calculator says so."
- q: When should I use the median instead of the mean?
  a: "Use the median when a few very large or very small values would pull the mean away from a typical value, such as house prices or salaries. One 1,000,000 salary in a small group lifts the mean a lot but barely moves the median."
---

<div class="tool" id="avg">
<label>Numbers (separate with commas, spaces or new lines)<textarea id="nums" rows="4" style="width:100%;font:inherit;padding:10px;border:1px solid var(--line);border-radius:8px">4, 8, 6, 5, 7</textarea></label>
<div class="row"><label>Mode<select id="mode"><option value="plain">Simple average</option><option value="weighted">Weighted average</option></select></label><label>Decimal places<input id="dp" type="number" value="2" min="0" max="10" step="1"></label></div>
<label id="lw" style="display:none">Weights, one for each number, in the same order<textarea id="wts" rows="2" style="width:100%;font:inherit;padding:10px;border:1px solid var(--line);border-radius:8px">1, 1, 2, 2, 4</textarea></label>
<div class="result" id="out" aria-live="polite"></div></div>
<script>
var AV={
parse:function(s){return(String(s).match(/-?\d*\.?\d+(?:e[-+]?\d+)?/gi)||[]).map(Number).filter(isFinite)},
stats:function(a){var n=a.length;if(!n)return null;var s=a.slice().sort(function(x,y){return x-y}),sum=0,i;for(i=0;i<n;i++)sum+=s[i];
var med=n%2?s[(n-1)/2]:(s[n/2-1]+s[n/2])/2,c={},top=0;for(i=0;i<n;i++){c[s[i]]=(c[s[i]]||0)+1;if(c[s[i]]>top)top=c[s[i]]}
var modes=top>1?Object.keys(c).filter(function(k){return c[k]===top}).map(Number).sort(function(x,y){return x-y}):[];
return{n:n,sum:sum,mean:sum/n,median:med,modes:modes,modeCount:top,min:s[0],max:s[n-1],range:s[n-1]-s[0],sorted:s}},
weighted:function(a,w){if(!a.length||a.length!==w.length)return null;var t=0,ws=0;for(var i=0;i<a.length;i++){t+=a[i]*w[i];ws+=w[i]}return ws?t/ws:null}};
(function(){var $=function(i){return document.getElementById(i)};
function f(x){var d=Math.min(10,Math.max(0,parseInt($("dp").value)||0));return(+x.toFixed(d)).toLocaleString("en-US",{maximumFractionDigits:d})}
function run(){var a=AV.parse($("nums").value),w=$("mode").value==="weighted",o=$("out");$("lw").style.display=w?"":"none";
var s=AV.stats(a);if(!s){o.innerHTML="Enter at least one number.";return}
var h="";if(w){var ws=AV.parse($("wts").value),m=AV.weighted(a,ws);h=m===null?"<p>Enter one weight for each number ("+a.length+" numbers, "+ws.length+" weights), and make sure the weights do not add up to 0.</p>":"Weighted average<span class=big>"+f(m)+"</span>"}
else h="Mean (average)<span class=big>"+f(s.mean)+"</span>";
h+="Median "+f(s.median)+" · Mode "+(s.modes.length?s.modes.map(f).join(", ")+" (appears "+s.modeCount+" times)":"none, every value appears once")+"<br>Range "+f(s.range)+" (from "+f(s.min)+" to "+f(s.max)+") · Sum "+f(s.sum)+" · Count "+s.n;
if(s.n<=40)h+="<br><small>Sorted: "+s.sorted.map(f).join(", ")+"</small>";o.innerHTML=h}
["nums","wts","mode","dp"].forEach(function(i){$(i).addEventListener("input",run)});run()})();
</script>

## How to calculate the average

1. Add all the numbers together to get the **sum**.
2. Count how many numbers there are.
3. Divide the sum by the count.

**Mean = sum ÷ count**

For the test scores 72, 85, 90 and 81, the sum is 328 and there are 4 scores, so the mean is 328 ÷ 4 = 82.

## Mean, median, mode and range compared

| Measure | How to find it | 3, 7, 7, 9, 24 |
| --- | --- | --- |
| Mean | Sum ÷ count | 50 ÷ 5 = 10 |
| Median | Middle value after sorting | 7 |
| Mode | Most frequent value | 7 |
| Range | Largest minus smallest | 24 − 3 = 21 |

In that example the single 24 pulls the mean up to 10, while the median and mode stay at 7. That gap is a quick sign that the data is lopsided.

## How do you find the median?

Sort the numbers from smallest to largest. With an odd count, the median is the middle one: in 2, 5, 8, 10, 13 it is 8. With an even count, take the mean of the two middle values: in 2, 5, 8, 10 it is (5 + 8) ÷ 2 = 6.5.

## How does a weighted average work?

A weighted average counts some values more than others. Multiply each value by its weight, add the results, then divide by the total of the weights.

**Weighted average = (value₁ × weight₁ + value₂ × weight₂ + ...) ÷ (weight₁ + weight₂ + ...)**

Say homework scores 80 and counts for 20% of a grade, the midterm scores 70 and counts 30%, and the final scores 90 and counts 50%. That is (80 × 20 + 70 × 30 + 90 × 50) ÷ 100 = (1,600 + 2,100 + 4,500) ÷ 100 = 82. The simple mean of the three scores would be 80, so the heavier final lifts the result. For school grades on a 4.0 scale, the [GPA calculator](/gpa-calculator/) does this with credit hours as the weights.

## Tips for entering numbers

- You can paste a column straight from a spreadsheet. Commas, spaces, tabs and new lines all work as separators.
- Negative numbers and decimals are fine: -2.5, 3, 4.75.
- Do not type thousands separators inside a number. Write 1200, not 1,200, or the tool reads it as 1 and 200.

Need a share of a total instead? Try the [percentage calculator](/percentage-calculator/). To compare prices per unit, use the [unit price calculator](/unit-price-calculator/).
