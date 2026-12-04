---
title: 'Sales Tax Calculator: Add or Remove Sales Tax'
listTitle: Sales tax calculator
description: Add sales tax to a price or work backwards from a total to the pre-tax price. Enter any state or local rate to see the tax amount and the final total.
category: Money
type: tool
appCategory: FinanceApplication
order: 11
answer: "Multiply the price by the sales tax rate as a decimal to get the tax, then add it to the price. A $50 purchase at 8.25% has $4.13 tax, for a $54.13 total. To remove tax from a total, divide by (1 + rate): $54.13 ÷ 1.0825 = $50.00 before tax. Rates differ by state, county and city."
date: 2026-12-04
faq:
- q: How do I calculate sales tax?
  a: Convert the rate to a decimal and multiply it by the price. At 7%, a $30 item has 30 × 0.07 = $2.10 tax, so the total is $32.10.
- q: How do I find the price before tax from a total?
  a: Divide the total by 1 plus the tax rate. A $107 receipt at 7% tax was 107 ÷ 1.07 = $100 before tax, so the tax was $7. Do not just take 7% off the total, which gives the wrong answer.
- q: Which US states have no state sales tax?
  a: Alaska, Delaware, Montana, New Hampshire and Oregon have no statewide sales tax, according to the Tax Foundation's January 2026 table. Some Alaska towns still charge a local sales tax.
- q: What sales tax rate should I use?
  a: Use the combined rate for where the sale happens, which is the state rate plus any county and city rates. Your state revenue department's website has a rate lookup by address.
sources:
- title: 'Tax Foundation: State and Local Sales Tax Rates, 2026 (rates as of January 1, 2026)'
  url: https://taxfoundation.org/data/all/state/sales-tax-rates/
---

<div class="tool">
<div class="row"><label>I want to<select id="m"><option value="add" selected>Add tax to a price</option><option value="rem">Remove tax from a total</option></select></label><label id="al">Price before tax<input id="a" type="number" value="50" min="0" step="0.01"></label><label>Sales tax rate (%)<input id="r" type="number" value="8.25" min="0" step="0.001"></label></div>
<div class="result" id="out"></div></div>
<script>
function r2(v){return Math.round((v+Number.EPSILON)*100)/100}
function stCalc(mode,amount,rate){var k=rate/100;if(mode==="rem"){var net=r2(amount/(1+k));return{net:net,tax:r2(amount-net),total:r2(amount)}}var tax=r2(amount*k);return{net:r2(amount),tax:tax,total:r2(amount+tax)}}
function stRun(){var g=function(id){return parseFloat(document.getElementById(id).value)||0},m=document.getElementById("m").value;
document.getElementById("al").firstChild.nodeValue=m==="rem"?"Total including tax":"Price before tax";
var x=stCalc(m,g("a"),g("r")),f=function(v){return v.toLocaleString("en-US",{minimumFractionDigits:2,maximumFractionDigits:2})};
document.getElementById("out").innerHTML=(m==="rem"?"Price before tax<span class=big>"+f(x.net)+"</span>Tax included "+f(x.tax)+" · Total "+f(x.total):"Total with tax<span class=big>"+f(x.total)+"</span>Sales tax "+f(x.tax)+" · Price "+f(x.net))}
document.querySelectorAll(".tool input,.tool select").forEach(function(i){i.addEventListener("input",stRun)});stRun();
</script>

The tax is rounded to the nearest cent. Stores may round slightly differently on a receipt with many items.

## How do you calculate sales tax?

**Sales tax = price × (rate ÷ 100)**

**Total = price + sales tax**

At 6%, a $250 TV has 250 × 0.06 = $15 tax, for a total of $265.

## How do you remove sales tax from a total?

**Price before tax = total ÷ (1 + rate ÷ 100)**

A receipt for $54.13 at 8.25% was 54.13 ÷ 1.0825 = $50.00 before tax, so $4.13 of it was tax. Taking 8.25% off $54.13 would give $49.66, which is wrong, because the tax was charged on the smaller pre-tax price.

## Worked examples

| Price | Rate | Working | Tax | Total |
| --- | --- | --- | --- | --- |
| $20.00 | 6% | 20 × 0.06 | $1.20 | $21.20 |
| $50.00 | 8.25% | 50 × 0.0825 | $4.13 | $54.13 |
| $99.99 | 7.25% | 99.99 × 0.0725 | $7.25 | $107.24 |
| $1,200.00 | 9.5% | 1,200 × 0.095 | $114.00 | $1,314.00 |

## What are sales tax rates in the US?

Sales tax in the US is set by states and, in many places, by counties and cities too, so the rate you pay depends on where you buy. Figures below are from the Tax Foundation's table of rates as of January 1, 2026.

| Fact | Detail |
| --- | --- |
| States with no statewide sales tax | Alaska, Delaware, Montana, New Hampshire, Oregon |
| Highest statewide rate | California, 7.25% |
| Highest combined state and average local rates | Louisiana 10.11%, Tennessee 9.61%, Washington 9.51%, Arkansas 9.46%, Alabama 9.46% |
| States allowing local sales taxes | 38, including Alaska |

Average local rates are averages. Your exact rate can be higher or lower depending on your city and county, so check your state revenue department's rate lookup for a specific address.

Shopping a sale? Take the discount first with the [discount calculator](/discount-calculator/), then add tax here. For prices in the UAE, use the [UAE VAT calculator](/uae-vat-calculator/) instead.
