---
title: 'Pregnancy Due Date Calculator: Last Period, IVF or Conception'
listTitle: Pregnancy due date
description: "Work out your due date from your last period, cycle length, conception date or IVF transfer. See how many weeks pregnant you are and your 37 to 42 week window."
category: Everyday
type: tool
appCategory: HealthApplication
featured: true
order: 26
answer: "To estimate a due date, add 280 days (40 weeks) to the first day of your last period. If your cycle is longer or shorter than 28 days, add or subtract the difference. For example, a last period that began on 1 December 2026 gives a due date of 7 September 2027. An early ultrasound scan can give a more accurate date."
date: 2026-12-17
faq:
- q: How many weeks pregnant am I?
  a: "Count the weeks from the first day of your last period, not from conception. That means you are already counted as about two weeks pregnant at conception. The calculator shows your weeks and days as of today."
- q: What if I do not know the date of my last period?
  a: "Use the conception or IVF option if you know that date. If not, tell your midwife or doctor. A dating scan measures the baby to estimate how far along you are."
- q: Should I change my due date after a scan?
  a: "Use the date your midwife or doctor gives you. They compare the scan with your period dates and decide whether the difference is big enough to change it."
- q: How is an IVF due date worked out?
  a: "Count 261 days from the transfer of a day 5 embryo, 263 days for day 3, or 260 days for day 6. Cycle length does not matter, because the embryo's age is known."
sources:
- title: 'NHS: Pregnancy due date calculator (reviewed Aug 2024)'
  url: https://www.nhs.uk/pregnancy/finding-out/due-date-calculator/
- title: 'March of Dimes: Calculating your due date (checked Dec 2026)'
  url: https://www.marchofdimes.org/pregnancy/calculating-your-due-date.aspx
- title: 'Perinatology.com: Due date calculator and methods (medically reviewed Oct 2026)'
  url: https://perinatology.com/calculators/Due-Date.htm
---

<div class="tool" id="due">
<div class="row"><label>Calculate from<select id="how"><option value="lmp">First day of last period</option><option value="con">Conception date</option><option value="d5">IVF transfer, day 5 embryo</option><option value="d3">IVF transfer, day 3 embryo</option><option value="d6">IVF transfer, day 6 embryo</option><option value="due">A due date I already have</option></select></label><label>Date<input id="dt" type="date"></label><label id="lc">Cycle length (days)<input id="c" type="number" value="28" min="20" max="45" step="1"></label></div>
<div class="result" id="out" aria-live="polite"></div></div>
<script>
var DD={day:864e5,
parse:function(v){var p=v.split("-").map(Number);return Date.UTC(p[0],p[1]-1,p[2])},
due:function(how,d,cycle){return d+DD.day*(how==="lmp"?280+(cycle-28):how==="con"?266:how==="d3"?263:how==="d5"?261:how==="d6"?260:0)},
age:function(due,t){return 280-Math.round((due-t)/DD.day)},
at:function(due,weeks){return due+DD.day*(weeks*7-280)}};
(function(){var $=function(i){return document.getElementById(i)};
function today(){var n=new Date();return Date.UTC(n.getFullYear(),n.getMonth(),n.getDate())}
function long(d){return new Date(d).toLocaleDateString("en-GB",{weekday:"long",day:"numeric",month:"long",year:"numeric",timeZone:"UTC"})}
function s(n,w){return n+" "+w+(n===1?"":"s")}
function run(){var h=$("how").value,v=$("dt").value,o=$("out");$("lc").style.display=h==="lmp"?"":"none";
if(!/^\d{4}-/.test(v)||+v.slice(0,4)<1900){o.textContent="Pick a date to see the estimate.";return}
var c=parseInt($("c").value,10);if(h==="lmp"&&!(c>=20&&c<=45)){o.textContent="Enter a cycle length from 20 to 45 days.";return}
var due=DD.due(h,DD.parse(v),c),t=today(),a=DD.age(due,t),left=Math.round((due-t)/DD.day),m="";
if(a>=0&&a<=301)m="Today you are "+s(Math.floor(a/7),"week")+" and "+s(a%7,"day")+" pregnant"+(left>0?", with "+s(left,"day")+" to go.":left===0?". Today is the due date.":", "+s(-left,"day")+" past the due date.")+"<br>";
else if(a<0)m="This date is in the future, so treat it as planning only.<br>";
o.innerHTML="Estimated due date<span class=big>"+long(due)+"</span>"+m+"12 weeks: "+long(DD.at(due,12))+"<br>37 weeks: "+long(DD.at(due,37))+"<br>42 weeks: "+long(DD.at(due,42))}
var d=new Date(today()-56*DD.day);$("dt").value=d.toISOString().slice(0,10);
document.querySelectorAll("#due input,#due select").forEach(function(i){i.addEventListener("input",run)});run()})();
</script>

The tool opens with an example date, so change it to your own. Nothing you enter is saved or sent anywhere. This is an estimate and does not replace advice from your midwife or doctor.

## How is a due date calculated?

Pregnancy is counted from the first day of the last period, because most people know that date better than the day they conceived. March of Dimes gives the usual length as 280 days, or 40 weeks.

**Due date = first day of last period + 280 days + (cycle length − 28)**

**Example:** your last period began on 1 December 2026.

| Cycle length | Estimated due date |
| --- | --- |
| 24 days | 3 September 2027 |
| 26 days | 5 September 2027 |
| 28 days | 7 September 2027 |
| 30 days | 9 September 2027 |
| 32 days | 11 September 2027 |
| 35 days | 14 September 2027 |

The longer the cycle, the later ovulation usually is, which is why the date moves back.

## Due date chart by last period

For a 28-day cycle:

| First day of last period | Estimated due date |
| --- | --- |
| 1 November 2026 | 8 August 2027 |
| 1 December 2026 | 7 September 2027 |
| 1 January 2027 | 8 October 2027 |
| 1 February 2027 | 8 November 2027 |
| 1 March 2027 | 6 December 2027 |
| 1 June 2027 | 7 March 2028 |

## A quick way to do it without a calculator

Take the first day of your last period, go back three months and add seven days. From 1 January 2027, three months back is 1 October, and seven more days gives **8 October 2027**. This shortcut is known as Naegele's rule. It can land a day or two away from the 280-day count because months have different lengths.

## Due date from conception or IVF

| Starting point | Days to add | Example from 15 December 2026 |
| --- | --- | --- |
| Conception | 266 | 7 September 2027 |
| Day 3 embryo transfer | 263 | 4 September 2027 |
| Day 5 embryo transfer | 261 | 2 September 2027 |
| Day 6 embryo transfer | 260 | 1 September 2027 |

Each one comes to the same thing: 266 days from fertilisation, less the age of the embryo on transfer day.

## Will the baby arrive on the due date?

Think of it as the middle of a window rather than an appointment. The NHS says pregnancy normally lasts from 37 to 42 weeks, so the calculator shows both dates. For a due date of 7 September 2027, that window runs from 17 August to 21 September 2027.

## Why does a scan give a different date?

Period dates assume you ovulated on schedule, and many people do not. The NHS says the scan at around 12 weeks can estimate how many weeks pregnant you are more accurately. If the scan date differs from this page, go with the date your care team gives you.

To count down to an appointment or the start of your leave, use the [days until calculator](/days-until-calculator/). The [date difference calculator](/date-difference-calculator/) gives the exact days between any two dates.
