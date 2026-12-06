---
title: 'Date Difference Calculator: Days Between Two Dates'
listTitle: Date difference
description: Count the days between two dates, plus the difference in years, months and days, weeks and weekdays. Free date difference calculator, works for any dates.
category: Everyday
order: 13
appCategory: UtilitiesApplication
answer: "To find the days between two dates, subtract the earlier date from the later one. From 1 January 2026 to 25 December 2026 is 358 days, or 51 weeks and 1 day, and 256 of those days are weekdays. Tick Include end date to count both the first and last day, which gives 359."
type: tool
date: 2026-12-06
faq:
- q: How many days are there between two dates?
  a: Subtract the start date from the end date. The calculator does this for you and handles leap years and different month lengths automatically.
- q: Should I include the end date when counting days?
  a: It depends on what you are counting. For a deadline or an age, leave it off. For a hotel stay counted in days, a holiday, or a contract that covers both the first and last day, include it, which adds one day.
- q: How do I count only working days between two dates?
  a: The Weekdays figure counts Monday to Friday and skips Saturdays and Sundays. It does not remove public holidays, so subtract any bank or federal holidays that fall in the range yourself.
- q: Does the calculator handle leap years?
  a: Yes. It uses the real calendar, so 29 February is counted in leap years such as 2028, and a year that contains it has 366 days.
---

<div class="tool" id="dd">
<div class="row"><label>Start date<input id="a" type="date" value="2026-01-01"></label><label>End date<input id="b" type="date" value="2026-12-25"></label></div>
<label style="text-transform:none;letter-spacing:0;font-weight:500;font-size:15px;color:var(--ink)"><input id="inc" type="checkbox" style="width:auto;margin-right:8px">Include end date (add 1 day)</label>
<div class="result" id="out"></div></div>
<script>
function ddParse(s){var p=String(s).split("-").map(Number);if(p.length!==3||p.some(isNaN))return null;return Date.UTC(p[0],p[1]-1,p[2])}
function ddDays(a,b){return Math.round((b-a)/864e5)}
function ddYMD(a,b){var x=new Date(a),y=new Date(b),Y=y.getUTCFullYear()-x.getUTCFullYear(),M=y.getUTCMonth()-x.getUTCMonth(),D=y.getUTCDate()-x.getUTCDate();if(D<0){M--;D+=new Date(Date.UTC(y.getUTCFullYear(),y.getUTCMonth(),0)).getUTCDate()}if(M<0){Y--;M+=12}return[Y,M,D]}
function ddWeekdays(a,b){var n=ddDays(a,b),full=Math.floor(n/7),w=full*5,start=new Date(a).getUTCDay();for(var i=0;i<n%7;i++){var d=(start+full*7+i)%7;if(d!==0&&d!==6)w++}return w}
(function(){var $=function(i){return document.getElementById(i)};
function c(){var a=ddParse($("a").value),b=ddParse($("b").value),o=$("out");if(a===null||b===null){o.innerHTML="Enter both dates.";return}
var sw=b<a;if(sw){var t=a;a=b;b=t}var inc=$("inc").checked,end=inc?b+864e5:b,n=ddDays(a,end),ymd=ddYMD(a,end),wd=ddWeekdays(a,end);
o.innerHTML=(sw?"(End date is before the start date, so the dates were swapped.)<br>":"")+"Difference<span class=big>"+n.toLocaleString("en-US")+" days</span>"+ymd[0]+" years, "+ymd[1]+" months, "+ymd[2]+" days · "+Math.floor(n/7)+" weeks and "+(n%7)+(n%7===1?" day":" days")+"<br>"+wd.toLocaleString("en-US")+" weekdays (Mon to Fri) · "+(n*24).toLocaleString("en-US")+" hours"}
document.querySelectorAll("#dd input").forEach(function(i){i.addEventListener("input",c)});c()})();
</script>

## How to calculate the days between two dates

1. Enter the **start date** and the **end date**.
2. Tick **Include end date** if both the first and the last day should count.
3. Read the total in days, the difference in years, months and days, and the number of weekdays.

The calculator works in whole calendar days, so time zones and daylight saving changes do not shift the result.

## The formula

Days between dates = end date minus start date. Behind the scenes each date is turned into a day number, and the two numbers are subtracted. Adding 1 gives the inclusive count.

For years, months and days, count full years first, then full months, then the days left over. If the end day of the month is smaller than the start day, borrow the length of the previous month.

## Worked examples

| From | To | Days | Years, months, days | Weekdays |
| --- | --- | --- | --- | --- |
| 1 Jan 2026 | 25 Dec 2026 | 358 | 0 y, 11 m, 24 d | 256 |
| 6 Dec 2026 | 1 Jan 2027 | 26 | 0 y, 0 m, 26 d | 19 |
| 1 Jan 2027 | 1 Jan 2028 | 365 | 1 y, 0 m, 0 d | 261 |
| 1 Jan 2028 | 1 Jan 2029 | 366 (leap year) | 1 y, 0 m, 0 d | 260 |
| 15 Mar 2026 | 15 Sep 2026 | 184 | 0 y, 6 m, 0 d | 131 |

All figures exclude the end date. Weekdays count Monday to Friday and do not skip public holidays.

## Days, weeks and weekdays: which one do I need?

- **Days** for countdowns, notice periods and "how long ago" questions.
- **Weeks and days** for pregnancy, training plans and school terms.
- **Weekdays** for business deadlines and working-day estimates. Remove public holidays yourself.
- **Years, months and days** for ages and anniversaries. To work out an exact age, use the [age calculator](/age-calculator/).

To count hours and minutes within a single day, such as a shift, use the [time duration calculator](/time-duration-calculator/). For pay over a period, the [hourly to salary calculator](/hourly-to-salary-calculator/) turns an hourly rate into weekly, monthly and yearly pay.
