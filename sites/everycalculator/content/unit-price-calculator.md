---
title: 'Unit Price Calculator: Find Out Which Size Is Cheaper'
listTitle: Unit price
description: "Compare up to four products by price per ounce, pound, 100 g, litre or item and see which is the best buy. Handles multipacks and mixed metric and US units."
category: Everyday
type: tool
appCategory: UtilitiesApplication
featured: true
order: 24
answer: "Unit price is the price divided by the quantity. A 12 oz box at $3.99 costs 33.3 cents an ounce, and an 18 oz box at $5.49 costs 30.5 cents an ounce, so the 18 oz box is the better buy. Compare in the same unit, and multiply out multipacks first: 6 cans of 12 oz is 72 oz."
date: 2026-12-16
faq:
- q: Is the bigger pack always cheaper per unit?
  a: "No. Sales, coupons and store pricing often make a smaller pack cheaper. Check the unit price each time, especially when only one size is on offer."
- q: How do I compare grams with ounces?
  a: "Convert both to one unit. One ounce is 28.3495 g and one pound is 453.592 g. The calculator does this for you when you pick different units for each product."
- q: Is an ounce the same as a fluid ounce?
  a: "No. An ounce measures weight and a fluid ounce measures volume, so you cannot compare the two directly unless you know how dense the product is."
- q: Are stores required to show the unit price in the US?
  a: "There is no federal rule. NIST says 16 states and 3 territories have unit pricing laws or regulations. Elsewhere it is up to the store."
sources:
- title: 'NIST SP 1181: Unit Pricing Guide (Jun 2025)'
  url: https://nvlpubs.nist.gov/nistpubs/SpecialPublications/1181e2025/NIST.SP.1181e2025.html
---

<div class="tool" id="upc"><div id="rows"></div>
<p style="display:flex;gap:10px;flex-wrap:wrap;margin:16px 0"><button type="button" id="add">Add a product</button><button type="button" id="del">Remove last</button></p>
<div class="result" id="out" aria-live="polite"></div></div>
<script>
var UNITS={oz:["w",28.349523125,"oz"],lb:["w",453.59237,"lb"],g:["w",1,"g"],kg:["w",1000,"kg"],floz:["v",29.5735295625,"fl oz (US)"],qt:["v",946.352946,"quart (US)"],gal:["v",3785.411784,"gallon (US)"],ml:["v",1,"ml"],l:["v",1000,"litre"],ukpt:["v",568.26125,"pint (UK)"],ea:["c",1,"item or sheet"]};
// price per base unit (gram, millilitre or item)
function unitPrice(price,packs,size,unit){var q=packs*size*UNITS[unit][1];return q>0?price/q:null}
function upCompare(items){var v=items.map(function(x,i){return{i:i,kind:UNITS[x.unit][0],u:unitPrice(x.price,x.packs,x.size,x.unit)}}).filter(function(x){return x.u!==null&&x.u>0});
if(v.length<2)return{error:"Enter a price and size for at least two products."};
if(v.some(function(x){return x.kind!==v[0].kind}))return{error:"These units measure different things. Use all weight, all volume or all item counts."};
var lo=Math.min.apply(null,v.map(function(x){return x.u}));v.forEach(function(x){x.more=(x.u/lo-1)*100;x.best=x.u<=lo*(1+1e-9)});return{kind:v[0].kind,list:v}}
(function(){var $=function(i){return document.getElementById(i)},L="ABCD",def=[[3.99,1,12,"oz"],[5.49,1,18,"oz"],["",1,"","oz"],["",1,"","oz"]],count=2;
function opts(s){return Object.keys(UNITS).map(function(k){return'<option value="'+k+'"'+(k===s?" selected":"")+">"+UNITS[k][2]+"</option>"}).join("")}
$("rows").innerHTML=def.map(function(d,i){return'<div class="item"'+(i>1?" hidden":"")+'><p style="margin:14px 0 0;font-weight:700">Product '+L[i]+'</p><div class="row"><label>Price<input class="p" type="number" min="0" step="any" value="'+d[0]+'"></label><label>Packs or items in it<input class="k" type="number" min="1" step="1" value="'+d[1]+'"></label><label>Size of each<input class="s" type="number" min="0" step="any" value="'+d[2]+'"></label><label>Unit<select class="u">'+opts(d[3])+"</select></label></div></div>"}).join("");
var el=[].slice.call(document.querySelectorAll("#rows .item"));
function m(x){return x.toLocaleString("en-US",{minimumFractionDigits:x<1?4:2,maximumFractionDigits:x<1?4:2})}
var SHOW={w:[["oz",28.349523125],["lb",453.59237],["100 g",100],["kg",1000]],v:[["fl oz (US)",29.5735295625],["100 ml",100],["litre",1000]],c:[["item",1],["100 items",100]]};
function run(){var items=el.slice(0,count).map(function(e){var q=function(c){return Math.max(0,parseFloat(e.querySelector(c).value)||0)};return{price:q(".p"),packs:q(".k"),size:q(".s"),unit:e.querySelector(".u").value}}),r=upCompare(items),o=$("out");
$("add").disabled=count>=4;$("del").disabled=count<=2;
if(r.error){o.textContent=r.error;return}
var best=r.list.filter(function(x){return x.best}),worst=Math.max.apply(null,r.list.map(function(x){return x.more}));
var h=best.length===r.list.length?"Same unit price<span class=big>No difference</span>":"Best buy<span class=big>Product "+best.map(function(x){return L[x.i]}).join(" and ")+"</span>";
h+=r.list.slice().sort(function(a,b){return a.u-b.u}).map(function(x){return"<b>"+L[x.i]+"</b>: "+SHOW[r.kind].map(function(s){return m(x.u*s[1])+" per "+s[0]}).join(" · ")+(x.best?"":" · <b>"+x.more.toFixed(1)+"% more</b>")}).join("<br>");o.innerHTML=h}
$("upc").addEventListener("input",run);
$("add").addEventListener("click",function(){if(count<4){el[count].hidden=false;el[count].querySelector(".u").value=el[0].querySelector(".u").value;count++;run()}});
$("del").addEventListener("click",function(){if(count>2){count--;el[count].hidden=true;run()}});run()})();
</script>

For a multipack, put the number of cans, rolls or bottles in **Packs or items in it** and the size of one in **Size of each**. Prices can be in any currency. The prices on this page are examples, not store prices.

## How do you calculate unit price?

**Unit price = price ÷ total quantity**

1. Find the total quantity. For a multipack, multiply the number of packs by the size of one.
2. Put every product in the same unit.
3. Divide each price by its quantity.
4. The lowest number is the best value.

## Example: is the bigger box cheaper?

| Cereal box | Price | Working | Price per oz |
| --- | --- | --- | --- |
| 12 oz | $3.99 | 3.99 ÷ 12 | 33.3 cents |
| 18 oz | $5.49 | 5.49 ÷ 18 | **30.5 cents** |
| 24 oz | $7.99 | 7.99 ÷ 24 | 33.3 cents |

The middle size wins here. The biggest box costs almost exactly the same per ounce as the smallest one.

## How to compare toilet paper and other rolls

Roll count tells you very little because rolls come in many lengths. Compare the price per 100 sheets.

| Pack | Price | Total sheets | Price per 100 sheets |
| --- | --- | --- | --- |
| 6 rolls of 300 sheets | $6.99 | 1,800 | **38.8 cents** |
| 12 rolls of 280 sheets | $13.49 | 3,360 | 40.1 cents |

Pick **item or sheet** as the unit, put the rolls in the packs box and the sheets per roll in the size box. If two brands have different sheet sizes, use square feet or square metres from the label instead of sheets.

## Unit conversions used here

| Unit | Equals |
| --- | --- |
| 1 oz | 28.3495 g |
| 1 lb | 16 oz or 453.592 g |
| 1 US fl oz | 29.5735 ml |
| 1 US quart | 32 US fl oz or 946.353 ml |
| 1 US gallon | 128 US fl oz or 3.78541 litres |
| 1 UK pint | 568.261 ml |

A UK pint is about 20% bigger than a US pint, which is 473.176 ml.

## How unit price helps you spot shrinkflation

Shrinkflation is when a pack gets smaller but the price does not drop to match. If a $3.99 bag goes from 16 oz to 14 oz, the shelf price looks unchanged, but the unit price goes from 24.9 to 28.5 cents an ounce. That is a 14.3% rise.

## When the lowest unit price is not the best buy

- **You will not finish it.** If you throw away a third of a bulk pack, you paid 50% more for each part you used.
- **The deal needs several items.** Enter the total price and total quantity of the whole deal, not the single price.
- **Quality or strength differs.** Compare concentrated detergent by the number of washes, not by volume.
- **Dry weight matters.** For canned food, use the drained weight if the label gives it.

Got a coupon? Work out the final price first with the [discount calculator](/discount-calculator/). To add tax, use the [sales tax calculator](/sales-tax-calculator/), and for any other ratio try the [percentage calculator](/percentage-calculator/).
