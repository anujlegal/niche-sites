---
title: 'Hourly to Salary Calculator: Hourly Wage to Annual Pay'
listTitle: Hourly to salary calculator
description: Convert an hourly wage into weekly, monthly and yearly pay, or a salary back into an hourly rate, based on your hours per week and weeks worked.
category: Work
featured: true
order: 5
answer: Annual pay = hourly rate × hours per week × weeks worked per year. At 40 hours a week for 52 weeks, $25 an hour is $52,000 a year, about $4,333 a month.
type: tool
appCategory: FinanceApplication
date: 2026-12-01
faq:
- q: How do I convert an hourly wage to a yearly salary?
  a: Multiply the hourly rate by hours per week and then by 52. At $25 an hour and 40 hours a week, that is $25 × 40 × 52 = $52,000 a year before tax.
- q: How many working hours are in a year?
  a: A full-time 40-hour week over 52 weeks is 2,080 hours. Take off unpaid holidays or leave if you have them.
- q: How do I convert a salary to an hourly rate?
  a: Divide the yearly salary by 2,080 for a 40-hour week. $60,000 a year is about $28.85 an hour.
---

<div class="tool">
<div class="row"><label>Hourly rate<input id="h" type="number" value="25" step="0.25"></label><label>Hours per week<input id="w" type="number" value="40"></label><label>Weeks per year<input id="k" type="number" value="52"></label></div><div class="result" id="out"></div></div>
<script>function n(id){return parseFloat(document.getElementById(id).value)||0}function f(x,d){return x.toLocaleString("en-US",{minimumFractionDigits:d??2,maximumFractionDigits:d??2})}
function c(){var y=n("h")*n("w")*n("k");document.getElementById("out").innerHTML="Yearly<span class=big>"+f(y,0)+"</span>Monthly "+f(y/12)+" · Biweekly "+f(y/26)+" · Weekly "+f(y/52)}
document.querySelectorAll(".tool input").forEach(function(i){i.addEventListener("input",c)});c();</script>

## Quick reference (40 hours a week, 52 weeks)

| Hourly | Yearly | Monthly |
| --- | --- | --- |
| 15 | 31,200 | 2,600 |
| 20 | 41,600 | 3,467 |
| 25 | 52,000 | 4,333 |
| 30 | 62,400 | 5,200 |
| 40 | 83,200 | 6,933 |
| 50 | 104,000 | 8,667 |

These are gross figures before tax. If you take unpaid weeks off, lower the weeks per year.
