---
title: 'Compound Interest Calculator With Monthly Contributions'
listTitle: Compound interest
description: See how savings grow with compound interest. Enter a starting amount, monthly deposit, interest rate, years and compounding to get the future value and interest earned.
category: Money
type: tool
appCategory: FinanceApplication
featured: true
order: 8
answer: "Compound interest uses A = P(1 + r/n)^(nt), where P is the starting amount, r the yearly rate, n how often interest compounds and t the years. $10,000 at 5% compounded monthly for 10 years grows to $16,470.09. Adding $200 a month brings the total to $47,526.55, of which $13,526.55 is interest."
date: 2026-12-03
faq:
- q: What is the formula for compound interest?
  a: A = P(1 + r/n)^(nt). Multiply the principal by one plus the rate per period, raised to the number of periods. Regular deposits are added with the future value of an annuity formula, which the calculator handles for you.
- q: How often is interest compounded on a savings account?
  a: It depends on the account. Many savings accounts compound daily or monthly, and the account terms will say which. More frequent compounding earns slightly more at the same stated rate.
- q: How long does it take to double money with compound interest?
  a: A quick estimate is the Rule of 72. Divide 72 by the yearly rate, so at 6% money roughly doubles in 12 years. The exact answer at 6% compounded yearly is 11.9 years.
- q: Does this include taxes or fees?
  a: No. It assumes a fixed rate with no tax, fees or withdrawals. Real returns on investments change from year to year.
sources:
- title: 'Investor.gov (SEC): Compound Interest Calculator (Dec 2026)'
  url: https://www.investor.gov/financial-tools-calculators/calculators/compound-interest-calculator
- title: 'Investor.gov (SEC): Compound Interest glossary (Dec 2026)'
  url: https://www.investor.gov/introduction-investing/investing-basics/glossary/compound-interest
---

<div class="tool">
<div class="row"><label>Starting amount<input id="p" type="number" value="10000" min="0"></label><label>Monthly deposit<input id="pm" type="number" value="200" min="0"></label><label>Interest rate (% per year)<input id="r" type="number" value="5" step="0.01" min="0"></label></div>
<div class="row"><label>Years<input id="y" type="number" value="10" min="0" step="1"></label><label>Compounding<select id="n"><option value="1">Yearly</option><option value="4">Quarterly</option><option value="12" selected>Monthly</option><option value="365">Daily</option></select></label></div>
<div class="result" id="out"></div></div>
<script>
function ciCalc(P,PM,rate,years,n){var r=rate/100,t=years,months=Math.round(12*t);
var lump=P*Math.pow(1+r/n,n*t);var im=Math.pow(1+r/n,n/12)-1;var dep=im===0?PM*months:PM*(Math.pow(1+im,months)-1)/im;
var fv=lump+dep,paid=P+PM*months;return{fv:fv,paid:paid,interest:fv-paid}}
function ciRun(){var g=function(id){return parseFloat(document.getElementById(id).value)||0};
var x=ciCalc(g("p"),g("pm"),g("r"),g("y"),g("n")),f=function(v){return v.toLocaleString("en-US",{minimumFractionDigits:2,maximumFractionDigits:2})};
document.getElementById("out").innerHTML="Future value<span class=big>"+f(x.fv)+"</span>You put in "+f(x.paid)+" · Interest earned "+f(x.interest)}
document.querySelectorAll(".tool input,.tool select").forEach(function(i){i.addEventListener("input",ciRun)});ciRun();
</script>

The calculator assumes deposits go in at the end of each month and the rate stays the same for the whole period.

## How does compound interest work?

Each period, interest is added to your balance, and the next period's interest is worked out on that bigger balance. You earn interest on your interest, so growth speeds up the longer the money stays invested.

**Starting amount:** A = P × (1 + r/n)^(n × t)

- **P** is the starting amount
- **r** is the yearly rate as a decimal (5% = 0.05)
- **n** is how many times a year interest compounds (12 for monthly)
- **t** is the number of years

**Monthly deposits:** each deposit grows by the same rule for the months it stays in. Added together that is PMT × ((1 + i)^m − 1) ÷ i, where PMT is the monthly deposit, i the effective monthly rate and m the number of months.

## Worked example: $10,000 at 5% for 10 years

| Step | Working | Result |
| --- | --- | --- |
| Rate per month | 0.05 ÷ 12 | 0.0041667 |
| Number of months | 12 × 10 | 120 |
| Growth factor | 1.0041667^120 | 1.6470 |
| Starting amount grows to | 10,000 × 1.6470 | $16,470.09 |
| $200 a month grows to | 200 × (1.6470 − 1) ÷ 0.0041667 | $31,056.46 |
| Total | 16,470.09 + 31,056.46 | $47,526.55 |

You paid in $34,000 ($10,000 plus 120 deposits of $200), so $13,526.55 is interest.

## How much difference does compounding frequency make?

$10,000 at 5% for 10 years with no deposits:

| Compounding | Final balance |
| --- | --- |
| Yearly | $16,288.95 |
| Quarterly | $16,436.19 |
| Monthly | $16,470.09 |
| Daily | $16,486.65 |

The rate and the time matter far more than the compounding schedule. When comparing savings accounts, look at the APY, which already includes compounding.

## The Rule of 72

Divide 72 by the yearly rate to estimate how many years it takes to double your money: about 12 years at 6%, 9 years at 8%. It is an estimate, close enough for quick planning.

Related tools: the [loan EMI calculator](/loan-emi-calculator/) shows compound interest working against you on a loan, and the [percentage calculator](/percentage-calculator/) handles quick growth percentages.
