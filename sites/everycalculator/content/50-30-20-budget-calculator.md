---
title: '50/30/20 Budget Calculator: Split Your Take-Home Pay'
listTitle: 50/30/20 budget
description: "Split your after-tax pay into needs, wants and savings with the 50/30/20 rule. Enter weekly, biweekly or monthly pay and compare it with your real spending."
category: Money
type: tool
appCategory: FinanceApplication
featured: true
order: 23
answer: "The 50/30/20 rule splits take-home pay three ways: 50% for needs, 30% for wants and 20% for savings and extra debt payments. On $4,000 a month after tax, that is $2,000 for needs, $1,200 for wants and $800 for savings. Use your pay after tax, not your gross salary."
date: 2026-12-16
faq:
- q: Is the 50/30/20 rule based on gross or net income?
  a: "Net income, meaning what reaches your bank account after tax. If retirement contributions come out of your pay before you get it, you can add them back to your income and count them in the 20%."
- q: Are groceries a need or a want?
  a: "Groceries are a need. Restaurant meals, takeaways and coffee out are wants. If you want to be strict, count a basic weekly shop as a need and treats as a want."
- q: Does the 20% include debt payments?
  a: "Only the extra. Experian puts minimum debt payments in needs, because you must make them, and anything you pay above the minimum in the 20% category."
- q: What if my rent alone is more than 50%?
  a: "Change the percentages to fit, for example 60/20/20 or 70/20/10, and treat 50/30/20 as a direction to move in. The calculator lets you edit all three numbers."
sources:
- title: 'Experian: What Is the 50/30/20 Budget Rule? (Apr 2026)'
  url: https://www.experian.com/blogs/ask-experian/what-is-the-50-30-20-rule/
- title: "Kiplinger: Does the 50-30-20 Budget Rule Still Work in Today's Economy? (updated Jul 2026)"
  url: https://www.kiplinger.com/personal-finance/how-to-save-money/50-30-20-budget-rule-save-money
---

<div class="tool" id="bud">
<div class="row"><label>Take-home pay (after tax)<input id="inc" type="number" value="4000" min="0" step="any"></label><label>How often you are paid<select id="fq"><option value="12">Monthly</option><option value="26">Every 2 weeks</option><option value="24">Twice a month</option><option value="52">Weekly</option><option value="1">Yearly</option></select></label></div>
<div class="row"><label>Needs %<input id="pn" type="number" value="50" min="0" max="100" step="any"></label><label>Wants %<input id="pw" type="number" value="30" min="0" max="100" step="any"></label><label>Savings %<input id="ps" type="number" value="20" min="0" max="100" step="any"></label></div>
<div class="row"><label>What you spend on needs a month (optional)<input id="an" type="number" min="0" step="any" placeholder="e.g. 2300"></label><label>What you spend on wants a month (optional)<input id="aw" type="number" min="0" step="any" placeholder="e.g. 900"></label></div>
<div class="result" id="out" aria-live="polite"></div></div>
<script>
function budgetSplit(pay,perYear,n,w,s){var m=pay*perYear/12;return{monthly:m,needs:m*n/100,wants:m*w/100,savings:m*s/100}}
(function(){var $=function(i){return document.getElementById(i)},g=function(i){return Math.max(0,parseFloat($(i).value)||0)};
function f(x){return x.toLocaleString("en-US",{minimumFractionDigits:2,maximumFractionDigits:2})}
function gap(name,limit,spent){var d=limit-spent;return "<br>"+name+": you spend "+f(spent)+", "+(Math.abs(d)<0.005?"right on target":d>0?f(d)+" under the target":f(-d)+" over the target")}
function run(){var o=$("out"),q=+$("fq").value,a=g("pn"),b=g("pw"),c=g("ps"),sum=Math.round((a+b+c)*100)/100;
if(Math.abs(sum-100)>0.001){o.textContent="The three percentages add up to "+sum+"%. Change them so they total 100%.";return}
var r=budgetSplit(g("inc"),q,a,b,c),h="Monthly plan<span class=big>"+f(r.needs)+" / "+f(r.wants)+" / "+f(r.savings)+"</span>Needs "+f(r.needs)+" ("+a+"%) · Wants "+f(r.wants)+" ("+b+"%) · Savings "+f(r.savings)+" ("+c+"%)";
if(q!==12)h+="<br>Average monthly income "+f(r.monthly);
if(q!==12&&q!==1)h+="<br>From each payday: needs "+f(g("inc")*a/100)+" · wants "+f(g("inc")*b/100)+" · savings "+f(g("inc")*c/100);
h+="<br>Savings in a year: "+f(r.savings*12);
var hn=$("an").value!=="",hw=$("aw").value!=="";if(hn)h+=gap("Needs",r.needs,g("an"));if(hw)h+=gap("Wants",r.wants,g("aw"));
if(hn&&hw){var left=r.monthly-g("an")-g("aw");h+="<br>"+(left>=0?"Left for savings: "+f(left)+(r.monthly?" ("+f(left/r.monthly*100)+"% of income)":""):"You are spending "+f(-left)+" more than you earn each month")}
o.innerHTML=h}
document.querySelectorAll("#bud input,#bud select").forEach(function(i){i.addEventListener("input",run)});run()})();
</script>

Type what lands in your account. Nothing you enter leaves this page.

## What is the 50/30/20 rule?

It is a simple budget with three buckets instead of dozens of categories. Senator Elizabeth Warren and her daughter Amelia Warren Tyagi made it popular in their book *All Your Worth: The Ultimate Lifetime Money Plan*.

| Bucket | Share | What goes in it |
| --- | --- | --- |
| Needs | 50% | Rent or mortgage, utilities, groceries, transport, insurance, childcare, medical care, minimum debt payments |
| Wants | 30% | Eating out, streaming, holidays, hobbies, upgrades |
| Savings and debt | 20% | Emergency fund, retirement, investments, debt payments above the minimum |

## 50/30/20 split by monthly take-home pay

| Take-home pay | Needs (50%) | Wants (30%) | Savings (20%) |
| --- | --- | --- | --- |
| $2,000 | $1,000 | $600 | $400 |
| $2,500 | $1,250 | $750 | $500 |
| $3,000 | $1,500 | $900 | $600 |
| $4,000 | $2,000 | $1,200 | $800 |
| $5,000 | $2,500 | $1,500 | $1,000 |
| $6,000 | $3,000 | $1,800 | $1,200 |
| $8,000 | $4,000 | $2,400 | $1,600 |

The split is the same in pounds, dirhams or any other currency.

## How do I use it if I am paid every two weeks?

Multiply one paycheck by 26 and divide by 12 to get an average month. A $1,800 biweekly paycheck is $1,800 × 26 ÷ 12 = **$3,900 a month**, which splits into $1,950, $1,170 and $780.

Two months a year bring a third paycheck. If you budget from two paychecks ($3,600) and treat the extra ones as savings, the plan is easier to stick to.

## Worked example: needs are too high

Maya takes home $4,000 a month. She spends $2,300 on needs and $900 on wants.

1. **Needs target:** $4,000 × 0.50 = $2,000, so she is $300 over.
2. **Wants target:** $4,000 × 0.30 = $1,200, so she is $300 under.
3. **Left for savings:** $4,000 − $2,300 − $900 = $800, exactly 20%.

Her needs are above the guide, but lower wants cover the gap and savings stay on target. The rule is doing its job.

## When does 50/30/20 not fit?

- **High rent or a lower income.** Needs can take 60% or 70%. Start with a small savings share and raise it when pay goes up.
- **Expensive debt.** Kiplinger suggests putting the full 20% towards high-interest debt. The [credit card payoff calculator](/credit-card-payoff-calculator/) shows how much sooner it ends.
- **High income.** If needs take only 35%, there is no reason to spend more. Move the difference to savings.

## Need or want? A quick test

Ask what happens if you stop paying for it next month. If you would lose your home, your job, your health or your cover, or break a contract, it is a need. If you would only miss it, it is a want. Basic phone service is a need for most people. The newest phone is a want.

Not sure of your take-home pay? UK workers can use the [UK salary after tax calculator](/uk-salary-after-tax-calculator/), and hourly workers can start with [hourly to salary](/hourly-to-salary-calculator/). To put a date on the 20%, try the [savings goal calculator](/savings-goal-calculator/).
