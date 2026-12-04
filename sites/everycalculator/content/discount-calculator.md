---
title: 'Discount Calculator: Sale Price and Money Saved'
listTitle: Discount calculator
description: Find the sale price after a percentage discount, including stacked deals like an extra 10% off. See the final price, the amount saved and the real total discount.
category: Money
type: tool
appCategory: FinanceApplication
order: 10
answer: "To find a sale price, multiply the original price by (1 minus the discount as a decimal). An $80 item at 25% off costs $80 × 0.75 = $60, so you save $20. An extra 10% off is taken from the $60, not the $80, so the final price is $54 and the total discount is 32.5%, not 35%."
date: 2026-12-04
faq:
- q: How do I calculate 20% off a price?
  a: Multiply the price by 0.8. For a $45 item, 45 × 0.8 = $36, so you save $9. To find just the saving, multiply by 0.2 instead.
- q: Is 25% off plus an extra 10% off the same as 35% off?
  a: No. The second discount applies to the already reduced price, so 25% then 10% works out to 32.5% off the original. Two stacked discounts always add up to a little less than their sum.
- q: How do I find the original price from a sale price?
  a: Divide the sale price by (1 minus the discount). If a jacket costs $63 after 30% off, the original price was 63 ÷ 0.7 = $90.
- q: Does the discount apply before or after sales tax?
  a: In most US stores the discount comes off first and sales tax is charged on the lower price. Use the [sales tax calculator](/sales-tax-calculator/) on the sale price to get what you will pay at the till.
---

<div class="tool">
<div class="row"><label>Original price<input id="p" type="number" value="80" min="0" step="0.01"></label><label>Discount (% off)<input id="d1" type="number" value="25" min="0" max="100" step="0.1"></label><label>Extra discount (% off, optional)<input id="d2" type="number" value="10" min="0" max="100" step="0.1"></label></div>
<div class="result" id="out"></div></div>
<script>
function discCalc(price,d1,d2){d1=Math.min(Math.max(d1,0),100);d2=Math.min(Math.max(d2,0),100);var fin=price*(1-d1/100)*(1-d2/100);var saved=price-fin;var pct=price>0?saved/price*100:0;return{fin:fin,saved:saved,pct:pct}}
function discRun(){var g=function(id){return parseFloat(document.getElementById(id).value)||0};
var x=discCalc(g("p"),g("d1"),g("d2")),f=function(v){return v.toLocaleString("en-US",{minimumFractionDigits:2,maximumFractionDigits:2})};
document.getElementById("out").innerHTML="Sale price<span class=big>"+f(x.fin)+"</span>You save "+f(x.saved)+" · Total discount "+(Math.round(x.pct*100)/100)+"%"}
document.querySelectorAll(".tool input").forEach(function(i){i.addEventListener("input",discRun)});discRun();
</script>

Leave the extra discount at 0 for a single percentage off. Results are rounded to the cent for display.

## How do you calculate a discount?

**Sale price = original price × (1 − discount ÷ 100)**

**Amount saved = original price − sale price**

So 30% off means you pay 70% of the price. On a $120 pair of shoes, 120 × 0.70 = $84, and you save $36.

## How do stacked discounts work?

Stores often advertise "an extra 20% off sale prices". Each discount is taken from the price left after the one before it:

**Final price = price × (1 − first ÷ 100) × (1 − second ÷ 100)**

| Deal | Working on $100 | Final price | Real discount |
| --- | --- | --- | --- |
| 25% off | 100 × 0.75 | $75.00 | 25% |
| 25% then 10% off | 100 × 0.75 × 0.90 | $67.50 | 32.5% |
| 30% then 20% off | 100 × 0.70 × 0.80 | $56.00 | 44% |
| 40% then 15% off | 100 × 0.60 × 0.85 | $51.00 | 49% |
| 50% then 50% off | 100 × 0.50 × 0.50 | $25.00 | 75% |

The order does not matter: 10% then 25% gives the same $67.50.

## Quick ways to work out percent off in your head

- **10% off:** move the decimal point one place left and subtract. $35 becomes $35 − $3.50 = $31.50.
- **20% off:** find 10% and double it. On $35 that is $7, so you pay $28.
- **25% off:** divide by 4 and subtract. $48 ÷ 4 = $12, so you pay $36.
- **50% off:** halve it.

## Worked example: Black Friday leftovers

A coat is $150 with 40% off, and the checkout adds a 15% code.

| Step | Working | Result |
| --- | --- | --- |
| First discount | 150 × 0.60 | $90.00 |
| Extra code | 90 × 0.85 | $76.50 |
| Saved | 150 − 76.50 | $73.50 |
| Real discount | 73.50 ÷ 150 | 49% |

To compare two prices quickly by percentage, try the [percentage calculator](/percentage-calculator/). If you are splitting a restaurant bill instead, the [tip calculator](/tip-calculator/) does the sharing for you.
