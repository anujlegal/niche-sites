---
title: 'Margin and Markup Calculator: Price, Cost and Profit'
listTitle: Margin and markup
description: "Find profit margin, markup and selling price from your cost. Enter any two numbers, see the profit, and use the margin to markup conversion chart."
category: Work
type: tool
appCategory: BusinessApplication
featured: true
order: 20
answer: "Margin is profit as a share of the selling price, and markup is profit as a share of the cost. If something costs $60 and sells for $100, the profit is $40, the margin is 40% and the markup is 66.67%. To price for a target margin, divide the cost by 1 minus the margin: $60 ÷ 0.60 = $100."
date: 2026-12-16
faq:
- q: Is a 50% markup the same as a 50% margin?
  a: "No. A 50% markup on a $10 cost gives a $15 price and a 33.33% margin. A 50% margin on the same cost needs a $20 price, which is a 100% markup."
- q: Can profit margin be more than 100%?
  a: "No. Margin compares profit with the selling price, so it stays below 100% as long as the item costs you something. Markup has no upper limit."
- q: How do I work out a price with a 30% margin?
  a: "Divide the cost by 0.70. An item that costs $35 needs a $50 price. Adding 30% to the cost gives $45.50, which is only a 23.08% margin."
- q: Should I include sales tax or VAT in the price?
  a: "No. Use prices without sales tax or VAT, because that money goes to the tax authority and is not part of your profit. Add the tax after you have set the price."
---

<div class="tool" id="mm">
<label>I know my<select id="mode"><option value="cp" selected>Cost and selling price</option><option value="cm">Cost and target margin</option><option value="cu">Cost and markup</option><option value="pm">Selling price and margin</option></select></label>
<div class="row"><label><span id="la">Cost</span><input id="a" type="number" value="60" min="0" step="any"></label><label><span id="lb">Selling price</span><input id="b" type="number" value="100" min="0" step="any"></label><label>Units sold (optional)<input id="u" type="number" value="1" min="0" step="1"></label></div>
<div class="result" id="out" aria-live="polite"></div></div>
<script>
function mmCalc(mode,a,b){var c,p;if(mode==="cp"){c=a;p=b}else if(mode==="cm"){if(b>=100)return null;c=a;p=a/(1-b/100)}else if(mode==="cu"){c=a;p=a*(1+b/100)}else{p=a;c=a*(1-b/100)}
var pr=p-c;return{cost:c,price:p,profit:pr,margin:p?pr/p*100:null,markup:c?pr/c*100:null}}
(function(){var $=function(i){return document.getElementById(i)},L={cp:["Cost","Selling price",60,100],cm:["Cost","Target margin (%)",60,40],cu:["Cost","Markup (%)",60,50],pm:["Selling price","Margin (%)",100,40]};
function f(x){return x.toLocaleString("en-US",{minimumFractionDigits:2,maximumFractionDigits:2})}
function run(){var m=$("mode").value,g=function(i){return Math.max(0,parseFloat($(i).value)||0)},r=mmCalc(m,g("a"),g("b")),u=g("u");
if(!r){$("out").textContent="A margin of 100% or more is not possible when the item has a cost. Enter a number below 100.";return}
var pc=function(x){return x===null?"n/a":f(x)+"%"},price=m==="cm"||m==="cu";
$("out").innerHTML=(price?"Selling price<span class=big>"+f(r.price)+"</span>":"Profit margin<span class=big>"+pc(r.margin)+"</span>")+"Margin "+pc(r.margin)+" · Markup "+pc(r.markup)+"<br>Cost "+f(r.cost)+" · Price "+f(r.price)+" · "+(r.profit<0?"Loss "+f(-r.profit):"Profit "+f(r.profit))+" per unit"+(u!==1?"<br>For "+u.toLocaleString("en-US")+" units: revenue "+f(r.price*u)+" · "+(r.profit<0?"loss "+f(-r.profit*u):"profit "+f(r.profit*u)):"")}
$("mode").addEventListener("input",function(){var x=L[this.value];$("la").textContent=x[0];$("lb").textContent=x[1];$("a").value=x[2];$("b").value=x[3];run()});
["a","b","u"].forEach(function(i){$(i).addEventListener("input",run)});run()})();
</script>

Pick the two numbers you know and type them in. It works in any currency. Use figures without sales tax or VAT.

## What is the difference between margin and markup?

Both describe the same profit. They only divide it by a different number.

- **Margin** = (price - cost) ÷ price × 100
- **Markup** = (price - cost) ÷ cost × 100

Because the price is higher than the cost, the margin is always the smaller percentage when you make a profit.

## Margin to markup conversion chart

| Margin you want | Markup to add | Price for a $100 cost |
| --- | --- | --- |
| 10% | 11.11% | $111.11 |
| 15% | 17.65% | $117.65 |
| 20% | 25.00% | $125.00 |
| 25% | 33.33% | $133.33 |
| 30% | 42.86% | $142.86 |
| 33.33% (one third) | 50.00% | $150.00 |
| 40% | 66.67% | $166.67 |
| 50% | 100.00% | $200.00 |
| 60% | 150.00% | $250.00 |
| 70% | 233.33% | $333.33 |
| 75% | 300.00% | $400.00 |
| 80% | 400.00% | $500.00 |

To convert without the chart: markup = margin ÷ (1 - margin), and margin = markup ÷ (1 + markup). Write the percentages as decimals, so 40% is 0.40.

## How do you calculate the selling price from a margin?

Divide the cost by 1 minus the margin. For a $24 item and a 40% margin:

1. Turn the margin into a decimal: 40% is 0.40
2. Subtract from 1: 1 - 0.40 = 0.60
3. Divide: $24 ÷ 0.60 = **$40**
4. Check: $40 - $24 = $16 profit, and 16 ÷ 40 = 40%

## Worked example: where shops lose money

A shop buys a mug for $8 and wants a 50% margin. If the owner adds 50%, the price is $12 and the profit is $4, a margin of only 33.33%. The right price is $8 ÷ 0.50 = $16, with $8 profit. On 200 mugs, that mix-up costs $800 in profit.

## Gross margin or net margin?

This tool gives **gross margin**, which uses only the direct cost of the item. **Net margin** also takes off rent, wages, card fees, advertising and tax. To get closer to the real result, include delivery, packaging and payment fees in the cost you enter.

## What happens to margin when you run a sale?

A discount comes straight out of profit. Take the $60 item sold at $100. With 20% off, the price is $80, the profit halves from $40 to $20 and the margin drops from 40% to 25%. Check the sale price with the [discount calculator](/discount-calculator/) and type it here as the selling price.

For other percentage sums, use the [percentage calculator](/percentage-calculator/). To add tax on top of your price, use the [sales tax calculator](/sales-tax-calculator/) or the [UAE VAT calculator](/uae-vat-calculator/).
