---
title: 'Mortgage Payment Calculator: Monthly Payment and Interest'
listTitle: Mortgage payment
description: Estimate your monthly mortgage payment from home price, down payment, rate and term, with property tax, insurance and HOA, plus total interest over the loan.
category: Money
type: tool
appCategory: FinanceApplication
featured: true
order: 9
answer: "The monthly principal and interest payment is M = L × i ÷ (1 − (1 + i)^−n), where L is the loan amount, i the monthly rate and n the number of payments. A $320,000 loan at 6.5% for 30 years costs $2,022.62 a month before property tax and insurance, and $408,142 in interest over the full term."
date: 2026-12-03
faq:
- q: What is included in a monthly mortgage payment?
  a: Usually principal and interest, plus property taxes and homeowner's insurance if your lender collects them through escrow. This is often called PITI. Mortgage insurance and HOA dues can add to the total.
- q: How much does a 1% higher rate add to the payment?
  a: On a $320,000, 30-year loan, going from 6.5% to 7.5% raises principal and interest from $2,022.62 to $2,237.49 a month, about $215 more.
- q: Is a 15-year mortgage cheaper than a 30-year?
  a: The monthly payment is higher, but you pay far less interest. At 6.5% on $320,000, a 15-year loan costs $2,787.54 a month and about $181,758 in interest, against $408,142 on a 30-year loan at the same rate. 15-year rates are often lower too.
- q: Does this calculator include PMI?
  a: Not as a separate field. If your down payment is under 20% on a conventional loan, add your lender's quoted mortgage insurance to the HOA and other monthly costs box.
sources:
- title: 'CFPB: What is PITI? (Dec 2026)'
  url: https://www.consumerfinance.gov/ask-cfpb/what-is-piti-en-152/
- title: 'CFPB: Principal and interest payment vs total monthly payment (Dec 2026)'
  url: https://www.consumerfinance.gov/ask-cfpb/on-a-mortgage-whats-the-difference-between-my-principal-and-interest-payment-and-my-total-monthly-payment-en-1941/
---

<div class="tool">
<div class="row"><label>Home price<input id="hp" type="number" value="400000" min="0"></label><label>Down payment<input id="dp" type="number" value="80000" min="0"></label><label>Interest rate (%)<input id="r" type="number" value="6.5" step="0.01" min="0"></label><label>Term<select id="t"><option value="30">30 years</option><option value="20">20 years</option><option value="15">15 years</option><option value="10">10 years</option></select></label></div>
<div class="row"><label>Property tax per year<input id="tax" type="number" value="4800" min="0"></label><label>Home insurance per year<input id="ins" type="number" value="1800" min="0"></label><label>HOA and other per month<input id="hoa" type="number" value="0" min="0"></label></div>
<div class="result" id="out"></div></div>
<script>
function mortCalc(L,rate,years){var n=years*12,i=rate/100/12;if(!(L>0&&n>0))return{pi:0,interest:0,n:n};var pi=i===0?L/n:L*i/(1-Math.pow(1+i,-n));return{pi:pi,interest:pi*n-L,n:n}}
function mortRun(){var g=function(id){return parseFloat(document.getElementById(id).value)||0};
var L=Math.max(0,g("hp")-g("dp")),x=mortCalc(L,g("r"),g("t")),extra=g("tax")/12+g("ins")/12+g("hoa"),f=function(v){return v.toLocaleString("en-US",{minimumFractionDigits:2,maximumFractionDigits:2})};
document.getElementById("out").innerHTML="Total monthly payment<span class=big>"+f(x.pi+extra)+"</span>Principal and interest "+f(x.pi)+" · Tax, insurance and HOA "+f(extra)+"<br>Loan amount "+f(L)+" · Total interest over "+g("t")+" years "+f(x.interest)}
document.querySelectorAll(".tool input,.tool select").forEach(function(i){i.addEventListener("input",mortRun)});mortRun();
</script>

Tax and insurance figures above are example amounts only. Use the numbers from your lender's Loan Estimate or your local tax assessor.

## How is a mortgage payment calculated?

M = L × i ÷ (1 − (1 + i)^−n)

- **L** is the loan amount (home price minus down payment)
- **i** is the monthly interest rate (yearly rate ÷ 12, as a decimal)
- **n** is the number of monthly payments (years × 12)

This gives principal and interest only. Your lender may also collect property taxes and homeowner's insurance each month and hold them in escrow. Principal, interest, taxes and insurance together are known as PITI.

## Worked example: $400,000 home, 20% down, 6.5% for 30 years

| Step | Working | Result |
| --- | --- | --- |
| Loan amount | 400,000 − 80,000 | $320,000 |
| Monthly rate | 0.065 ÷ 12 | 0.0054167 |
| Number of payments | 30 × 12 | 360 |
| Principal and interest | 320,000 × 0.0054167 ÷ (1 − 1.0054167^−360) | $2,022.62 |
| Tax and insurance | (4,800 + 1,800) ÷ 12 | $550.00 |
| Total monthly payment | 2,022.62 + 550.00 | $2,572.62 |

Over 360 payments you repay $728,142 in principal and interest, so $408,142 is interest.

## How do rate and term change the payment?

Principal and interest on a $320,000 loan:

| Rate | 30 years | 15 years |
| --- | --- | --- |
| 5.5% | $1,816.92 | $2,614.67 |
| 6.0% | $1,918.56 | $2,700.34 |
| 6.5% | $2,022.62 | $2,787.54 |
| 7.0% | $2,128.97 | $2,876.25 |
| 7.5% | $2,237.49 | $2,966.44 |

## Ways to lower your monthly payment

- **Bigger down payment:** every $10,000 less borrowed at 6.5% over 30 years cuts about $63 a month.
- **Longer term:** a 30-year loan has lower payments than a 15-year loan, but costs much more interest.
- **Shop for a rate:** compare Loan Estimates from several lenders on the same day.

Related: the [loan EMI calculator](/loan-emi-calculator/) uses the same formula for car and personal loans, and the [hourly to salary calculator](/hourly-to-salary-calculator/) helps check what you earn against the payment.
