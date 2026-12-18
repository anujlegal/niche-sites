---
title: 'Paint Calculator: How Many Gallons for a Room or Wall'
listTitle: Paint coverage
description: "Work out how much paint you need for a room, wall or ceiling. Takes off doors and windows, counts coats and gives gallons and quarts, or litres in metric."
category: Everyday
type: tool
appCategory: UtilitiesApplication
featured: true
order: 28
answer: "To find how much paint you need, add up the wall area (perimeter × height), take off doors and windows, multiply by the number of coats and divide by the coverage on the can. Sherwin-Williams says a gallon typically covers 350 to 400 sq ft. A 12 × 12 ft room with 8 ft walls, one door and two windows needs about 2 gallons for two coats."
date: 2026-12-18
faq:
- q: How many square feet does a gallon of paint cover?
  a: "Sherwin-Williams gives about 350 to 400 square feet per gallon. Rough or textured surfaces soak up more, and Bob Vila notes a gallon may cover only 250 square feet on them."
- q: Do I need two coats of paint?
  a: "Usually, yes. Two coats give an even color and hide brush marks, and they matter most when you change color or paint over a patch. Plan for two unless the label says one coat is enough for your surface."
- q: How much primer do I need?
  a: "Sherwin-Williams says a gallon of primer covers about 200 to 300 square feet, so enter 250 as the coverage and 1 coat to estimate primer."
- q: Should I buy extra paint?
  a: "Round up. Keeping a little from the same batch makes touch-ups match, and running out halfway through a wall can leave a visible line."
sources:
- title: 'Sherwin-Williams: How to use the paint calculator, FAQs (checked Dec 2026)'
  url: https://www.sherwin-williams.com/en-us/color/color-tools/paint-calculator
- title: 'Sherwin-Williams: Let us show you how much paint to buy (checked Dec 2026)'
  url: https://www.sherwin-williams.com/homeowners/interior-planning/how-much-paint-to-buy-video
- title: 'Bob Vila: How much paint do I need? (updated Aug 2022)'
  url: https://www.bobvila.com/articles/how-much-paint-do-i-need/
---

<div class="tool" id="pnt">
<div class="row"><label>Units<select id="u"><option value="us">Feet, gallons</option><option value="m">Metres, litres</option></select></label><label>What to paint<select id="md"><option value="room">Walls of a room</option><option value="wall">One wall or any area</option></select></label><label>Coats<input id="ct" type="number" value="2" min="1" max="5" step="1"></label></div>
<div class="row"><label id="ll">Room length (<span class="lu">ft</span>)<input id="l" type="number" value="12" min="0" step="any"></label><label id="lw"><span id="wl">Room width</span> (<span class="lu">ft</span>)<input id="w" type="number" value="12" min="0" step="any"></label><label>Wall height (<span class="lu">ft</span>)<input id="h" type="number" value="8" min="0" step="any"></label></div>
<div class="row"><label>Doors<input id="dn" type="number" value="1" min="0" step="1"></label><label>Each door (<span class="au">sq ft</span>)<input id="da" type="number" value="21" min="0" step="any"></label><label>Windows<input id="wn" type="number" value="2" min="0" step="1"></label><label>Each window (<span class="au">sq ft</span>)<input id="wa" type="number" value="15" min="0" step="any"></label></div>
<div class="row"><label>Coverage from the can (<span class="cu">sq ft per gallon</span>)<input id="cv" type="number" value="350" min="1" step="any"></label><label id="lc"><input id="ce" type="checkbox" style="width:auto;margin-right:6px">Paint the ceiling too</label></div>
<div class="result" id="out" aria-live="polite"></div></div>
<script>
var PC={SQM:0.09290304,GAL:3.785411784,
area:function(o){var walls=o.mode==="room"?2*(o.l+o.w)*o.h:o.w*o.h,open=o.dn*o.da+o.wn*o.wa,net=Math.max(0,walls-open),ceil=o.mode==="room"&&o.ceil?o.l*o.w:0;return{walls:walls,open:Math.min(open,walls),net:net,ceil:ceil,total:net+ceil}},
amount:function(area,coats,cov){return cov>0?area*coats/cov:0},
buy:function(g){var whole=Math.floor(g+1e-9),q=Math.ceil((g-whole)*4-1e-9);if(q>=4){whole++;q=0}return{gal:whole,qt:q,round:Math.ceil(g-1e-9)}}};
(function(){var $=function(i){return document.getElementById(i)},g=function(i){return Math.max(0,parseFloat($(i).value)||0)},f=function(x,k){return x.toLocaleString("en-US",{minimumFractionDigits:k,maximumFractionDigits:k})};
function labels(){var m=$("u").value==="m",r=$("md").value==="room";$("ll").style.display=r?"":"none";$("lc").style.display=r?"":"none";$("wl").textContent=r?"Room width":"Wall width";
document.querySelectorAll("#pnt .lu").forEach(function(e){e.textContent=m?"m":"ft"});document.querySelectorAll("#pnt .au").forEach(function(e){e.textContent=m?"m²":"sq ft"});document.querySelector("#pnt .cu").textContent=m?"m² per litre":"sq ft per gallon"}
function run(){labels();var m=$("u").value==="m",a=PC.area({mode:$("md").value,l:g("l"),w:g("w"),h:g("h"),dn:Math.round(g("dn")),da:g("da"),wn:Math.round(g("wn")),wa:g("wa"),ceil:$("ce").checked}),c=Math.max(1,Math.round(g("ct"))),o=$("out"),au=m?" m²":" sq ft";
if(!(a.total>0)||!(g("cv")>0)){o.textContent="Enter sizes and a coverage above zero.";return}
var need=PC.amount(a.total,c,g("cv")),z="Paint needed<span class=big>"+(m?f(need,1)+" litres":f(need,2)+" gallons")+"</span>Area to paint: <b>"+f(a.total,0)+au+"</b> ("+f(a.walls,0)+au+" of wall, minus "+f(a.open,0)+au+" for doors and windows"+(a.ceil?", plus "+f(a.ceil,0)+au+" of ceiling":"")+") × "+c+" coat"+(c>1?"s":"");
if(m){z+="<br>Tins: <b>"+Math.ceil(need/5-1e-9)+"</b> × 5 L, or <b>"+Math.ceil(need/2.5-1e-9)+"</b> × 2.5 L"}else{var b=PC.buy(need);z+="<br>Buy: <b>"+(b.gal?b.gal+" gallon"+(b.gal>1?"s":""):"")+(b.gal&&b.qt?" + ":"")+(b.qt?b.qt+" quart"+(b.qt>1?"s":""):"")+"</b>"+(b.qt?", or round up to <b>"+b.round+" gallon"+(b.round>1?"s":"")+"</b>":"")}
o.innerHTML=z}
$("u").addEventListener("input",function(){var m=this.value==="m",L=m?0.3048:1/0.3048,A=m?PC.SQM:1/PC.SQM;["l","w","h"].forEach(function(i){$(i).value=Math.round(g(i)*L*100)/100});["da","wa"].forEach(function(i){$(i).value=Math.round(g(i)*A*100)/100});$("cv").value=Math.round(g("cv")*(m?PC.SQM/PC.GAL:PC.GAL/PC.SQM)*10)/10});
$("md").addEventListener("input",function(){var m=$("u").value==="m";if(this.value==="wall"){$("w").value=m?3.66:12;$("dn").value=0;$("wn").value=0}else{$("dn").value=1;$("wn").value=2}});
document.querySelectorAll("#pnt input,#pnt select").forEach(function(i){i.addEventListener("input",run)});run()})();
</script>

The door and window boxes start at 21 sq ft (a 3 × 7 ft door) and 15 sq ft (a 3 × 5 ft window). Measure yours and change them, as sizes vary a lot. Switch to metres and every box converts for you.

## How to calculate how much paint you need

1. **Measure the walls.** For a room, add the lengths of all four walls to get the perimeter, then multiply by the height. Sherwin-Williams suggests multiplying height by width for each wall and adding them up, which gives the same result.
2. **Take off doors and windows.** Multiply the width by the height of each large opening and subtract it.
3. **Multiply by the number of coats.** Two is normal.
4. **Divide by the coverage.** Use the figure on your can. Sherwin-Williams says a gallon typically covers 350 to 400 sq ft.

**Example: 12 × 12 ft bedroom, 8 ft walls, one door, two windows.** The perimeter is 48 ft, so the walls are 48 × 8 = 384 sq ft. Take off 21 for the door and 2 × 15 for the windows and 333 sq ft are left. Two coats is 666 sq ft, and 666 ÷ 350 = **1.90 gallons**. Buy 2 gallons.

## How much paint for common room sizes?

Two coats at 350 sq ft per gallon, 8 ft walls, with one door (21 sq ft) and two windows (15 sq ft each) taken off. Ceilings are not included.

| Room | Wall area to paint | Gallons needed | Buy |
| --- | --- | --- | --- |
| 10 × 10 ft | 269 sq ft | 1.54 | 1 gallon + 3 quarts |
| 10 × 12 ft | 301 sq ft | 1.72 | 1 gallon + 3 quarts |
| 12 × 12 ft | 333 sq ft | 1.90 | 2 gallons |
| 12 × 14 ft | 365 sq ft | 2.09 | 2 gallons + 1 quart |
| 14 × 16 ft | 429 sq ft | 2.45 | 2 gallons + 2 quarts |
| 16 × 20 ft | 525 sq ft | 3.00 | 3 gallons |

When the answer lands on 3 quarts, many people just buy another gallon and keep the spare for touch-ups.

## How much does a quart or a gallon of paint cover?

| Product | Typical coverage |
| --- | --- |
| 1 gallon of paint | 350 to 400 sq ft |
| 1 quart of paint | about 100 sq ft |
| 1 gallon of primer | 200 to 300 sq ft |
| 1 litre of paint (metric) | about 8.6 to 9.8 m² |

The first three rows are from Sherwin-Williams. The litre row is the same gallon figure converted. Sherwin-Williams adds that the real amount varies with how you apply it and the surface you are painting. Bob Vila puts the range at 250 to 400 sq ft per gallon, with rough or textured walls at the low end.

## Ceilings, accent walls and trim

- **Ceiling:** tick the box and the tool adds length × width. Ceiling paint is often a different product, so you may prefer to work it out separately with **One wall or any area**.
- **Accent wall:** choose **One wall or any area** and enter that wall's width and height.
- **Trim and doors:** these take little paint. A quart is usually enough for the trim of an average room, but check the coverage on the can.

## Tips to avoid buying too much or too little

- **Read the label.** Thick one-coat paints and cheaper paints can cover very different areas. Type the label figure into the coverage box.
- **Use primer on new drywall or a big color change.** Estimate it as 1 coat at about 250 sq ft per gallon.
- **Buy it all at once.** Paint from different batches can look slightly different side by side.
- **Keep the leftovers** labeled with the room name for touch-ups.

Pricing it up? Compare can sizes with the [unit price calculator](/unit-price-calculator/), add tax with the [sales tax calculator](/sales-tax-calculator/), or for a patio or path try the [concrete calculator](/concrete-calculator/).
