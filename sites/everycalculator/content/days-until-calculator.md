---
title: 'Days Until Calculator: Countdown to Any Date'
listTitle: Days until a date
description: "Count the days until Christmas, New Year, a holiday, exam or any date you pick. See weeks, weekdays and a live countdown in hours, minutes and seconds."
category: Everyday
type: tool
appCategory: UtilitiesApplication
featured: true
order: 21
answer: "To find the days until a date, subtract today's date from it, counting tomorrow as day 1. For example, from 16 December 2026 it is 9 days until Christmas Day and 16 days until New Year's Day 2027. The calculator above starts from today's date on your device and also shows weeks, weekdays and a live countdown."
date: 2026-12-16
faq:
- q: Does the count include today?
  a: "No. Today is day 0 and tomorrow is day 1, which is how most people count a wait. If you want to include both today and the final day, add 1 to the result."
- q: How many sleeps until Christmas?
  a: "The number of sleeps is the same as the number of days shown, because each night between today and Christmas Day counts once. On 24 December there is one sleep left."
- q: Why does the live timer show one day less than the main number?
  a: "The main number counts calendar days. The timer counts the exact time left until the date begins at midnight, so part of today has already gone."
- q: Does the calculator handle leap years?
  a: "Yes. 29 February is counted when it falls between today and your date. The next leap years are 2028 and 2032."
---

<div class="tool" id="du">
<div class="row"><label>Countdown to<select id="ev"><option value="xmas" selected>Christmas Day</option><option value="ny">New Year's Day</option><option value="val">Valentine's Day</option><option value="easter">Easter Sunday</option><option value="hal">Halloween</option><option value="tg">Thanksgiving (US)</option><option value="own">My own date</option></select></label><label>Date<input id="dt" type="date"></label></div>
<div class="result" id="out" aria-live="off"></div>
<table><thead><tr><th>Coming up</th><th>Date</th><th>Days to go</th></tr></thead><tbody id="up"></tbody></table></div>
<script>
var DU={day:864e5,
u:function(y,m,d){return Date.UTC(y,m-1,d)},
easter:function(y){var a=y%19,b=Math.floor(y/100),c=y%100,d=Math.floor(b/4),e=b%4,f=Math.floor((b+8)/25),g=Math.floor((b-f+1)/3),h=(19*a+b-d-g+15)%30,i=Math.floor(c/4),k=c%4,l=(32+2*e+2*i-h-k)%7,m=Math.floor((a+11*h+22*l)/451),n=h+l-7*m+114;return DU.u(y,Math.floor(n/31),n%31+1)},
tg:function(y){var w=new Date(DU.u(y,11,1)).getUTCDay();return DU.u(y,11,1+(4-w+7)%7+21)},
on:function(k,y){return k==="xmas"?DU.u(y,12,25):k==="ny"?DU.u(y,1,1):k==="val"?DU.u(y,2,14):k==="hal"?DU.u(y,10,31):k==="easter"?DU.easter(y):DU.tg(y)},
next:function(k,t){var y=new Date(t).getUTCFullYear(),d=DU.on(k,y);return d<t?DU.on(k,y+1):d},
diff:function(t,d){return Math.round((d-t)/DU.day)},
weekdays:function(t,d){var lo=Math.min(t,d),n=Math.abs(DU.diff(t,d)),c=Math.floor(n/7)*5,w=new Date(lo).getUTCDay();for(var i=1;i<=n%7;i++){var x=(w+i)%7;if(x!==0&&x!==6)c++}return c}};
(function(){var $=function(i){return document.getElementById(i)},N={xmas:"Christmas Day",ny:"New Year's Day",val:"Valentine's Day",easter:"Easter Sunday",hal:"Halloween",tg:"Thanksgiving (US)"};
function today(){var n=new Date();return DU.u(n.getFullYear(),n.getMonth()+1,n.getDate())}
function long(d){return new Date(d).toLocaleDateString("en-GB",{weekday:"long",day:"numeric",month:"long",year:"numeric",timeZone:"UTC"})}
function s(n,w){return n+" "+w+(n===1?"":"s")}
function run(){var v=$("dt").value;if(!v){$("out").textContent="Pick a date to start the countdown.";return}
var p=v.split("-").map(Number),t=today(),d=DU.u(p[0],p[1],p[2]),n=DU.diff(t,d),a=Math.abs(n),w=DU.weekdays(t,d),h="";
if(n>0){var ms=Math.max(0,new Date(p[0],p[1]-1,p[2])-new Date()),q=Math.floor(ms/1000);h="<br>Exact time left: "+s(Math.floor(q/86400),"day")+" "+Math.floor(q%86400/3600)+"h "+Math.floor(q%3600/60)+"m "+q%60+"s"}
$("out").innerHTML=(n===0?"The date is":n>0?"Days until":"Days since")+" "+long(d)+"<span class=big>"+(n===0?"Today!":s(a,"day"))+"</span>"+(n===0?"":s(Math.floor(a/7),"week")+" and "+s(a%7,"day")+" · "+s(w,"weekday")+" (Monday to Friday)"+h)}
function preset(){var k=$("ev").value;if(k!=="own")$("dt").value=new Date(DU.next(k,today())).toISOString().slice(0,10);else $("dt").focus();run()}
function up(){var t=today();$("up").innerHTML=Object.keys(N).map(function(k){return[N[k],DU.next(k,t)]}).sort(function(a,b){return a[1]-b[1]}).map(function(x){return"<tr><td>"+x[0]+"</td><td>"+long(x[1])+"</td><td>"+DU.diff(t,x[1])+"</td></tr>"}).join("")}
$("ev").addEventListener("input",preset);$("dt").addEventListener("input",function(){$("ev").value="own";run()});preset();up();setInterval(run,1000)})();
</script>

Choose a holiday from the list, or pick your own date for a trip, exam, birthday or wedding. Dates in the past show how many days ago they were. Nothing you type is saved.

## How do you count the days until a date?

1. Count the days left in this month after today.
2. Add the full length of each month in between.
3. Add the day number of your target date.

**Example: 16 December 2026 to 14 February 2027.** December has 31 - 16 = 15 days left. January adds 31. February adds 14. That makes 15 + 31 + 14 = **60 days**, which is 8 weeks and 4 days.

## How many days are in each month?

| Month | Days | Running total |
| --- | --- | --- |
| January | 31 | 31 |
| February | 28 | 59 |
| March | 31 | 90 |
| April | 30 | 120 |
| May | 31 | 151 |
| June | 30 | 181 |
| July | 31 | 212 |
| August | 31 | 243 |
| September | 30 | 273 |
| October | 31 | 304 |
| November | 30 | 334 |
| December | 31 | 365 |

In a leap year, February has 29 days and every running total from February onward goes up by 1.

## Key dates in 2027

| Event | Date | Day number of the year |
| --- | --- | --- |
| New Year's Day | Friday 1 January | 1 |
| Valentine's Day | Sunday 14 February | 45 |
| Easter Sunday | Sunday 28 March | 87 |
| Halloween | Sunday 31 October | 304 |
| Thanksgiving (US) | Thursday 25 November | 329 |
| Christmas Day | Saturday 25 December | 359 |
| New Year's Eve | Friday 31 December | 365 |

Easter moves each year, and US Thanksgiving is always the fourth Thursday in November. The calculator works both out for you.

## Days, weeks or weekdays?

- **Days** suits holidays, birthdays and "how many sleeps" questions.
- **Weeks** suits training plans, pregnancy and exam revision.
- **Weekdays** suits work deadlines and delivery times. The count covers Monday to Friday from tomorrow up to and including your date. It does not remove public holidays, so take those off yourself.

## Tips for countdown planning

- For a deadline, count back from the date and set your own finish line a few days earlier.
- Booking a trip? Check whether the rule you are following says "days" or "working days", because ten working days is usually two full weeks.
- Crossing time zones? The timer uses the clock on your device, so it ends at midnight where you are.

Need the gap between two dates that are not today? Use the [date difference calculator](/date-difference-calculator/). For hours and minutes, use the [time duration calculator](/time-duration-calculator/), and for birthdays try the [age calculator](/age-calculator/).
