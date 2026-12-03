---
title: "Loan EMI Calculator: Monthly Payment and Total Interest"
listTitle: "Loan EMI calculator"
description: "Calculate the monthly instalment (EMI) for a car, home or personal loan from the amount, interest rate and term, with total interest and total repayment."
category: Money
featured: true
order: 4
answer: "The monthly payment (EMI) is P × r × (1 + r)^n ÷ ((1 + r)^n − 1), where P is the loan amount, r is the monthly interest rate (annual rate ÷ 12 ÷ 100) and n is the number of months."
faq:
  - q: "What is EMI?"
    a: "EMI stands for equated monthly instalment: a fixed payment that covers interest and part of the loan each month until it is repaid."
  - q: "Does a longer term lower the total cost?"
    a: "No. A longer term lowers each monthly payment but increases the total interest you pay."
type: tool
appCategory: FinanceApplication
date: 2026-12-01
---

<div class="tool">
<div class="row"><label>Loan amount<input id="p" type="number" value="50000"></label><label>Interest rate (% per year)<input id="r" type="number" value="7.5" step="0.1"></label><label>Term (years)<input id="y" type="number" value="5"></label></div><div class="result" id="out"></div></div>
<script>function n(id){return parseFloat(document.getElementById(id).value)||0}function f(x,d){return x.toLocaleString("en-US",{minimumFractionDigits:d??2,maximumFractionDigits:d??2})}
function c(){var P=n("p"),r=n("r")/1200,N=n("y")*12,o=document.getElementById("out");if(!(P>0&&N>0)){o.innerHTML="Enter an amount and term.";return}
var e=r?P*r*Math.pow(1+r,N)/(Math.pow(1+r,N)-1):P/N,tot=e*N;o.innerHTML="Monthly payment<span class=big>"+f(e)+"</span>Total interest "+f(tot-P)+" · Total repaid "+f(tot)+" over "+N+" months"}
document.querySelectorAll(".tool input").forEach(function(i){i.addEventListener("input",c)});c();</script>

## Example

A loan of 50,000 at 7.5% a year over 5 years (60 months) costs about **1,001.90 a month**. Over the full term you repay about 60,114, so the interest is roughly 10,114.

## How to lower your total interest

- Choose the shortest term you can comfortably afford.
- Make extra payments early, when most of each instalment is interest.
- Compare the APR, which includes fees, not just the headline rate.
