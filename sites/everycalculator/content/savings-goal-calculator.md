---
title: 'Savings Goal Calculator: How Much to Save Each Month'
listTitle: Savings goal
description: Enter your goal, what you have saved and your deadline to see how much to put away each month, or enter a monthly amount to see how long it takes.
category: Money
type: tool
appCategory: FinanceApplication
featured: true
order: 17
answer: "Without interest, divide what is left to save by the number of months: $10,000 with $1,000 already saved and 24 months to go means $375 a month. With interest you need a little less. At 4% a year compounded monthly, the same goal takes $357.49 a month, because interest adds about $420 over the two years."
date: 2026-12-15
faq:
- q: How much should I save a month to get $10,000 in a year?
  a: Starting from zero, $833.33 a month with no interest, or about $818.17 a month if the account pays 4% a year compounded monthly.
- q: How long will it take to save $5,000?
  a: Divide $5,000 by what you can put away each month. At $200 a month it takes 25 months, and at $400 a month it takes 13 months, with the last payment smaller. Interest can shorten it slightly.
- q: Should I include interest in my savings plan?
  a: For goals under a year it makes little difference, so leave the rate at 0 to be safe. For longer goals use your account's current rate, but remember that easy access rates can change at any time.
- q: How do I save weekly instead of monthly?
  a: Multiply the monthly amount by 12 and divide by 52. A $375 monthly target is about $86.54 a week.
---

<div class="tool" id="sav">
<label>What do you want to know?<select id="mode"><option value="m">How much to save each month</option><option value="t">How long it will take</option></select></label>
<div class="row"><label>Savings goal<input id="goal" type="number" value="10000" min="0" step="any"></label><label>Saved so far<input id="have" type="number" value="1000" min="0" step="any"></label><label>Interest rate (% a year)<input id="r" type="number" value="4" min="0" step="0.01"></label></div>
<div class="row"><label id="lm">Months to save<input id="n" type="number" value="24" min="1" step="1"></label><label id="lp" style="display:none">Monthly saving<input id="p" type="number" value="375" min="0" step="any"></label></div>
<div class="result" id="out" aria-live="polite"></div></div>
<script>
function monthlyNeeded(goal,have,rate,n){var i=rate/1200,g=Math.pow(1+i,n),left=goal-have*g;if(left<=0)return 0;return i===0?left/n:left*i/(g-1)}
function monthsNeeded(goal,have,rate,p){var i=rate/1200;if(have>=goal)return 0;if(i===0)return p>0?Math.ceil((goal-have)/p-1e-9):Infinity;if(p<=0&&have<=0)return Infinity;return Math.ceil(Math.log((goal*i+p)/(have*i+p))/Math.log(1+i)-1e-9)}
function savRun(){var $=function(id){return document.getElementById(id)},g=function(id){return Math.max(0,parseFloat($(id).value)||0)},f=function(v){return v.toLocaleString("en-US",{minimumFractionDigits:2,maximumFractionDigits:2})};
var t=$("mode").value==="t";$("lm").style.display=t?"none":"";$("lp").style.display=t?"":"none";var G=g("goal"),H=g("have"),R=g("r"),o=$("out");
if(H>=G){o.innerHTML="You are there<span class=big>Goal reached</span>Your savings already cover this goal.";return}
if(t){var P=g("p"),m=monthsNeeded(G,H,R,P);if(!isFinite(m)){o.textContent="Enter a monthly saving above zero.";return}
var y=Math.floor(m/12),k=m%12,txt=(y?y+" year"+(y>1?"s":""):"")+(y&&k?" ":"")+(k?k+" month"+(k>1?"s":""):"");
o.innerHTML="Time to reach your goal<span class=big>"+txt+"</span>"+m+" monthly payments of "+f(P)+(m>0?". The last one may be smaller.":"");return}
var n=Math.max(1,Math.round(g("n"))),x=monthlyNeeded(G,H,R,n);
o.innerHTML="Save each month<span class=big>"+f(x)+"</span>About "+f(x*12/52)+" a week · "+n+" payments totalling "+f(x*n)+"<br>"+(x>0?"Interest earned: "+f(Math.max(0,G-H-x*n)):"Interest alone gets you there, with no extra saving.")}
document.querySelectorAll("#sav input,#sav select").forEach(function(i){i.addEventListener("input",savRun)});savRun();
</script>

Works in any currency. The result assumes you pay in at the end of each month, interest is added monthly and the rate stays the same. Tax on interest is not included.

## How do you work out a monthly savings target?

**With no interest:** monthly saving = (goal − saved so far) ÷ months

**With interest:** monthly saving = (G − S × (1 + i)^n) × i ÷ ((1 + i)^n − 1)

- **G** is your goal
- **S** is what you have now
- **i** is the monthly rate (yearly rate ÷ 12, as a decimal)
- **n** is the number of months

## Worked example: $10,000 in 24 months

You have $1,000 saved and the account pays 4% a year.

| Step | Working | Result |
| --- | --- | --- |
| Monthly rate | 0.04 ÷ 12 | 0.0033333 |
| Growth factor | 1.0033333^24 | 1.083143 |
| Your $1,000 becomes | 1,000 × 1.083143 | $1,083.14 |
| Still needed | 10,000 − 1,083.14 | $8,916.86 |
| Monthly saving | 8,916.86 × 0.0033333 ÷ 0.083143 | $357.49 |

## How much to save each month for common goals

Starting from zero, with no interest:

| Goal | 6 months | 12 months | 24 months | 36 months |
| --- | --- | --- | --- | --- |
| $1,000 | $166.67 | $83.33 | $41.67 | $27.78 |
| $3,000 | $500.00 | $250.00 | $125.00 | $83.33 |
| $5,000 | $833.33 | $416.67 | $208.33 | $138.89 |
| $10,000 | $1,666.67 | $833.33 | $416.67 | $277.78 |
| $20,000 | $3,333.33 | $1,666.67 | $833.33 | $555.56 |

Round up to the next whole number and you will finish slightly early.

## What if the monthly amount is too high?

- **Move the deadline.** Saving $6,000 over 12 months needs $500 a month. Over 18 months it needs $333.33.
- **Start with a lump sum.** A bonus or tax refund put in on day one cuts every later payment.
- **Automate it.** Set the transfer for the day after payday so the money moves before you can spend it.
- **Split big goals.** Work towards a first milestone, such as one month of bills, then reset the calculator.

To see how a pot grows if you leave it alone, use the [compound interest calculator](/compound-interest-calculator/). Saving for a house deposit? Check the monthly cost with the [mortgage payment calculator](/mortgage-payment-calculator/). To count the exact days to your deadline, try the [date difference calculator](/date-difference-calculator/).
