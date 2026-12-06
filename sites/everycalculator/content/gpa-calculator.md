---
title: 'GPA Calculator: Semester and Cumulative GPA (4.0 Scale)'
listTitle: GPA calculator
description: Work out your semester GPA from letter grades and credit hours on the 4.0 scale, then combine it with your current GPA to see your new cumulative GPA.
category: Everyday
order: 15
appCategory: EducationalApplication
answer: "GPA is the credit-weighted average of your grade points. Multiply each course's grade points (A = 4.0, B = 3.0, C = 2.0, D = 1.0, F = 0) by its credit hours, add the results, and divide by total credits. An A in a 3-credit class, a B+ in a 4-credit class and a B in a 3-credit class give 34.2 ÷ 10 = 3.42."
type: tool
date: 2026-12-06
faq:
- q: How do I calculate my GPA?
  a: For each class, multiply the grade points by the credit hours to get quality points. Add up the quality points and divide by the total credit hours you attempted.
- q: How do I calculate my cumulative GPA?
  a: Multiply your current GPA by the credits it covers to get your past quality points, add this semester's quality points, then divide by all credits together. A 3.20 over 30 credits plus a 3.60 semester over 15 credits gives (96 + 54) ÷ 45 = 3.33.
- q: Is an A+ worth 4.0 or 4.3?
  a: It depends on the school. Many US colleges cap an A+ at 4.0, while some award 4.3. Check your registrar's grading policy and pick the matching option in the calculator.
- q: Do pass/fail classes count toward GPA?
  a: Usually not. Pass/fail, audited and withdrawn classes normally earn credit without grade points, so leave them out. A failed graded class (F) does count, at 0 points.
- q: What is a weighted GPA?
  a: Some high schools add extra points for honors, AP or IB classes, often 0.5 or 1.0 on top of the normal value. This calculator gives the standard unweighted GPA; ask your school how it weights grades.
---

<div class="tool" id="gpa">
<div id="rows"></div>
<p><button type="button" id="add">Add a class</button></p>
<div class="row"><label>A+ is worth<select id="ap"><option value="4">4.0</option><option value="4.3">4.3</option></select></label><label>Current GPA (optional)<input id="cg" type="number" step="0.01" min="0" max="4.3" placeholder="e.g. 3.20"></label><label>Credits so far (optional)<input id="cc" type="number" step="1" min="0" placeholder="e.g. 30"></label></div>
<div class="result" id="out"></div></div>
<script>
var GPA_POINTS={"A":4,"A-":3.7,"B+":3.3,"B":3,"B-":2.7,"C+":2.3,"C":2,"C-":1.7,"D+":1.3,"D":1,"D-":0.7,"F":0};
function gpaPoints(g,aPlus){return g==="A+"?(aPlus||4):GPA_POINTS[g]}
function gpaCalc(rows,aPlus){var q=0,cr=0;rows.forEach(function(r){var p=gpaPoints(r.g,aPlus),c=+r.c;if(p===undefined||!(c>0))return;q+=p*c;cr+=c});return{quality:Math.round(q*100)/100,credits:cr,gpa:cr?q/cr:0}}
function gpaCumulative(curGpa,curCr,sem){var pq=(+curGpa||0)*(+curCr||0),tc=(+curCr||0)+sem.credits;return tc?(pq+sem.quality)/tc:0}
function gpaFmt(x){return (Math.round(x*100)/100).toFixed(2)}
(function(){var $=function(i){return document.getElementById(i)},G=["A+","A","A-","B+","B","B-","C+","C","C-","D+","D","D-","F"];
function addRow(g,c){var d=document.createElement("div");d.className="row gr";d.innerHTML='<label>Class<input type="text" placeholder="Class name (optional)"></label><label>Grade<select>'+G.map(function(x){return"<option"+(x===g?" selected":"")+">"+x+"</option>"}).join("")+'</select></label><label>Credits<input type="number" min="0" step="0.5" value="'+c+'"></label>';$("rows").appendChild(d);d.querySelectorAll("input,select").forEach(function(i){i.addEventListener("input",calc)})}
function calc(){var rows=[].map.call(document.querySelectorAll("#rows .gr"),function(d){return{g:d.querySelector("select").value,c:d.querySelectorAll("input")[1].value}}),ap=+$("ap").value,s=gpaCalc(rows,ap),o=$("out");
if(!s.credits){o.innerHTML="Enter credit hours for at least one class.";return}
var h="Semester GPA<span class=big>"+gpaFmt(s.gpa)+"</span>"+s.quality+" quality points ÷ "+s.credits+" credits";
if($("cg").value!==""&&+$("cc").value>0)h+="<br>New cumulative GPA: <b>"+gpaFmt(gpaCumulative($("cg").value,$("cc").value,s))+"</b> over "+(+$("cc").value+s.credits)+" credits";o.innerHTML=h}
[["A",3],["B+",4],["B",3],["A-",3]].forEach(function(r){addRow(r[0],r[1])});
$("add").addEventListener("click",function(){addRow("B",3);calc()});["ap","cg","cc"].forEach(function(i){$(i).addEventListener("input",calc)});calc()})();
</script>

## How to use the GPA calculator

1. For each class, choose the **letter grade** and enter the **credit hours** (often 3 or 4). Add rows with **Add a class**. Set credits to 0 to leave a class out.
2. Choose whether your school counts an **A+** as 4.0 or 4.3.
3. To see your new overall GPA, enter your **current GPA** and the **credits** it covers.

## Grade points on the 4.0 scale

| Letter grade | Grade points |
| --- | --- |
| A+ | 4.0 (4.3 at some schools) |
| A | 4.0 |
| A- | 3.7 |
| B+ | 3.3 |
| B | 3.0 |
| B- | 2.7 |
| C+ | 2.3 |
| C | 2.0 |
| C- | 1.7 |
| D+ | 1.3 |
| D | 1.0 |
| D- | 0.7 |
| F | 0.0 |

This is the most common US scale, but schools set their own. Some don't use minus grades or D+ and D-, so check your registrar's grading page if a value looks off.

## The GPA formula

GPA = total quality points ÷ total credit hours, where quality points = grade points × credit hours for each class.

### Worked example: one semester

| Class | Grade | Credits | Quality points |
| --- | --- | --- | --- |
| English | A | 3 | 4.0 × 3 = 12.0 |
| Biology | B+ | 4 | 3.3 × 4 = 13.2 |
| History | B | 3 | 3.0 × 3 = 9.0 |
| Statistics | A- | 3 | 3.7 × 3 = 11.1 |
| **Total** | | **13** | **45.3** |

Semester GPA = 45.3 ÷ 13 = **3.48**. Without the Statistics class it would be 34.2 ÷ 10 = 3.42.

### Worked example: cumulative GPA

You have a 3.20 GPA over 30 credits, and this semester you earned a 3.48 over 13 credits.

- Past quality points: 3.20 × 30 = 96.0
- New quality points: 45.3
- Cumulative GPA = (96.0 + 45.3) ÷ (30 + 13) = 141.3 ÷ 43 = **3.29**

## How much can one semester raise my GPA?

The more credits you already have, the less one semester moves the average. A perfect 4.0 over 15 credits lifts a 3.00 GPA built on 30 credits to 3.33, but the same semester only lifts a 3.00 over 90 credits to 3.14. The sooner you improve, the bigger the effect.

For a quick percentage of a score, such as a test mark, use the [percentage calculator](/percentage-calculator/). To count the days left until finals or graduation, try the [date difference calculator](/date-difference-calculator/).
