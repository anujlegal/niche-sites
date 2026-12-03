---
title: "UAE Gratuity Calculator 2026: End of Service Benefits"
listTitle: "UAE gratuity calculator"
description: "Work out your UAE end of service gratuity under Article 51 of the UAE Labour Law: 21 days of basic salary per year for the first five years, 30 days after, capped at two years' pay."
category: Work
featured: true
order: 1
answer: "Under the UAE Labour Law, private-sector employees with at least one year of service get 21 days of basic salary for each of the first five years and 30 days for each year after that, pro-rated for part years, and the total cannot exceed two years of wages. Daily basic pay is the monthly basic salary divided by 30."
faq:
  - q: "Is UAE gratuity calculated on basic or gross salary?"
    a: "On the last basic salary only. Housing, transport and other allowances are not included."
  - q: "Do I get gratuity if I resign?"
    a: "Under the current law, an employee who resigns after completing at least one year of continuous service is still entitled to the full gratuity formula."
  - q: "Is there gratuity for less than one year of service?"
    a: "No. Gratuity starts once you complete one year of continuous service."
sources:
  - title: "UAE Government portal: End of service benefits in the private sector"
    url: "https://beta.government.ae/information-and-services/jobs/end-of-service-benefits-for-employees-in-the-private-sector"
  - title: "Gulf News: UAE gratuity calculation guide"
    url: "https://gulfnews.com/living-in-uae/ask-us/uae-gratuity-calculation-guide-2026-1.500532178"
type: tool
appCategory: FinanceApplication
date: 2026-12-01
---

<div class="tool">
<div class="row"><label>Last basic salary (AED / month)<input id="bs" type="number" value="10000" min="0"></label><label>Start date<input id="sd" type="date" value="2019-01-01"></label><label>Last working day<input id="ed" type="date" value="2026-12-31"></label></div>
<div class="result" id="out"></div></div>
<script>function n(id){return parseFloat(document.getElementById(id).value)||0}function f(x,d){return x.toLocaleString("en-US",{minimumFractionDigits:d??2,maximumFractionDigits:d??2})}
function c(){var b=n("bs"),s=new Date(document.getElementById("sd").value),e=new Date(document.getElementById("ed").value);var days=(e-s)/864e5+1,yrs=days/365,daily=b/30;var o=document.getElementById("out");
if(!(yrs>0)){o.innerHTML="Check the dates.";return}
if(yrs<1){o.innerHTML="<span class=big>AED 0</span>Less than one year of service, so no gratuity is due yet.";return}
var f5=Math.min(yrs,5),rest=Math.max(0,yrs-5),g=daily*21*f5+daily*30*rest,cap=b*24,capped=g>cap;g=Math.min(g,cap);
o.innerHTML="Estimated gratuity<span class=big>AED "+f(g)+"</span>Service: "+f(yrs,2)+" years · Daily basic pay AED "+f(daily)+"<br>First 5 years: "+f(f5,2)+" × 21 days · After 5 years: "+f(rest,2)+" × 30 days"+(capped?"<br>Capped at two years of basic pay.":"")}
document.querySelectorAll(".tool input").forEach(function(i){i.addEventListener("input",c)});c();</script>

## The formula

**Daily basic pay** = monthly basic salary ÷ 30

**Gratuity** = (daily pay × 21 × years up to 5) + (daily pay × 30 × years after 5)

Part years are counted pro rata, and the total is capped at 24 months of basic salary.

## Worked example

Basic salary AED 9,000, eight years of service:

| Step | Calculation | Amount |
| --- | --- | --- |
| Daily basic pay | 9,000 ÷ 30 | AED 300 |
| First 5 years | 300 × 21 × 5 | AED 31,500 |
| Next 3 years | 300 × 30 × 3 | AED 27,000 |
| Total gratuity | | AED 58,500 |

This calculator covers full-time private-sector employees under the federal labour law. Government employees, UAE nationals covered by pension schemes and some free zones such as DIFC follow different rules.
