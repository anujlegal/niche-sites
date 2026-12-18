---
title: 'Steps to Miles Calculator: Convert Steps to Miles and km'
listTitle: Steps to miles
description: "Convert your step count to miles and kilometres, or miles to steps. Use an average step length, your own measured step, or a quick walk test for a closer answer."
category: Everyday
type: tool
appCategory: HealthApplication
featured: true
order: 30
answer: "To convert steps to miles, multiply your steps by your step length in inches and divide by 63,360 (the inches in a mile). With the average 2.5 ft (30 inch) step that the University of Iowa gives, 10,000 steps is about 4.7 miles (7.6 km) and one mile is about 2,100 steps. Measure your own step for a closer figure."
date: 2026-12-18
faq:
- q: How many steps are in a mile?
  a: "About 2,000 for walking, the average Healthline quotes. With a 30 inch step it is 2,112, with a 26 inch step it is 2,437 and with a 31 inch step it is 2,044. Running steps are longer, so a running mile takes fewer."
- q: How far is 10,000 steps?
  a: "About 4.1 to 4.9 miles for most walkers, depending on step length. With the 30 inch average it is 4.73 miles, or 7.62 km."
- q: What is the difference between a step and a stride?
  a: "A step is the distance from one heel to the other heel. A stride is two steps, from one heel back to the same heel. Pedometers and phones count steps, so use step length here."
- q: Why does my phone show a different distance?
  a: "Phones and watches estimate step length from the height you entered, and some use GPS outdoors. If your tracker's distance looks wrong, measure your step with the walk test and set it in the tracker's settings."
sources:
- title: 'Healthline: How to calculate stride length and step length (reviewed Sep 2018), citing the University of Iowa'
  url: https://www.healthline.com/health/stride-length
- title: 'Marathon Handbook: How many steps there are in a mile running (updated Mar 2024), citing Hoeger et al., ACSM Health & Fitness Journal (2008)'
  url: https://marathonhandbook.com/how-many-steps-there-are-in-a-mile-running/
---

<div class="tool" id="stp">
<div class="row"><label>Convert<select id="dir"><option value="s2m">Steps to distance</option><option value="m2s">Distance to steps</option></select></label><label id="ls">Steps<input id="s" type="number" value="10000" min="0" step="1"></label><label id="ld" style="display:none">Distance<input id="d" type="number" value="1" min="0" step="any"></label><label id="lu" style="display:none">Unit<select id="du"><option value="mi">Miles</option><option value="km">Kilometres</option></select></label></div>
<div class="row"><label>Step length<select id="sl"><option value="30">Average walker, 30 in (76 cm)</option><option value="26">Average woman, 26 in (66 cm)</option><option value="31">Average man, 31 in (79 cm)</option><option value="own">I know my step length</option><option value="test">Work it out from a walk test</option></select></label></div>
<div class="row" id="own" style="display:none"><label>My step length<input id="ol" type="number" value="28" min="1" step="any"></label><label>Unit<select id="ou"><option value="in">Inches</option><option value="cm">Centimetres</option></select></label></div>
<div class="row" id="test" style="display:none"><label>Distance walked (feet)<input id="tf" type="number" value="20" min="1" step="any"></label><label>Steps counted<input id="tn" type="number" value="9" min="1" step="1"></label></div>
<div class="result" id="out" aria-live="polite"></div></div>
<script>
var ST={IN_MI:63360,IN_KM:39370.0787,
stepIn:function(o){if(o.mode==="own")return o.unit==="cm"?o.len/2.54:o.len;if(o.mode==="test")return o.steps>0?o.feet*12/o.steps:0;return +o.mode},
toDist:function(steps,inch){var t=steps*inch;return{mi:t/ST.IN_MI,km:t/ST.IN_KM}},
toSteps:function(dist,unit,inch){return inch>0?Math.round(dist*(unit==="km"?ST.IN_KM:ST.IN_MI)/inch):0}};
(function(){var $=function(i){return document.getElementById(i)},g=function(i){return Math.max(0,parseFloat($(i).value)||0)},f=function(x,k){return x.toLocaleString("en-US",{minimumFractionDigits:k,maximumFractionDigits:k})};
function run(){var d=$("dir").value==="s2m",mode=$("sl").value,o=$("out");$("ls").style.display=d?"":"none";$("ld").style.display=$("lu").style.display=d?"none":"";$("own").style.display=mode==="own"?"":"none";$("test").style.display=mode==="test"?"":"none";
var inch=ST.stepIn({mode:mode,len:g("ol"),unit:$("ou").value,feet:g("tf"),steps:g("tn")});
if(!(inch>0)){o.textContent="Enter a step length above zero.";return}
var per="Step length used: "+f(inch,1)+" in ("+f(inch*2.54,0)+" cm) · about "+f(ST.toSteps(1,"mi",inch),0)+" steps per mile, "+f(ST.toSteps(1,"km",inch),0)+" per km";
if(inch<15||inch>45)per+="<br>That step length is unusual for walking. Check the numbers you entered.";
if(d){var r=ST.toDist(g("s"),inch);o.innerHTML=f(g("s"),0)+" steps is<span class=big>"+f(r.mi,2)+" miles</span>"+f(r.km,2)+" km<br>"+per}
else{o.innerHTML=f(g("d"),2)+" "+($("du").value==="km"?"km":"miles")+" is about<span class=big>"+f(ST.toSteps(g("d"),$("du").value,inch),0)+" steps</span>"+per}}
document.querySelectorAll("#stp input,#stp select").forEach(function(i){i.addEventListener("input",run)});run()})();
</script>

The 30 inch average is the walking step length the University of Iowa gives, as quoted by Healthline. The 26 and 31 inch figures for women and men are the averages Marathon Handbook quotes from the University of Oklahoma Health Sciences Center. Everyone is different, so the walk test gives the closest answer.

## How to convert steps to miles

1. **Find your step length** in inches (see the walk test below).
2. **Multiply** your steps by the step length.
3. **Divide by 63,360**, the number of inches in a mile. For kilometres, multiply steps by step length in centimetres and divide by 100,000.

**Example: 8,000 steps with a 28 inch step.** 8,000 × 28 = 224,000 inches, and 224,000 ÷ 63,360 = **3.54 miles**. In metric, 28 inches is 71.1 cm, so 8,000 × 71.1 ÷ 100,000 = **5.69 km**.

## How many miles is 5,000, 10,000 or 20,000 steps?

| Steps | 26 in step | 30 in step | 31 in step |
| --- | --- | --- | --- |
| 1,000 | 0.41 mi | 0.47 mi | 0.49 mi |
| 2,000 | 0.82 mi | 0.95 mi | 0.98 mi |
| 5,000 | 2.05 mi | 2.37 mi | 2.45 mi |
| 7,500 | 3.08 mi | 3.55 mi | 3.67 mi |
| 10,000 | 4.10 mi | 4.73 mi | 4.89 mi |
| 15,000 | 6.16 mi | 7.10 mi | 7.34 mi |
| 20,000 | 8.21 mi | 9.47 mi | 9.79 mi |

## How many steps are in a mile or a kilometre?

| Step length | Steps per mile | Steps per km |
| --- | --- | --- |
| 24 in (61 cm) | 2,640 | 1,640 |
| 26 in (66 cm) | 2,437 | 1,514 |
| 28 in (71 cm) | 2,263 | 1,406 |
| 30 in (76 cm) | 2,112 | 1,312 |
| 31 in (79 cm) | 2,044 | 1,270 |
| 33 in (84 cm) | 1,920 | 1,193 |

Running takes fewer steps per mile because each step is longer. In the ACSM study Marathon Handbook reports, a runner 70 inches tall took about 1,862 steps per mile at a 12 minute mile and about 1,001 at a 6 minute mile.

## How to measure your step length

Healthline's method, based on the University of Iowa:

1. Mark a start and finish line about 20 feet apart with tape or chalk.
2. Start walking about 10 feet before the first mark so you are at your normal pace when you cross it.
3. Count your steps between the two marks.
4. Divide the distance in feet by your steps. 20 ft ÷ 9 steps = 2.22 ft, or 26.7 inches.

For a closer figure, walk a longer known distance (a running track or a measured path) and repeat it three or four times, then use the average. Choose **Work it out from a walk test** in the tool and type in your distance and count.

## Steps, distance and calories

Distance is the bridge between steps and energy. Once you know how far you walked, the [calories burned walking calculator](/calories-burned-walking-calculator/) estimates the energy used. To track a long walk or a training plan, the [time duration calculator](/time-duration-calculator/) adds up your walking time, and the [BMI calculator](/bmi-calculator/) is there if you are following a weight goal.
