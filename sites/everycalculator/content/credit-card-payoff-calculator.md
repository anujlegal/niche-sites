---
title: 'Credit Card Payoff Calculator: Time, Payment and Interest'
listTitle: Credit card payoff
description: "See how long it takes to clear a credit card and what it costs in interest, or find the monthly payment for a payoff date. Compares minimum payments too."
category: Money
type: tool
appCategory: FinanceApplication
featured: true
order: 22
answer: "A $5,000 credit card balance at 22% APR takes 34 months to clear at $200 a month and costs about $1,750 in interest. To clear it in 12 months you need about $468 a month, with about $616 in interest. Any payment must be more than the monthly interest, about $91.67 here, or the balance never falls."
date: 2026-12-16
faq:
- q: How much should I pay a month to clear $10,000 in 2 years?
  a: "At 22% APR with no new spending, about $518.79 a month for 24 months. To finish in 3 years it is about $381.91 a month."
- q: Why does my balance hardly move when I pay the minimum?
  a: "Minimum payments are often set just above the month's interest, so very little goes to the debt itself. The payment also shrinks as the balance shrinks, which stretches the payoff over many years."
- q: Is it better to pay twice a month?
  a: "It can save a little. Many issuers charge interest on the average daily balance, so money paid earlier in the month cuts the balance for more days. Paying more in total makes a much bigger difference."
- q: Does this work for UK or UAE credit cards?
  a: "Yes, for any currency, as long as you enter the yearly interest rate on purchases. If your card quotes a monthly rate, multiply it by 12. A UK representative APR can also include a card fee, so use the purchase rate from your statement."
sources:
- title: 'Consumer Financial Protection Bureau: What is a daily periodic rate on a credit card? (reviewed Sep 2024)'
  url: https://www.consumerfinance.gov/ask-cfpb/what-is-a-daily-periodic-rate-on-a-credit-card-en-46/
- title: 'Consumer Financial Protection Bureau: How does my credit card company calculate the interest I owe? (reviewed Jan 2024)'
  url: https://www.consumerfinance.gov/ask-cfpb/how-does-my-credit-card-company-calculate-the-amount-of-interest-i-owe-en-51/
---

<div class="tool" id="ccp">
<label>What do you want to know?<select id="mode"><option value="t">How long it will take</option><option value="p">What to pay each month</option></select></label>
<div class="row"><label>Card balance<input id="b" type="number" value="5000" min="0" step="any"></label><label>Interest rate (APR %)<input id="r" type="number" value="22" min="0" step="0.01"></label><label id="lp">Monthly payment<input id="p" type="number" value="200" min="0" step="any"></label><label id="ln" style="display:none">Months to pay it off<input id="n" type="number" value="12" min="1" max="600" step="1"></label></div>
<div class="row"><label>Minimum payment: % of balance plus interest<input id="mp" type="number" value="1" min="0" step="0.1"></label><label>Lowest minimum payment<input id="mf" type="number" value="25" min="0" step="any"></label></div>
<div class="result" id="out" aria-live="polite"></div></div>
<script>
function ccSim(bal,apr,payFor){var b=Math.round(bal*100),r=apr/1200,n=0,int=0,last=0,first=0;while(b>0&&n<1200){var i=Math.round(b*r),p=Math.round(payFor(b/100,i/100)*100);if(p<=i)return null;b+=i;int+=i;p=Math.min(p,b);b-=p;n++;if(n===1)first=p/100;last=p/100}return b>0?null:{months:n,interest:int/100,total:Math.round(bal*100+int)/100,first:first,last:last}}
function ccPayment(bal,apr,n){var i=apr/1200;var c=Math.ceil((i?bal*i/(1-Math.pow(1+i,-n)):bal/n)*100-1e-7);for(var k=0;k<50;k++,c++){var s=ccSim(bal,apr,function(){return c/100});if(s&&s.months<=n)break}return c/100}
function ccMin(pct,floor){return function(b,i){return Math.max(floor,b*pct/100+i)}}
(function(){var $=function(i){return document.getElementById(i)},g=function(i){return Math.max(0,parseFloat($(i).value)||0)};
function f(x){return x.toLocaleString("en-US",{minimumFractionDigits:2,maximumFractionDigits:2})}
function tm(m){var y=Math.floor(m/12),k=m%12;return (y?y+" year"+(y>1?"s":""):"")+(y&&k?" ":"")+(k?k+" month"+(k>1?"s":""):"")}
function run(){var t=$("mode").value==="t",B=g("b"),R=g("r"),o=$("out");$("lp").style.display=t?"":"none";$("ln").style.display=t?"none":"";
if(!(B>0)){o.textContent="Enter a balance above zero.";return}
var N=Math.min(600,Math.max(1,Math.round(g("n")))),P=t?g("p"):ccPayment(B,R,N),s=ccSim(B,R,function(){return P});
if(!s){o.innerHTML="This payment will not clear the balance<span class=big>Pay more than "+f(B*R/1200)+"</span>That is the first month's interest. At "+f(P)+" a month the debt "+(P<B*R/1200?"keeps growing.":"does not fall.");return}
var h=t?"Time to pay it off<span class=big>"+tm(s.months)+"</span>":"Pay each month<span class=big>"+f(P)+"</span>";
h+="Total interest "+f(s.interest)+" · Total paid "+f(s.total)+" · "+s.months+" payment"+(s.months>1?"s, the last one "+f(s.last):"");
var m=ccSim(B,R,ccMin(g("mp"),g("mf")));
h+="<br>Paying only the minimum: "+(m?tm(m.months)+" and "+f(m.interest)+" in interest, starting at "+f(m.first)+" a month":"the balance would not be cleared with these minimum payment settings")+".";
if(m&&m.interest-s.interest>0.005)h+="<br>Your plan saves "+f(m.interest-s.interest)+" in interest.";
o.innerHTML=h}
document.querySelectorAll("#ccp input,#ccp select").forEach(function(i){i.addEventListener("input",run)});run()})();
</script>

Works in any currency. It assumes no new spending on the card, no fees and a rate that stays the same. Minimum payment rules differ by card, so copy yours from the card agreement or statement.

## How long does it take to pay off $5,000 on a credit card?

At 22% APR, with no new purchases:

| Monthly payment | Time to clear | Total interest |
| --- | --- | --- |
| $100 | 137 months (11 years 5 months) | $8,678 |
| $125 | 73 months (6 years 1 month) | $4,095 |
| $150 | 52 months (4 years 4 months) | $2,798 |
| $200 | 34 months (2 years 10 months) | $1,750 |
| $250 | 26 months (2 years 2 months) | $1,286 |
| $300 | 21 months (1 year 9 months) | $1,022 |
| $500 | 12 months | $574 |

The first extra dollars do the most. Going from $100 to $125 a month takes more than five years off the debt and saves about $4,584.

## What monthly payment clears the card by a set date?

Same card, $5,000 at 22% APR:

| Payoff goal | Pay each month | Total interest |
| --- | --- | --- |
| 6 months | $887.62 | $326 |
| 12 months | $467.98 | $616 |
| 18 months | $328.65 | $916 |
| 24 months | $259.40 | $1,225 |
| 36 months | $190.96 | $1,874 |

## The credit card payoff formula

**Months to clear** = −log(1 − B × i ÷ P) ÷ log(1 + i)

**Monthly payment** = B × i ÷ (1 − (1 + i)^−n)

- **B** is the balance
- **i** is the monthly rate: APR ÷ 12 ÷ 100
- **P** is your monthly payment
- **n** is the number of months

For $5,000 at 22% and $200 a month, i is 0.018333 and the formula gives 33.75, so the 34th payment is a smaller final one of $149.90.

## Why your statement may show slightly different interest

This tool adds interest once a month. The Consumer Financial Protection Bureau explains that many issuers work it out daily instead: they divide the APR by 360 or 365, depending on the card, and apply that daily rate to what you owe each day. The daily method usually comes out a little higher, so treat the result as a close estimate.

## What happens if you only pay the minimum?

Suppose the minimum is 1% of the balance plus that month's interest, and never less than $25. On $5,000 at 22% APR, the first payment is $141.67. Because it falls as the balance falls, the debt takes 230 months, just over 19 years, and costs about $8,100 in interest. If you kept paying a steady $141.67 instead of letting it drop, you would be done in 58 months.

## How to pay off a credit card faster

- **Fix your payment.** Choose an amount and keep it there when the minimum goes down.
- **Stop adding to the balance.** New purchases push the finish date back.
- **Target the highest rate first** if you have several cards. Pay the minimum on the rest, then move the freed-up money to the next card.
- **Check the cost of a balance transfer.** A lower rate helps only if it saves more than the transfer fee and you clear the debt before the offer ends.

Need to find the extra money? Split your pay with the [50/30/20 budget calculator](/50-30-20-budget-calculator/). For fixed-term borrowing, use the [loan EMI calculator](/loan-emi-calculator/), and once the card is clear, turn the same payment into savings with the [savings goal calculator](/savings-goal-calculator/).
