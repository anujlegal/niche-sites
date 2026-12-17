---
title: 'Concrete Calculator: Cubic Yards and Bags for Slabs and Holes'
listTitle: Concrete volume and bags
description: "Work out how much concrete you need for a slab, footing, column or post hole. Get cubic yards, cubic metres and the number of 40, 50, 60 and 80 lb bags."
category: Everyday
type: tool
appCategory: UtilitiesApplication
featured: true
order: 27
answer: "To find how much concrete you need, multiply length × width × thickness, all in feet, then divide by 27 for cubic yards. A 10 × 10 ft slab 4 inches thick needs 1.23 cubic yards, or about 1.36 with 10% extra. That is 62 bags of 80 lb mix or 82 bags of 60 lb mix."
date: 2026-12-17
faq:
- q: How many 80 lb bags of concrete are in a yard?
  a: "45 bags. One cubic yard is 27 cubic feet, and an 80 lb bag of standard mix makes about 0.60 cubic feet. You need 60 bags of 60 lb mix, 72 of 50 lb or 90 of 40 lb."
- q: How thick should a concrete slab be?
  a: "Concrete Network says patios are generally poured at least 4 inches thick, and 5 or 6 inches where they carry something heavy such as a hot tub. Structural slabs and footings should follow your local building code."
- q: Should I take the size of the post off the hole?
  a: "You can, and you will need a little less. Leaving it in gives you a small reserve, which helps because hand-dug holes are often wider than planned."
- q: When is ready-mix better than bags?
  a: "Bags suit post holes and small pads. Once the count passes about a yard, you are lifting and mixing 45 or more 80 lb bags, so compare the price of a delivered load."
sources:
- title: 'Quikrete: Concrete Mix No. 1101 data sheet (revised Oct 2022)'
  url: https://www.quikrete.com/PDFs/DATA_SHEET-Concrete%20Mix%201101.pdf
- title: 'Concrete Network: How much concrete for a patio (checked Dec 2026)'
  url: https://www.concretenetwork.com/concrete/howmuch/for-a-patio.html
---

<div class="tool" id="conc">
<div class="row"><label>Shape<select id="sh"><option value="slab">Slab or footing</option><option value="round">Round hole or column</option></select></label><label>Units<select id="u"><option value="us">Feet and inches</option><option value="m">Metres and centimetres</option></select></label><label>How many<input id="n" type="number" value="1" min="1" step="1"></label></div>
<div class="row"><label id="ll">Length (<span class="big-u">ft</span>)<input id="l" type="number" value="10" min="0" step="any"></label><label id="lw">Width (<span class="big-u">ft</span>)<input id="w" type="number" value="10" min="0" step="any"></label><label id="ld" style="display:none">Diameter (<span class="sm-u">in</span>)<input id="d" type="number" value="10" min="0" step="any"></label><label><span id="hl">Thickness</span> (<span class="sm-u">in</span>)<input id="h" type="number" value="4" min="0" step="any"></label></div>
<div class="row"><label>Extra for spills and uneven ground (%)<input id="x" type="number" value="10" min="0" max="50" step="1"></label><label>My bag makes (litres, optional)<input id="y" type="number" placeholder="See the bag" min="0" step="any"></label></div>
<div class="result" id="out" aria-live="polite"></div></div>
<script>
var CC={ft3:0.028316846592,yd3:0.764554857984,bags:[[40,0.30],[50,0.375],[60,0.45],[80,0.60]],
vol:function(o){var n=Math.max(1,Math.round(o.n||1)),v=o.shape==="slab"?o.l*o.w*o.h:Math.PI*o.d*o.d/4*o.h;return v*n},
need:function(m3,waste){var t=m3*(1+waste/100),f=t/CC.ft3;return{m3:t,ft3:f,yd3:t/CC.yd3,lb:f*140,kg:t*2242.5,bags:CC.bags.map(function(b){return[b[0],Math.ceil(f/b[1]-1e-9)]})}}};
(function(){var $=function(i){return document.getElementById(i)},g=function(i){return Math.max(0,parseFloat($(i).value)||0)},f=function(x,k){return x.toLocaleString("en-US",{minimumFractionDigits:k,maximumFractionDigits:k})};
function labels(){var r=$("sh").value==="round",m=$("u").value==="m";$("ll").style.display=$("lw").style.display=r?"none":"";$("ld").style.display=r?"":"none";$("hl").textContent=r?"Depth or height":"Thickness";
document.querySelectorAll("#conc .big-u").forEach(function(e){e.textContent=m?"m":"ft"});document.querySelectorAll("#conc .sm-u").forEach(function(e){e.textContent=m?"cm":"in"})}
function run(){labels();var m=$("u").value==="m",B=m?1:0.3048,s=m?0.01:0.0254,v=CC.vol({shape:$("sh").value,l:g("l")*B,w:g("w")*B,d:g("d")*s,h:g("h")*s,n:g("n")}),o=$("out");
if(!(v>0)){o.textContent="Enter sizes above zero.";return}
var a=CC.need(v,g("x")),y=g("y");
var z="Concrete to order<span class=big>"+(m?f(a.m3,2)+" m³":f(a.yd3,2)+" cubic yards")+"</span>"+(m?f(a.yd3,2)+" cubic yards":f(a.m3,2)+" m³")+" · "+f(a.ft3,1)+" cubic feet · about "+(m?f(a.kg,0)+" kg":f(a.lb,0)+" lb")+" once poured<br>Bags: "+a.bags.slice().reverse().map(function(b){return"<b>"+f(b[1],0)+"</b> × "+b[0]+" lb"}).join(", or ");
if(y>0)z+="<br>With your bag: <b>"+f(Math.ceil(a.m3*1000/y-1e-9),0)+"</b> bags of "+f(y,1)+" litres each";
if($("sh").value==="slab"&&g("h")*s<0.0507)z+="<br>That is under 2 inches (5 cm). Standard concrete mix is made for 2 inches or more.";
o.innerHTML=z}
$("sh").addEventListener("input",function(){var m=$("u").value==="m";$("h").value=this.value==="round"?(m?90:36):(m?10:4);if(this.value==="round")$("d").value=m?25:10});
$("u").addEventListener("input",function(){var m=this.value==="m";["l","w"].forEach(function(i){$(i).value=Math.round(g(i)*(m?0.3048:1/0.3048)*100)/100});["d","h"].forEach(function(i){$(i).value=Math.round(g(i)*(m?2.54:1/2.54)*100)/100})});
document.querySelectorAll("#conc input,#conc select").forEach(function(i){i.addEventListener("input",run)});run()})();
</script>

Bag counts are rounded up to whole bags. They use the yields on Quikrete's standard concrete mix, so for another brand type the yield printed on the bag into the last box.

## How to calculate concrete for a slab

1. Measure length and width in feet.
2. Turn the thickness into feet by dividing the inches by 12.
3. Multiply the three numbers for cubic feet.
4. Divide by 27 for cubic yards.

**Example: 10 × 12 ft patio, 4 inches thick.** 4 ÷ 12 = 0.333, then 10 × 12 × 0.333 = 40 cubic feet. Divide by 27 and you get **1.48 cubic yards**, or 1.63 with 10% extra.

In metric, multiply metres by metres by metres. A 4 × 3 m slab that is 10 cm thick is 4 × 3 × 0.1 = **1.2 m³**, or 1.32 m³ with 10% extra.

## How much concrete do common slab sizes need?

All figures include 10% extra.

| Slab | Cubic yards | 80 lb bags | 60 lb bags |
| --- | --- | --- | --- |
| 10 × 10 ft, 4 in | 1.36 | 62 | 82 |
| 10 × 10 ft, 6 in | 2.04 | 92 | 123 |
| 10 × 12 ft, 4 in | 1.63 | 74 | 98 |
| 12 × 12 ft, 4 in | 1.96 | 88 | 118 |
| 12 × 20 ft, 4 in | 3.26 | 147 | 196 |
| 16 × 16 ft, 4 in | 3.48 | 157 | 209 |
| 20 × 20 ft, 4 in | 5.43 | 245 | 326 |
| 24 × 24 ft, 4 in | 7.82 | 352 | 470 |

## How many bags of concrete per post hole?

For a round hole, use **3.1416 × radius × radius × depth**. These counts fill one hole completely, with no extra and nothing taken off for the post.

| Hole | Cubic feet | 80 lb bags | 60 lb bags | 50 lb bags |
| --- | --- | --- | --- | --- |
| 8 in wide, 24 in deep | 0.70 | 2 | 2 | 2 |
| 10 in wide, 36 in deep | 1.64 | 3 | 4 | 5 |
| 12 in wide, 36 in deep | 2.36 | 4 | 6 | 7 |
| 12 in wide, 48 in deep | 3.14 | 6 | 7 | 9 |

For several holes, set **How many** in the tool. Buying for the whole job wastes less than rounding up hole by hole. Six 10-inch holes at 36 inches deep need 18 bags of 80 lb mix, even with 10% extra.

For fence posts, Quikrete's data sheet says to dig to one third of the overall post height. Check your local frost depth too, as cold areas may need to go deeper.

## How much does one bag make?

| Bag | Makes about | Bags per cubic yard |
| --- | --- | --- |
| 40 lb | 0.30 cu ft (8.5 L) | 90 |
| 50 lb | 0.375 cu ft (10.6 L) | 72 |
| 60 lb | 0.45 cu ft (12.7 L) | 60 |
| 80 lb | 0.60 cu ft (17 L) | 45 |

The first two columns come from the Quikrete data sheet, which also says the mix is for pours 2 inches thick or more.

## How much extra concrete should you order?

Concrete Network suggests 10% to 15% extra for a patio. Ground is rarely level, forms bow a little and some mix stays in the barrow. Running short is worse than having some left, because a slab poured in two goes can show a joint.

Pricing the job? Compare bag sizes with the [unit price calculator](/unit-price-calculator/) and add tax with the [sales tax calculator](/sales-tax-calculator/).
