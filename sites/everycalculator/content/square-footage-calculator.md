---
title: 'Square Footage Calculator: Rooms, Areas and Cost'
listTitle: Square footage calculator
description: "Work out square feet for rectangles, circles and triangles, add up several rooms, convert to square metres and yards, and estimate material cost with waste."
category: Everyday
type: tool
appCategory: UtilitiesApplication
featured: true
order: 33
answer: "To find square footage, multiply length by width in feet. A room 12 ft by 15 ft is 180 square feet. For an L-shaped room, split it into rectangles and add them. One square metre is about 10.76 square feet, and one square yard is exactly 9 square feet. Add 5 to 10% extra when you buy flooring or tiles."
date: 2026-12-19
faq:
- q: How do I calculate square footage with feet and inches?
  a: "Turn the inches into part of a foot by dividing by 12, then multiply. 12 ft 6 in is 12.5 ft, so a 12 ft 6 in by 10 ft room is 125 square feet. Or choose Inches in the tool and it does the conversion."
- q: How many square feet is a 10 by 10 room?
  a: "100 square feet, because 10 × 10 = 100. That is about 9.29 square metres or 11.1 square yards."
- q: How do I find the square footage of an L-shaped room?
  a: "Split the L into two rectangles that do not overlap, find the area of each, and add them. Use two Rectangle rows in the calculator."
- q: Why add extra for waste?
  a: "Tiles, planks and carpet get cut at walls and corners, and some pieces break or have flaws. Many installers add about 10%, and more for diagonal patterns or rooms with many corners. The exact figure is up to you or your supplier."
---

<div class="tool" id="sq">
<div class="row"><label>Units for measurements<select id="u"><option value="ft">Feet</option><option value="in">Inches</option><option value="yd">Yards</option><option value="m">Metres</option><option value="cm">Centimetres</option></select></label></div>
<div id="areas"></div>
<div class="row"><label>Extra for waste (%)<input id="w" type="number" value="0" min="0" step="any"></label><label>Price per sq ft (optional)<input id="p" type="number" value="" min="0" step="any" placeholder="e.g. 3.50"></label></div>
<div class="result" id="out" aria-live="polite"></div></div>
<script>
var SQ={TOFT:{ft:1,in:1/12,yd:3,m:1/0.3048,cm:1/30.48},
area:function(shape,a,b,unit){var k=SQ.TOFT[unit],x=(a||0)*k,y=(b||0)*k;if(shape==="circle")return Math.PI*x*x/4;if(shape==="triangle")return x*y/2;return x*y},
convert:function(sqft){return{sqft:sqft,sqm:sqft*0.09290304,sqyd:sqft/9,acres:sqft/43560}},
total:function(sqft,waste,price){var t=sqft*(1+Math.max(0,waste||0)/100);return{need:t,cost:price>0?t*price:null}}};
(function(){var $=function(i){return document.getElementById(i)},h="",L={rect:["Length","Width"],circle:["Diameter",""],triangle:["Base","Height"]};
for(var i=0;i<4;i++)h+='<div class="row"><label>Area '+(i+1)+'<select id="s'+i+'"><option value="rect">Rectangle</option><option value="circle">Circle</option><option value="triangle">Triangle</option></select></label><label><span id="la'+i+'">Length</span><input id="a'+i+'" type="number" min="0" step="any" value="'+(i===0?15:"")+'"></label><label id="wb'+i+'"><span id="lb'+i+'">Width</span><input id="b'+i+'" type="number" min="0" step="any" value="'+(i===0?12:"")+'"></label></div>';
$("areas").innerHTML=h;
function n(i){return Math.max(0,parseFloat($(i).value)||0)}
function f(x,d){return x.toLocaleString("en-US",{minimumFractionDigits:d,maximumFractionDigits:d})}
function run(){var u=$("u").value,s=0,parts=[];for(var i=0;i<4;i++){var sh=$("s"+i).value;$("la"+i).textContent=L[sh][0];$("lb"+i).textContent=L[sh][1];$("wb"+i).style.display=sh==="circle"?"none":"";var a=SQ.area(sh,n("a"+i),n("b"+i),u);if(a>0)parts.push(f(a,2));s+=a}
var c=SQ.convert(s),t=SQ.total(s,n("w"),n("p"));
$("out").innerHTML="Total area<span class=big>"+f(c.sqft,2)+" sq ft</span>"+f(c.sqm,2)+" m² · "+f(c.sqyd,2)+" sq yd · "+f(c.acres,4)+" acres"+(parts.length>1?"<br>Areas: "+parts.join(" + ")+" sq ft":"")+(n("w")>0?"<br>With "+n("w")+"% extra: "+f(t.need,2)+" sq ft ("+f(t.need*0.09290304,2)+" m²)":"")+(t.cost!==null?"<br>Estimated cost "+f(t.cost,2):"")}
document.querySelectorAll("#sq input,#sq select").forEach(function(e){e.addEventListener("input",run)});run()})();
</script>

## How to calculate square footage

1. Measure the length and width of the space in feet.
2. Multiply them: **area = length × width**.
3. For an odd shape, split it into rectangles, circles and triangles, work out each one, and add them.
4. Add a waste allowance if you are buying material.

## Square footage formulas by shape

| Shape | Formula | Example | Area |
| --- | --- | --- | --- |
| Rectangle or square | Length × width | 15 ft × 12 ft | 180 sq ft |
| Circle | π × diameter² ÷ 4 | 10 ft across | 78.54 sq ft |
| Triangle | Base × height ÷ 2 | 8 ft base, 6 ft high | 24 sq ft |

## Square feet, square metres and square yards

| From | To | Multiply by |
| --- | --- | --- |
| Square feet | Square metres | 0.0929 |
| Square metres | Square feet | 10.764 |
| Square feet | Square yards | ÷ 9 |
| Square yards | Square feet | 9 |
| Acres | Square feet | 43,560 |

A foot is exactly 0.3048 metres, so a square foot is 0.09290304 square metres. Carpet in the US is often sold by the square yard, so divide square feet by 9 before comparing prices.

## Worked example: an L-shaped living room

The room is 20 ft long on one side. Split it into a 20 ft × 12 ft main area and an 8 ft × 6 ft nook.

- Main area: 20 × 12 = 240 sq ft
- Nook: 8 × 6 = 48 sq ft
- Total: 288 sq ft (26.76 m²)
- With 10% extra for flooring: 316.8 sq ft, so buy at least 317 sq ft
- At 3.50 per sq ft that is about 1,108.80 for the material

## Measuring tips

- Measure each wall at floor level and use the longer figure if the room is not quite square.
- Leave out fixed cabinets or a kitchen island if the flooring will not go under them.
- Round boxes up: if a box covers 20 sq ft and you need 317, that is 15.85, so buy 16 boxes.

Painting the walls next? The [paint calculator](/paint-calculator/) uses wall area instead of floor area. Pouring a slab or patio? Try the [concrete calculator](/concrete-calculator/).
