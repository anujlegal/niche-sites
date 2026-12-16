---
title: 'UK Salary After Tax Calculator 2026-27: Take-Home Pay'
listTitle: UK salary after tax
description: "Work out your UK take-home pay for 2026-27. Enter your salary to see income tax, National Insurance, pension and student loan, by year, month and week."
category: Work
type: tool
appCategory: FinanceApplication
featured: true
order: 19
answer: "On a £30,000 salary in England, Wales or Northern Ireland, take-home pay for 2026-27 is about £25,119.60 a year, or £2,093.30 a month. That is after £3,486.00 income tax and £1,394.40 National Insurance, with the standard £12,570 personal allowance and no pension or student loan. Scotland has different income tax bands, so the figure there is slightly different."
date: 2026-12-16
faq:
- q: How much is £30,000 after tax in the UK?
  a: "About £25,119.60 a year or £2,093.30 a month in England, Wales and Northern Ireland for 2026-27. In Scotland it is about £25,154.53 a year. Both assume tax code 1257L and no pension or student loan."
- q: How much is £50,000 after tax?
  a: "About £39,519.60 a year or £3,293.30 a month in England, Wales and Northern Ireland, and about £38,023.55 a year in Scotland, before any pension or student loan."
- q: Is National Insurance different in Scotland?
  a: "No. National Insurance is the same across the UK. Only the income tax rates and bands on earnings are different in Scotland."
- q: Does a pension reduce the tax I pay?
  a: "Usually, yes. If your employer takes the contribution before tax, you pay no income tax on that part. With salary sacrifice you also save National Insurance, because your contractual pay is lower."
- q: Why does my payslip not match the calculator?
  a: "Common reasons are a tax code other than 1257L, bonuses or uneven pay, benefits such as a company car, pension on only part of your pay, or a job that started partway through the tax year."
sources:
- title: 'GOV.UK (HMRC): Rates and thresholds for employers 2026 to 2027 (updated 1 Dec 2026)'
  url: https://www.gov.uk/guidance/rates-and-thresholds-for-employers-2026-to-2027
- title: 'GOV.UK: Income Tax rates and Personal Allowances (checked Dec 2026)'
  url: https://www.gov.uk/income-tax-rates
- title: 'GOV.UK: Income Tax in Scotland (checked Dec 2026)'
  url: https://www.gov.uk/scottish-income-tax
---

<div class="tool" id="uk">
<div class="row"><label>Yearly salary before tax (£)<input id="sal" type="number" value="30000" min="0" step="any"></label><label>Where you live<select id="reg"><option value="ruk" selected>England, Wales or Northern Ireland</option><option value="sco">Scotland</option></select></label></div>
<div class="row"><label>Pension contribution (% of salary)<input id="pen" type="number" value="0" min="0" max="100" step="any"></label><label>How the pension is taken<select id="pm"><option value="np" selected>Before tax (net pay)</option><option value="ss">Salary sacrifice</option></select></label></div>
<div class="row"><label>Student loan<select id="sl"><option value="0" selected>None</option><option value="1">Plan 1</option><option value="2">Plan 2</option><option value="4">Plan 4</option><option value="5">Plan 5</option></select></label><label>Postgraduate loan<select id="pg"><option value="0" selected>No</option><option value="1">Yes</option></select></label></div>
<div class="result" id="out" aria-live="polite"></div></div>
<script>
function ukPay(o){var B={ruk:[[37700,.2],[125140,.4],[Infinity,.45]],sco:[[3967,.19],[16956,.2],[31092,.21],[62430,.42],[125140,.45],[Infinity,.48]]}[o.region],P={1:26900,2:29385,4:33795,5:25000};
var g=o.salary,pen=g*Math.min(100,o.pension||0)/100,nic=o.method==="ss"?g-pen:g,inc=g-pen;
var pa=Math.max(0,12570-Math.max(0,Math.floor((inc-100000)/2))),tx=Math.max(0,inc-pa),tax=0,lo=0;
B.forEach(function(b){if(tx>lo)tax+=(Math.min(tx,b[0])-lo)*b[1];lo=b[0]});
var ni=Math.max(0,Math.min(nic,50270)-12570)*.08+Math.max(0,nic-50270)*.02;
var sl=P[o.plan]?Math.max(0,nic-P[o.plan])*.09:0,pg=o.pg?Math.max(0,nic-21000)*.06:0;
return{gross:g,pension:pen,pa:pa,taxable:tx,tax:tax,ni:ni,sl:sl,pg:pg,net:g-pen-tax-ni-sl-pg}}
function ukRun(){var v=function(id){return document.getElementById(id).value},n=function(id){return Math.max(0,parseFloat(v(id))||0)},f=function(x){return "£"+x.toLocaleString("en-GB",{minimumFractionDigits:2,maximumFractionDigits:2})};
var r=ukPay({salary:n("sal"),region:v("reg"),pension:n("pen"),method:v("pm"),plan:+v("sl"),pg:v("pg")==="1"});
var rows=[["Salary",r.gross],["Income tax",r.tax],["National Insurance",r.ni]];if(r.pension)rows.push(["Pension",r.pension]);if(r.sl)rows.push(["Student loan",r.sl]);if(r.pg)rows.push(["Postgraduate loan",r.pg]);rows.push(["Take-home pay",r.net]);
document.getElementById("out").innerHTML="Take-home pay per month<span class=big>"+f(r.net/12)+"</span>"+f(r.net)+" a year · "+f(r.net/52)+" a week · you keep "+(r.gross?(r.net/r.gross*100).toFixed(1):"0.0")+"%<tab"+"le><thead><tr><th>Item</th><th>Year</th><th>Month</th></tr></thead><tbody>"+rows.map(function(x){return"<tr><td>"+x[0]+"</td><td>"+f(x[1])+"</td><td>"+f(x[1]/12)+"</td></tr>"}).join("")+"</tbody></tab"+"le>Personal allowance used: "+f(r.pa)}
document.querySelectorAll("#uk input,#uk select").forEach(function(i){i.addEventListener("input",ukRun)});ukRun();
</script>

This calculator uses the HMRC rates for the 2026-27 tax year, 6 April 2026 to 5 April 2027. It assumes you are an employee with one job, the standard personal allowance and National Insurance category A.

## How is UK take-home pay calculated?

1. **Taxable income** = salary minus pre-tax pension minus personal allowance (£12,570)
2. **Income tax** = each slice of taxable income × the rate for its band
3. **National Insurance** = 8% of pay between £12,570 and £50,270, plus 2% of anything above
4. **Take-home pay** = salary minus tax, National Insurance, pension and loan repayments

## Worked example: £50,000 in England

| Step | Working | Result |
| --- | --- | --- |
| Taxable income | £50,000 - £12,570 | £37,430 |
| Income tax | £37,430 × 20% | £7,486.00 |
| National Insurance | £37,430 × 8% | £2,994.40 |
| Take-home pay | £50,000 - £7,486.00 - £2,994.40 | £39,519.60 |
| Per month | £39,519.60 ÷ 12 | £3,293.30 |

## Salary after tax table, 2026-27

Yearly and monthly take-home pay with no pension or student loan.

| Salary | England, Wales, NI: year | Month | Scotland: year | Month |
| --- | --- | --- | --- | --- |
| £15,000 | £14,320 | £1,193 | £14,344 | £1,195 |
| £20,000 | £17,920 | £1,493 | £17,959 | £1,497 |
| £25,000 | £21,520 | £1,793 | £21,559 | £1,797 |
| £30,000 | £25,120 | £2,093 | £25,155 | £2,096 |
| £35,000 | £28,720 | £2,393 | £28,705 | £2,392 |
| £40,000 | £32,320 | £2,693 | £32,255 | £2,688 |
| £45,000 | £35,920 | £2,993 | £35,524 | £2,960 |
| £50,000 | £39,520 | £3,293 | £38,024 | £3,169 |
| £60,000 | £45,357 | £3,780 | £43,607 | £3,634 |
| £70,000 | £51,157 | £4,263 | £49,207 | £4,101 |
| £80,000 | £56,957 | £4,746 | £54,657 | £4,555 |
| £100,000 | £68,557 | £5,713 | £65,257 | £5,438 |
| £125,000 | £78,057 | £6,505 | £72,882 | £6,074 |

## What are the income tax bands for 2026-27?

These apply to taxable income, which is what is left after your personal allowance.

| England, Wales and Northern Ireland | Rate |
| --- | --- |
| Up to £37,700 | 20% |
| £37,701 to £125,140 | 40% |
| Above £125,140 | 45% |

| Scotland | Rate |
| --- | --- |
| Up to £3,967 | 19% |
| £3,968 to £16,956 | 20% |
| £16,957 to £31,092 | 21% |
| £31,093 to £62,430 | 42% |
| £62,431 to £125,140 | 45% |
| Above £125,140 | 48% |

## What happens when you earn over £100,000?

Your personal allowance falls by £1 for every £2 of income above £100,000, and it is gone at £125,140. In England, Wales and Northern Ireland that means each extra £100 earned in this range costs £60 in income tax and £2 in National Insurance, so you keep £38. Pre-tax pension contributions can bring your income back under the limit. Try it above with £110,000 and a 10% pension.

## How much is taken for a student loan?

| Loan | Yearly threshold | You repay |
| --- | --- | --- |
| Plan 1 | £26,900 | 9% above it |
| Plan 2 | £29,385 | 9% above it |
| Plan 4 | £33,795 | 9% above it |
| Plan 5 | £25,000 | 9% above it |
| Postgraduate loan | £21,000 | 6% above it |

On £35,000 with Plan 2, that is (£35,000 - £29,385) × 9% = £505.35 a year. You can repay a postgraduate loan at the same time as another plan.

## What this calculator leaves out

- Payroll works on each pay period, so your payslip can differ by small amounts from a yearly sum.
- Pensions based on only part of your pay, and "relief at source" pensions paid from your net pay, work differently.
- Marriage Allowance, taxable benefits, a second job and tax code changes are not included.

Paid by the hour? Find your yearly figure first with the [hourly to salary calculator](/hourly-to-salary-calculator/). To plan what to do with the money left over, try the [savings goal calculator](/savings-goal-calculator/).
