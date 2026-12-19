---
title: 'Time Card Calculator: Weekly Work Hours and Pay'
listTitle: Time card calculator
description: "Enter start and end times and breaks for each day to total your weekly work hours in hours, minutes and decimals, with overtime over 40 hours and gross pay."
category: Work
type: tool
appCategory: BusinessApplication
featured: true
order: 32
answer: "To total a time card, subtract each day's start time from its end time, take off unpaid breaks, then add the days together. A 9:00 am to 5:30 pm shift with a 30 minute lunch is 8 hours. Five of those make 40 hours. Under the US federal rule, hours over 40 in a workweek are paid at 1.5 times the regular rate."
date: 2026-12-19
faq:
- q: How do I convert minutes to decimal hours for payroll?
  a: "Divide the minutes by 60. 15 minutes is 0.25 hours, 30 minutes is 0.5, 45 minutes is 0.75, and 7 hours 20 minutes is 7.33 hours. The calculator shows both formats."
- q: How does the calculator handle a night shift that ends after midnight?
  a: "If the end time is earlier than the start time, it assumes the shift ran past midnight and adds 24 hours. A 10:00 pm to 6:00 am shift counts as 8 hours before breaks."
- q: Is overtime paid for hours over 8 in one day?
  a: "Not under the federal Fair Labor Standards Act, which counts hours over 40 in a workweek. Some states and some employment contracts add daily overtime, so check your state's labor department or your contract."
- q: Can overtime be averaged over two weeks?
  a: "Not under the FLSA. The Department of Labor says each workweek stands alone and averaging hours over two or more weeks is not permitted, so a 45 hour week and a 35 hour week still include 5 overtime hours."
sources:
- title: 'U.S. Department of Labor: Fact Sheet #23, Overtime Pay Requirements of the FLSA (revised Oct 2019)'
  url: https://www.dol.gov/agencies/whd/fact-sheets/23-flsa-overtime-pay
---

<div class="tool" id="tc">
<div id="days"></div>
<div class="row"><label>Hourly rate<input id="rate" type="number" value="20" min="0" step="any"></label><label>Overtime after (hours per week)<input id="ot" type="number" value="40" min="0" step="any"></label><label>Overtime multiplier<input id="mult" type="number" value="1.5" min="1" step="any"></label></div>
<div class="result" id="out" aria-live="polite"></div></div>
<script>
var TC={
mins:function(t){var m=/^(\d{1,2}):(\d{2})$/.exec(t||"");return m?(+m[1])*60+(+m[2]):null},
day:function(start,end,brk){var a=TC.mins(start),b=TC.mins(end);if(a===null||b===null)return 0;var d=b-a;if(d<0)d+=1440;return Math.max(0,d-Math.max(0,brk||0))},
week:function(dayMins,rate,otAfter,mult){var t=0;dayMins.forEach(function(m){t+=m});var h=t/60,reg=Math.min(h,otAfter),ot=Math.max(0,h-otAfter);return{totalMin:t,hours:h,reg:reg,ot:ot,pay:reg*rate+ot*rate*mult}},
hm:function(m){m=Math.round(m);return Math.floor(m/60)+" h "+(m%60<10?"0":"")+(m%60)+" min"}};
(function(){var $=function(i){return document.getElementById(i)},D=["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],h="";
D.forEach(function(d,i){var w=i<5;h+='<div class="row"><label>'+d+' start<input type="time" id="s'+i+'" value="'+(w?"09:00":"")+'"></label><label>End<input type="time" id="e'+i+'" value="'+(w?"17:30":"")+'"></label><label>Unpaid break (min)<input type="number" id="b'+i+'" value="'+(w?30:0)+'" min="0" step="1"></label><span id="d'+i+'" style="align-self:end;padding:10px 0;min-width:90px"></span></div>'});$("days").innerHTML=h;
function n(i){return Math.max(0,parseFloat($(i).value)||0)}
function f(x){return x.toLocaleString("en-US",{minimumFractionDigits:2,maximumFractionDigits:2})}
function run(){var m=D.map(function(_,i){var v=TC.day($("s"+i).value,$("e"+i).value,n("b"+i));$("d"+i).textContent=v?TC.hm(v):"";return v}),r=TC.week(m,n("rate"),n("ot"),n("mult")||1);
$("out").innerHTML="Total this week<span class=big>"+TC.hm(r.totalMin)+"</span>"+f(r.hours)+" decimal hours · Regular "+f(r.reg)+" h · Overtime "+f(r.ot)+" h<br>Gross pay "+f(r.pay)+" (regular "+f(r.reg*n("rate"))+" + overtime "+f(r.ot*n("rate")*(n("mult")||1))+")"}
document.querySelectorAll("#tc input").forEach(function(i){i.addEventListener("input",run)});run()})();
</script>

## How to calculate hours worked

1. Write each start and end time in 24 hour form, or convert pm times by adding 12 hours: 5:30 pm is 17:30.
2. Subtract the start from the end: 17:30 minus 9:00 is 8 hours 30 minutes.
3. Take off unpaid breaks: 8 h 30 min minus 30 min is 8 hours.
4. Add the days together for the weekly total.
5. Convert to decimal hours for payroll by dividing the leftover minutes by 60.

## Minutes to decimal hours

| Minutes | Decimal hours | Minutes | Decimal hours |
| --- | --- | --- | --- |
| 5 | 0.08 | 35 | 0.58 |
| 10 | 0.17 | 40 | 0.67 |
| 15 | 0.25 | 45 | 0.75 |
| 20 | 0.33 | 50 | 0.83 |
| 25 | 0.42 | 55 | 0.92 |
| 30 | 0.50 | 60 | 1.00 |

## How is overtime worked out?

The federal Fair Labor Standards Act requires overtime of at least one and a half times the regular rate for hours over 40 in a workweek. A workweek is any fixed run of seven days and can start on any day, so it does not have to be Monday to Sunday. The law does not require extra pay just because the work fell on a weekend or holiday.

**Example:** at 20 an hour, a 46 hour week is 40 regular hours (800) plus 6 overtime hours at 30 (180), so gross pay is 980.

Some states and contracts are more generous, with daily overtime or double time. Change the overtime threshold and multiplier in the tool to match your rules. Exempt salaried employees may not be owed overtime at all. For a pay check on overtime alone, use the [overtime pay calculator](/overtime-pay-calculator/).

## Worked example: a full week

| Day | Start | End | Break | Hours |
| --- | --- | --- | --- | --- |
| Monday | 8:00 | 16:45 | 45 min | 8 h 00 min |
| Tuesday | 8:00 | 17:15 | 45 min | 8 h 30 min |
| Wednesday | 8:00 | 16:45 | 45 min | 8 h 00 min |
| Thursday | 22:00 | 6:00 | 30 min | 7 h 30 min |
| Friday | 8:00 | 18:00 | 60 min | 9 h 00 min |

The total is 41 hours, so 1 hour is overtime. At 18 an hour that is 40 × 18 = 720 plus 1 × 27 = 27, a gross of 747 before tax. Thursday's night shift crosses midnight, and the calculator handles that by itself.

To turn a weekly figure into a yearly salary, use the [hourly to salary calculator](/hourly-to-salary-calculator/). For one shift or a gap between two times, the [time duration calculator](/time-duration-calculator/) is quicker.
