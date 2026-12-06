---
title: 'Time Duration Calculator: Hours and Minutes Between Times'
listTitle: Time duration
description: Work out the hours and minutes between two times, including shifts that run past midnight. Subtract an unpaid break and get decimal hours for timesheets.
category: Work
order: 14
appCategory: UtilitiesApplication
answer: "To find the time between two times, convert both to minutes after midnight and subtract. From 9:00 AM to 5:30 PM is 8 hours 30 minutes, or 8.5 decimal hours. Take off a 30-minute break and the paid time is 8 hours, or 8.00. If the end time is earlier than the start, the shift crossed midnight, so add 24 hours."
type: tool
date: 2026-12-06
faq:
- q: How do I calculate hours worked from a start and end time?
  a: Subtract the start time from the end time, then take off any unpaid break. For example, 8:15 AM to 4:45 PM is 8 hours 30 minutes, and with a 45-minute lunch it is 7 hours 45 minutes, or 7.75 hours.
- q: How do I calculate a night shift that goes past midnight?
  a: If the end time is earlier than the start time, add 24 hours to the end time before subtracting. A shift from 10:00 PM to 6:30 AM is 8 hours 30 minutes. The calculator does this automatically.
- q: How do I convert minutes to decimal hours?
  a: Divide the minutes by 60. 15 minutes is 0.25 hours, 30 minutes is 0.5, 45 minutes is 0.75 and 20 minutes is about 0.33.
- q: Why does my timesheet ask for decimal hours?
  a: Pay is worked out by multiplying hours by an hourly rate, and that only works with decimals. 7 hours 45 minutes at 20 an hour is 7.75 times 20, which is 155.
---

<div class="tool" id="td">
<div class="row"><label>Start time<input id="s" type="time" value="09:00"></label><label>End time<input id="e" type="time" value="17:30"></label><label>Unpaid break (minutes)<input id="br" type="number" value="30" min="0" step="5"></label></div>
<div class="result" id="out"></div></div>
<script>
function tdMin(t){var m=/^(\d{1,2}):(\d{2})/.exec(String(t));if(!m)return null;var h=+m[1],mi=+m[2];if(h>23||mi>59)return null;return h*60+mi}
function tdDuration(s,e,brk){var a=tdMin(s),b=tdMin(e);if(a===null||b===null)return null;var d=b-a;var over=false;if(d<0){d+=1440;over=true}if(d===0)d=0;var paid=Math.max(0,d-(Math.max(0,+brk||0)));return{total:d,paid:paid,overnight:over}}
function tdHM(m){return Math.floor(m/60)+" h "+String(m%60).padStart(2,"0")+" min"}
function tdDec(m){return (Math.round(m/60*100)/100).toFixed(2)}
(function(){var $=function(i){return document.getElementById(i)};
function c(){var r=tdDuration($("s").value,$("e").value,$("br").value),o=$("out");if(!r){o.innerHTML="Enter a start and an end time.";return}
o.innerHTML="Time after break<span class=big>"+tdHM(r.paid)+"</span>"+tdDec(r.paid)+" decimal hours · total span "+tdHM(r.total)+" ("+tdDec(r.total)+" h)"+(r.overnight?"<br>The end time is earlier than the start, so this is counted as an overnight shift.":"")}
document.querySelectorAll("#td input").forEach(function(i){i.addEventListener("input",c)});c()})();
</script>

## How to calculate the time between two times

1. Enter the **start time** and the **end time**. Use the AM/PM or 24-hour format your device shows.
2. Enter any **unpaid break** in minutes, or 0 if there is none.
3. Read the time in hours and minutes and in decimal hours for a timesheet.

## The formula

1. Turn each time into minutes after midnight: hours × 60 + minutes. 9:00 AM is 540 and 5:30 PM is 1,050.
2. Subtract: 1,050 − 540 = 510 minutes.
3. If the result is negative, the shift crossed midnight, so add 1,440 (24 hours).
4. Subtract the break: 510 − 30 = 480 minutes.
5. Divide by 60 for decimal hours: 480 ÷ 60 = 8.00.

## Worked examples

| Start | End | Break | Time worked | Decimal hours |
| --- | --- | --- | --- | --- |
| 9:00 AM | 5:30 PM | 30 min | 8 h 00 min | 8.00 |
| 8:15 AM | 4:45 PM | 45 min | 7 h 45 min | 7.75 |
| 10:00 PM | 6:30 AM | 30 min | 8 h 00 min | 8.00 |
| 7:50 AM | 12:10 PM | 0 | 4 h 20 min | 4.33 |
| 12:00 PM | 12:00 AM | 60 min | 11 h 00 min | 11.00 |

## Minutes to decimal hours

| Minutes | Decimal |
| --- | --- |
| 5 | 0.08 |
| 10 | 0.17 |
| 15 | 0.25 |
| 20 | 0.33 |
| 30 | 0.50 |
| 40 | 0.67 |
| 45 | 0.75 |
| 50 | 0.83 |

## Tips for timesheets

- Round the same way every time. Many employers round to the nearest 15 minutes, but the rule is set by the employer, so check yours.
- A shift of exactly 24 hours shows as 0 because the start and end times match. Split very long shifts into two entries.
- For days or weeks between two dates, use the [date difference calculator](/date-difference-calculator/).

To turn your hours into pay, multiply the decimal hours by your rate, or use the [hourly to salary calculator](/hourly-to-salary-calculator/) for weekly and yearly totals. Working out a tip on a shift's takings? Try the [percentage calculator](/percentage-calculator/).
