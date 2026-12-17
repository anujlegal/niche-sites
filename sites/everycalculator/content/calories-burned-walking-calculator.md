---
title: 'Calories Burned Walking Calculator: By Weight, Pace and Time'
listTitle: Calories burned walking
description: "Estimate the calories you burn walking from your weight, pace and time or distance. Flat, uphill and downhill, with a 30-minute chart in pounds and kilos."
category: Everyday
type: tool
appCategory: HealthApplication
featured: true
order: 25
answer: "A person weighing 160 lb (73 kg) burns about 138 calories in 30 minutes of walking at 3 mph on flat ground, or roughly 92 per mile. At a brisk 3.5 mph it is about 174. The formula is MET value × weight in kilograms × hours. Heavier people, faster paces and hills all raise the number."
date: 2026-12-17
faq:
- q: How many calories does 10,000 steps burn?
  a: "It depends on your step length and weight. With a 2.5 ft step, 10,000 steps is about 4.7 miles. At 3 mph on flat ground that is roughly 435 calories for someone who weighs 160 lb."
- q: Does walking faster burn more calories?
  a: "Per minute, yes. A 160 lb walker goes from about 138 to about 200 calories in half an hour by speeding up from 3 to 4 mph. Per mile the gap is much smaller, because the faster walk is over sooner."
- q: Why does my watch show a different number?
  a: "Watches use heart rate, age, height and their own formulas, while this tool uses an average for the activity. Some devices also show active calories only, which leaves out the energy you would have used at rest."
- q: Is the result gross or net calories?
  a: "The big number is gross: it includes what your body uses at rest. The line below it shows the extra calories on top of resting."
sources:
- title: '2024 Adult Compendium of Physical Activities: Walking (checked Dec 2026)'
  url: https://pacompendium.com/walking/
- title: 'Herrmann et al., Journal of Sport and Health Science: 2024 Adult Compendium of Physical Activities (Jan 2024)'
  url: https://pmc.ncbi.nlm.nih.gov/articles/PMC10818145/
---

<div class="tool" id="walk">
<div class="row"><label>Your weight<input id="w" type="number" value="160" min="1" step="any"></label><label>Unit<select id="wu"><option value="lb">Pounds (lb)</option><option value="kg">Kilograms (kg)</option></select></label></div>
<div class="row"><label>Walking speed<input id="s" type="number" value="3" min="0.1" step="0.1"></label><label>Speed unit<select id="su"><option value="mi">mph</option><option value="km">km/h</option></select></label><label>Ground<select id="g"><option value="flat">Flat</option><option value="up1">Uphill, 1 to 5% grade</option><option value="up2">Uphill, 6 to 10% grade</option><option value="up3">Uphill, 11 to 20% grade</option><option value="down">Downhill</option></select></label></div>
<div class="row"><label>I know my<select id="m"><option value="t">Time in minutes</option><option value="d">Distance</option></select></label><label><span id="vl">Minutes</span><input id="v" type="number" value="30" min="0" step="any"></label></div>
<div class="result" id="out" aria-live="polite"></div></div>
<script>
function walkMet(mph,slope){if(!(mph>0)||mph>5.5)return null;if(slope==="up1")return 5.3;if(slope==="up2")return 7;if(slope==="up3")return 8.8;if(slope==="down")return 3.3;
return mph<2?2.3:mph<2.5?2.8:mph<2.8?3:mph<3.5?3.8:mph<4?4.8:mph<4.5?5.5:mph<5?7:8.5}
function walkCalc(kg,mph,slope,hours){var m=walkMet(mph,slope);if(!m||!(kg>0)||!(hours>=0))return null;var mi=mph*hours;return{met:m,kcal:m*kg*hours,extra:(m-1)*kg*hours,mi:mi,km:mi*1.609344,hours:hours}}
(function(){var $=function(i){return document.getElementById(i)},g=function(i){return parseFloat($(i).value)||0},f=function(x,k){return x.toLocaleString("en-US",{minimumFractionDigits:k,maximumFractionDigits:k})},K=1.609344;
function run(){var km=$("su").value==="km",t=$("m").value==="t",mph=g("s")/(km?K:1),kg=g("w")*($("wu").value==="lb"?0.45359237:1),v=Math.max(0,g("v"));
$("vl").textContent=t?"Minutes":km?"Distance (km)":"Distance (miles)";
if(mph>5.5){$("out").textContent="That is faster than 5.5 mph (8.9 km/h), which is a run for most people. Enter a walking speed.";return}
var x=walkCalc(kg,mph,$("g").value,t?v/60:mph>0?v/(km?K:1)/mph:0);
if(!x){$("out").textContent="Enter a weight and a speed above zero.";return}
var mins=Math.round(x.hours*60),dist=km?x.km:x.mi,u=km?"km":"mile";
$("out").innerHTML="Calories burned<span class=big>about "+f(x.kcal,0)+"</span>"+f(x.extra,0)+" of these are on top of what you would use at rest.<br>"+(t?"Distance: "+f(dist,2)+(km?" km":" miles"):"Time: "+(mins>=60?Math.floor(mins/60)+" h ":"")+mins%60+" min")+(dist>0?" · "+f(x.kcal/dist,0)+" calories per "+u:"")+"<br>MET value used: "+f(x.met,1)}
$("su").addEventListener("input",function(){var s=g("s"),k=this.value==="km"?K:1/K;$("s").value=Math.round(s*k*10)/10;if($("m").value==="d")$("v").value=Math.round(g("v")*k*100)/100});
$("wu").addEventListener("input",function(){$("w").value=Math.round(g("w")*(this.value==="kg"?0.45359237:1/0.45359237)*10)/10});
document.querySelectorAll("#walk input,#walk select").forEach(function(i){i.addEventListener("input",run)});run()})();
</script>

Not sure of your speed? Walk for 10 minutes, check the distance on your phone and multiply by 6. This is an estimate for healthy adults, not medical advice.

## How many calories do you burn walking for 30 minutes?

Flat, firm ground, total calories:

| Your weight | 2 mph | 3 mph | 3.5 mph | 4 mph |
| --- | --- | --- | --- | --- |
| 120 lb (54 kg) | 76 | 103 | 131 | 150 |
| 140 lb (64 kg) | 89 | 121 | 152 | 175 |
| 160 lb (73 kg) | 102 | 138 | 174 | 200 |
| 180 lb (82 kg) | 114 | 155 | 196 | 225 |
| 200 lb (91 kg) | 127 | 172 | 218 | 249 |
| 220 lb (100 kg) | 140 | 190 | 239 | 274 |
| 250 lb (113 kg) | 159 | 215 | 272 | 312 |

Double the figure for an hour, or halve it for 15 minutes.

## How many calories do you burn per mile?

At 3 mph on flat ground, about 69 calories a mile at 120 lb, 92 at 160 lb and 115 at 200 lb. Going faster changes the per-mile figure only a little. At 4 mph the same three people burn about 75, 100 and 125.

## The formula for calories burned walking

**Calories = MET × weight in kg × time in hours**

A MET compares an activity with sitting still. The 2024 Compendium of Physical Activities puts resting energy use at about 1 calorie per kilogram of body weight per hour, so an activity rated 3.8 METs uses about 3.8 times that.

**Example:** 70 kg, 45 minutes at 3.5 mph. The MET value is 4.8, so 4.8 × 70 × 0.75 = **252 calories**.

## MET values for walking

These are the Compendium figures the calculator uses. Speeds that fall in a gap between two rows use the slower row.

| Pace on flat ground | MET |
| --- | --- |
| Under 2 mph, strolling | 2.3 |
| 2 to 2.4 mph, slow | 2.8 |
| 2.5 mph | 3.0 |
| 2.8 to 3.4 mph, moderate | 3.8 |
| 3.5 to 3.9 mph, brisk | 4.8 |
| 4 to 4.4 mph, very brisk | 5.5 |
| 4.5 to 4.9 mph | 7.0 |
| 5 to 5.5 mph | 8.5 |

## How much do hills add?

A lot. These are for 30 minutes at 160 lb. On hills the Compendium gives one value per slope, so here your speed changes the distance but not the calories per minute.

| Ground | MET | Calories |
| --- | --- | --- |
| Flat, 3 mph | 3.8 | 138 |
| Uphill, 1 to 5% | 5.3 | 192 |
| Uphill, 6 to 10% | 7.0 | 254 |
| Uphill, 11 to 20% | 8.8 | 319 |
| Downhill | 3.3 | 120 |

## How accurate is this?

Treat it as a fair average. The Compendium's authors say it "does not reflect precise individual" energy use, because age, sex, height and body composition all shift your resting rate. Its values are meant for adults aged 19 to 59 without significant health conditions. Wind, soft ground and a heavy bag also change the result.

Planning a route or a schedule? Work out walking time with the [time duration calculator](/time-duration-calculator/), or check the [BMI calculator](/bmi-calculator/) for another general measure and its limits.
