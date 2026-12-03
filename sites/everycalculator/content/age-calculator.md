---
title: 'Age Calculator: Exact Age in Years, Months and Days'
listTitle: Age calculator
description: Find your exact age in years, months and days, plus total days lived and days until your next birthday. Works for any date of birth.
category: Everyday
featured: true
order: 3
appCategory: UtilitiesApplication
answer: Your exact age is the number of full years since your birth date, plus the months and days since your last birthday. Enter your date of birth and today's date to see it, along with the total days you have lived.
type: tool
date: 2026-12-01
faq:
- q: How is age calculated?
  a: Count the full years since your birth date, then the months and days left over. If your birthday has not come yet this year, you are one year younger than the year difference.
- q: How old am I if I was born on February 29?
  a: In non-leap years most people count the birthday on February 28 or March 1. Legal rules differ by country.
- q: Can I find my age in days?
  a: Yes. Enter your birth date and the calculator shows your age in years, months and days, plus the total number of days.
---

<div class="tool">
<div class="row"><label>Date of birth<input id="dob" type="date" value="1990-06-15"></label><label>Age on<input id="on" type="date"></label></div><div class="result" id="out"></div></div>
<script>function n(id){return parseFloat(document.getElementById(id).value)||0}function f(x,d){return x.toLocaleString("en-US",{minimumFractionDigits:d??2,maximumFractionDigits:d??2})}
document.getElementById("on").valueAsDate=new Date();
function c(){var b=new Date(document.getElementById("dob").value),t=new Date(document.getElementById("on").value),o=document.getElementById("out");if(isNaN(b)||isNaN(t)||t<b){o.innerHTML="Check the dates.";return}
var y=t.getFullYear()-b.getFullYear(),m=t.getMonth()-b.getMonth(),d=t.getDate()-b.getDate();if(d<0){m--;d+=new Date(t.getFullYear(),t.getMonth(),0).getDate()}if(m<0){y--;m+=12}
var days=Math.floor((t-b)/864e5),nb=new Date(t.getFullYear(),b.getMonth(),b.getDate());if(nb<t)nb.setFullYear(t.getFullYear()+1);var until=Math.ceil((nb-t)/864e5);
o.innerHTML="<span class=big>"+y+" years, "+m+" months, "+d+" days</span>"+f(days,0)+" days in total · next birthday in "+until+" days"}
document.querySelectorAll(".tool input").forEach(function(i){i.addEventListener("input",c)});c();</script>

## How age is calculated

1. Count the full years between your birth date and the chosen date.
2. Count the full months since your last birthday.
3. Count the remaining days.

People born on 29 February usually celebrate on 28 February or 1 March in non-leap years; for legal purposes the rule depends on the country.
