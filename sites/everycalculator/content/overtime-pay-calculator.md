---
title: 'Overtime Pay Calculator: Time and a Half, Double Time'
listTitle: Overtime pay
description: Work out overtime pay at time and a half or double time from your hourly rate and hours. See weekly gross pay, plus the US federal and California overtime rules.
category: Work
type: tool
appCategory: FinanceApplication
featured: true
order: 18
answer: "Overtime pay = hourly rate × overtime multiplier × overtime hours. At $20 an hour, time and a half is $30, so 8 overtime hours pay $240. Added to 40 regular hours ($800), the week comes to $1,040 before tax. Under US federal law, covered non-exempt workers get at least 1.5 times their regular rate for hours over 40 in a workweek."
date: 2026-12-15
faq:
- q: What is time and a half for $15, $20 and $25 an hour?
  a: Multiply by 1.5. $15 becomes $22.50, $20 becomes $30 and $25 becomes $37.50 an hour.
- q: Is overtime based on 40 hours a week or 80 hours every two weeks?
  a: Under the federal Fair Labor Standards Act each workweek stands alone, and averaging over two or more weeks is not permitted. If you work 50 hours one week and 30 the next, the first week has 10 overtime hours.
- q: Do I get overtime for working weekends or holidays?
  a: Not automatically under federal law. Saturday, Sunday and holiday hours count like any others, so overtime starts only once you pass 40 hours in the workweek. Your state, contract or employer may offer more.
- q: Is overtime taxed in the US?
  a: Overtime is still income, but the IRS says eligible workers may deduct the part of qualified overtime that exceeds their regular rate, up to $12,500 a year or $25,000 on a joint return. The deduction phases out above $150,000 of modified adjusted gross income, or $300,000 for joint filers.
sources:
- title: 'U.S. Department of Labor: Fact Sheet 23, Overtime Pay Requirements of the FLSA (revised Oct 2019, checked Dec 2026)'
  url: https://www.dol.gov/agencies/whd/fact-sheets/23-flsa-overtime-pay
- title: 'California Labor Commissioner: Overtime FAQ (checked Dec 2026)'
  url: https://www.dir.ca.gov/dlse/faq_overtime.htm
- title: 'IRS: What to know about the No Tax on Overtime deduction (reviewed Sep 2026)'
  url: https://www.irs.gov/newsroom/what-to-know-about-the-no-tax-on-overtime-deduction
---

<div class="tool" id="ot">
<div class="row"><label>Hourly rate<input id="rate" type="number" value="20" min="0" step="any"></label><label>Regular hours<input id="reg" type="number" value="40" min="0" step="any"></label></div>
<div class="row"><label>Overtime hours<input id="oh" type="number" value="8" min="0" step="any"></label><label>Overtime multiplier<input id="om" type="number" value="1.5" min="1" step="0.05"></label><label>Double time hours<input id="dh" type="number" value="0" min="0" step="any"></label></div>
<div class="result" id="out" aria-live="polite"></div></div>
<script>
function otCalc(rate,reg,oh,om,dh){var r=rate*reg,o=rate*om*oh,d=rate*2*dh;return{reg:r,ot:o,dt:d,total:r+o+d,otRate:rate*om,premium:rate*(om-1)*oh+rate*dh,hours:reg+oh+dh}}
function otRun(){var g=function(id){return Math.max(0,parseFloat(document.getElementById(id).value)||0)},f=function(v){return v.toLocaleString("en-US",{minimumFractionDigits:2,maximumFractionDigits:2})};
var x=otCalc(g("rate"),g("reg"),g("oh"),Math.max(1,g("om")),g("dh"));
document.getElementById("out").innerHTML="Total gross pay<span class=big>"+f(x.total)+"</span>Regular "+f(x.reg)+" · Overtime "+f(x.ot)+(x.dt?" · Double time "+f(x.dt):"")+"<br>Overtime rate "+f(x.otRate)+" an hour · Extra earned above your normal rate "+f(x.premium)+"<br>Average "+(x.hours?f(x.total/x.hours):"0.00")+" an hour over "+x.hours+" hours"}
document.querySelectorAll("#ot input").forEach(function(i){i.addEventListener("input",otRun)});otRun();
</script>

Enter hours for one workweek. The result is gross pay, before tax and deductions, and works in any currency. Change the multiplier if your contract uses another rate, such as 1.25.

## How do you calculate overtime pay?

1. **Overtime rate** = hourly rate × multiplier (1.5 for time and a half)
2. **Overtime pay** = overtime rate × overtime hours
3. **Total pay** = (hourly rate × regular hours) + overtime pay

## Worked example: 48 hours at $20

| Step | Working | Result |
| --- | --- | --- |
| Regular pay | 40 × $20 | $800.00 |
| Overtime rate | $20 × 1.5 | $30.00 |
| Overtime pay | 8 × $30 | $240.00 |
| Total for the week | 800 + 240 | $1,040.00 |

Of the $240, $160 is what those hours would pay at the normal rate and $80 is the overtime premium.

## Time and a half and double time chart

| Hourly rate | Time and a half | Double time | 40 hours + 10 overtime at 1.5 |
| --- | --- | --- | --- |
| $12 | $18.00 | $24.00 | $660.00 |
| $15 | $22.50 | $30.00 | $825.00 |
| $18 | $27.00 | $36.00 | $990.00 |
| $20 | $30.00 | $40.00 | $1,100.00 |
| $22 | $33.00 | $44.00 | $1,210.00 |
| $25 | $37.50 | $50.00 | $1,375.00 |
| $30 | $45.00 | $60.00 | $1,650.00 |
| $35 | $52.50 | $70.00 | $1,925.00 |
| $40 | $60.00 | $80.00 | $2,200.00 |

## When does overtime start under US federal law?

The Fair Labor Standards Act (FLSA) sets the minimum for covered, non-exempt employees:

- Hours over 40 in a workweek are paid at no less than 1.5 times the regular rate.
- A workweek is a fixed, repeating period of 168 hours. It does not have to match the calendar week.
- Hours cannot be averaged over two or more weeks.
- Weekends, holidays and days off do not trigger overtime by themselves.

The **regular rate** can be higher than your basic hourly wage. It covers all pay for the work except certain payments the law excludes, so some bonuses and commissions can raise it. Some salaried staff are exempt, so check your status with your employer or the Department of Labor.

## How is California overtime different?

California adds daily limits for non-exempt workers:

| Hours | Rate |
| --- | --- |
| Over 8 and up to 12 in a workday | 1.5 times |
| Over 12 in a workday | 2 times |
| First 8 on the seventh day in a row in a workweek | 1.5 times |
| Over 8 on that seventh day | 2 times |
| Over 40 in a workweek | 1.5 times |

For example, a single 13-hour day at $20 is 8 hours at $20, 4 hours at $30 and 1 hour at $40. That is 160 + 120 + 40 = $320. Type 8, 4 and 1 into the boxes above to check it. Other states have their own rules, so look up yours.

## Which part of overtime counts for the US tax deduction?

Only the premium, meaning the pay above your regular rate. With time and a half that is one third of your overtime pay: $80 of the $240 in the example above. The calculator shows it as "Extra earned above your normal rate". You need a valid Social Security number, and married couples must file jointly. Extra pay that comes only from state law or a contract, such as the top half of double time, may not qualify, so check the IRS page in the sources before you claim.

To turn your normal wage into a yearly figure, use the [hourly to salary calculator](/hourly-to-salary-calculator/). To add up shift times and breaks first, use the [time duration calculator](/time-duration-calculator/).
