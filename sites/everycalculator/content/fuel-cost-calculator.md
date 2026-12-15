---
title: 'Fuel Cost Calculator: Trip Cost in MPG or L/100 km'
listTitle: Fuel cost calculator
description: Work out the fuel cost of any trip from distance, fuel economy and pump price. Miles or km, US or UK MPG, L/100 km, gallons or litres. Splits the bill too.
category: Everyday
type: tool
appCategory: TravelApplication
featured: true
order: 16
answer: "Fuel cost = distance ÷ fuel economy × fuel price. A 300-mile trip in a car that does 30 US MPG uses 10 gallons, so at $3.20 a gallon it costs $32.00. In metric, multiply km by L/100 km, divide by 100, then multiply by the price per litre: 500 km at 7 L/100 km and 1.50 a litre costs 52.50."
date: 2026-12-15
faq:
- q: How do I calculate fuel cost per mile?
  a: Divide the price per gallon by your MPG. At $3.20 a gallon and 30 MPG, each mile costs about 10.7 cents in fuel.
- q: Is UK MPG the same as US MPG?
  a: No. A UK gallon is 4.546 litres and a US gallon is 3.785 litres, so the same car shows a UK figure about 20% higher. 30 US MPG is about 36.0 UK MPG.
- q: How do I convert MPG to L/100 km?
  a: Divide 235.215 by US MPG, or 282.481 by UK MPG. For example, 30 US MPG is 7.84 L/100 km and 40 UK MPG is 7.06 L/100 km.
- q: Why does my real fuel cost come out higher than the estimate?
  a: Official economy figures come from standard tests. Short cold trips, traffic, high speed, heavy loads, roof boxes and air conditioning all use more fuel, so use the average shown on your dashboard if you have one.
---

<div class="tool" id="fuel">
<div class="row"><label>Distance (one way)<input id="d" type="number" value="300" min="0" step="any"></label><label>Distance unit<select id="du"><option value="mi">Miles</option><option value="km">Kilometres</option></select></label><label>Trip<select id="rt"><option value="1">One way</option><option value="2">Round trip</option></select></label></div>
<div class="row"><label>Fuel economy<input id="e" type="number" value="30" min="0" step="any"></label><label>Economy unit<select id="eu"><option value="mpgus">MPG (US)</option><option value="mpguk">MPG (UK)</option><option value="l100">L/100 km</option><option value="kml">km per litre</option></select></label></div>
<div class="row"><label>Fuel price<input id="p" type="number" value="3.20" min="0" step="any"></label><label>Price per<select id="pu"><option value="galus">US gallon</option><option value="l">Litre</option><option value="galuk">UK gallon</option></select></label><label>People sharing<input id="n" type="number" value="1" min="1" step="1"></label></div>
<div class="result" id="out" aria-live="polite"></div></div>
<script>
function fuelCalc(o){var US=3.785411784,UK=4.54609,MI=1.609344;var km=o.d*(o.du==="mi"?MI:1)*o.trips;if(!(o.e>0)||!(km>=0))return null;
var per100=o.eu==="l100"?o.e:o.eu==="kml"?100/o.e:100/(o.e*MI/(o.eu==="mpgus"?US:UK));
var L=km*per100/100,ppl=o.pu==="l"?o.p:o.p/(o.pu==="galus"?US:UK);
return{km:km,mi:km/MI,per100:per100,L:L,galus:L/US,galuk:L/UK,cost:L*ppl}}
function fuelRun(){var $=function(id){return document.getElementById(id)},g=function(id){return parseFloat($(id).value)||0},f=function(v,k){return v.toLocaleString("en-US",{minimumFractionDigits:k,maximumFractionDigits:k})};
var n=Math.max(1,Math.round(g("n"))),x=fuelCalc({d:Math.max(0,g("d")),du:$("du").value,trips:+$("rt").value,e:g("e"),eu:$("eu").value,p:Math.max(0,g("p")),pu:$("pu").value});
if(!x){$("out").textContent="Enter a fuel economy above zero.";return}
var unit=$("du").value,dist=unit==="mi"?x.mi:x.km;
$("out").innerHTML="Fuel cost<span class=big>"+f(x.cost,2)+"</span>"+(n>1?"Each of "+n+" people pays "+f(x.cost/n,2)+"<br>":"")+"Fuel used: "+f(x.L,1)+" litres ("+f(x.galus,1)+" US gal, "+f(x.galuk,1)+" UK gal)<br>Distance: "+f(dist,0)+" "+unit+" · Cost per "+(unit==="mi"?"mile":"km")+": "+(dist>0?f(x.cost/dist,3):"0")}
document.querySelectorAll("#fuel input,#fuel select").forEach(function(i){i.addEventListener("input",fuelRun)});fuelRun();
</script>

The price can be in any currency: dollars, pounds, dirhams or euros. The result comes out in the same one. The $3.20 above is only an example, so type in what your local station charges.

## How do you calculate the fuel cost of a trip?

**With MPG:** fuel cost = (miles ÷ MPG) × price per gallon

**With L/100 km:** fuel cost = (km × L/100 km ÷ 100) × price per litre

Make sure the gallon matches. US MPG goes with US gallons and UK MPG goes with UK gallons. UK drivers have the extra step of MPG on the dashboard but litres at the pump, so one UK gallon has to be turned into 4.546 litres first. The calculator does that for you.

## Worked examples

| Trip | Working | Fuel cost |
| --- | --- | --- |
| US: 300 miles, 30 MPG, $3.20 a gallon | 300 ÷ 30 × 3.20 | $32.00 |
| UK: 200 miles, 45 MPG, £1.40 a litre | 200 ÷ 45 × 4.546 × 1.40 | £28.29 |
| UAE: 140 km, 8 L/100 km, AED 2.80 a litre | 140 × 8 ÷ 100 × 2.80 | AED 31.36 |

These pump prices are round numbers to show the method, not current averages.

## How much does better MPG save?

Fuel cost for 12,000 miles a year at an example price of $3.20 a US gallon:

| US MPG | Gallons a year | Cost a year |
| --- | --- | --- |
| 20 | 600 | $1,920 |
| 25 | 480 | $1,536 |
| 30 | 400 | $1,280 |
| 40 | 300 | $960 |
| 50 | 240 | $768 |

Going from 20 to 25 MPG saves $384 a year, while going from 40 to 50 saves $192. Replacing the thirstier car saves more, even though the second jump looks bigger on paper.

## MPG to L/100 km table

| US MPG | UK MPG | L/100 km | km per litre |
| --- | --- | --- | --- |
| 20 | 24.0 | 11.8 | 8.5 |
| 25 | 30.0 | 9.4 | 10.6 |
| 30 | 36.0 | 7.8 | 12.8 |
| 35 | 42.0 | 6.7 | 14.9 |
| 40 | 48.0 | 5.9 | 17.0 |
| 50 | 60.0 | 4.7 | 21.3 |

## How to find your car's real fuel economy

1. Fill the tank and reset the trip meter.
2. Drive as normal until you need fuel again.
3. Fill up and note how much went in.
4. Divide the miles driven by the gallons added. For L/100 km, divide the litres by the kilometres and multiply by 100.

Repeat over two or three tanks for a fair average.

Planning a trip with friends? Split the meals too with the [tip calculator](/tip-calculator/). To see how long the drive takes off your day, use the [time duration calculator](/time-duration-calculator/), and if you are saving up for the holiday, try the [savings goal calculator](/savings-goal-calculator/).
