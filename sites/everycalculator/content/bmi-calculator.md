---
title: 'BMI Calculator: Body Mass Index in lb/ft or kg/cm'
listTitle: BMI calculator
description: Work out your body mass index from height and weight in US or metric units, see the adult BMI category and the healthy weight range for your height.
category: Everyday
type: tool
appCategory: HealthApplication
featured: true
order: 7
answer: "BMI is weight in kilograms divided by height in metres squared, or 703 times weight in pounds divided by height in inches squared. For adults, under 18.5 is underweight, 18.5 to under 25 is healthy weight, 25 to under 30 is overweight and 30 or more is obesity. At 5 ft 9 in and 160 lb, BMI is 23.6."
date: 2026-12-03
faq:
- q: What is a healthy BMI for adults?
  a: The CDC puts the healthy weight range at a BMI of 18.5 to under 25 for adults aged 20 and over. The calculator shows what that range means in pounds or kilograms for your height.
- q: Is BMI accurate for athletes or older adults?
  a: BMI does not measure body fat directly, so a muscular person can score as overweight and an older adult with low muscle can score as healthy. It is a screening number, not a diagnosis, so talk to a doctor about your own health.
- q: Does this BMI calculator work for children?
  a: No. Children and teens aged 2 to 19 use BMI-for-age percentiles that compare them with others of the same age and sex. Use the CDC child and teen BMI calculator instead.
- q: How do I calculate BMI by hand in pounds and inches?
  a: Multiply your weight in pounds by 703, then divide by your height in inches squared. For 160 lb and 69 inches, 160 × 703 = 112,480, and 112,480 ÷ 4,761 = 23.6.
sources:
- title: 'CDC: Adult BMI Categories (Dec 2026)'
  url: https://www.cdc.gov/bmi/adult-calculator/bmi-categories.html
- title: 'CDC: Adult BMI Calculator (Dec 2026)'
  url: https://www.cdc.gov/bmi/adult-calculator/index.html
---

<div class="tool">
<div class="row"><label>Units<select id="u"><option value="us">US (ft, in, lb)</option><option value="m">Metric (cm, kg)</option></select></label></div>
<div class="row" id="usrow"><label>Height (ft)<input id="ft" type="number" value="5" min="0"></label><label>Height (in)<input id="inch" type="number" value="9" min="0" step="0.1"></label><label>Weight (lb)<input id="lb" type="number" value="160" min="0" step="0.1"></label></div>
<div class="row" id="mrow" hidden><label>Height (cm)<input id="cm" type="number" value="175" min="0" step="0.1"></label><label>Weight (kg)<input id="kg" type="number" value="70" min="0" step="0.1"></label></div>
<div class="result" id="out"></div></div>
<script>
function bmiCalc(kg,m){if(!(kg>0&&m>0))return null;var b=kg/(m*m);var cat=b<18.5?"Underweight":b<25?"Healthy weight":b<30?"Overweight":b<35?"Obesity (class 1)":b<40?"Obesity (class 2)":"Obesity (class 3)";return{bmi:b,cat:cat,lo:18.5*m*m,hi:25*m*m}}
function bmiRun(){var g=function(id){return parseFloat(document.getElementById(id).value)||0},us=document.getElementById("u").value==="us";
document.getElementById("usrow").hidden=!us;document.getElementById("mrow").hidden=us;
var kg,m;if(us){kg=g("lb")*0.45359237;m=(g("ft")*12+g("inch"))*0.0254}else{kg=g("kg");m=g("cm")/100}
var r=bmiCalc(kg,m),o=document.getElementById("out");if(!r){o.textContent="Enter your height and weight.";return}
var rng=us?(r.lo/0.45359237).toFixed(1)+" to "+(r.hi/0.45359237).toFixed(1)+" lb":r.lo.toFixed(1)+" to "+r.hi.toFixed(1)+" kg";
o.innerHTML="Your BMI<span class=big>"+r.bmi.toFixed(1)+"</span>"+r.cat+" · Healthy weight for your height (BMI 18.5 to under 25): "+rng}
document.querySelectorAll(".tool input,.tool select").forEach(function(i){i.addEventListener("input",bmiRun)});bmiRun();
</script>

This calculator is for adults aged 20 and over. It uses the same formula and categories as the CDC adult BMI calculator.

## How do you calculate BMI?

**Metric:** BMI = weight (kg) ÷ height (m)²

**US units:** BMI = 703 × weight (lb) ÷ height (in)²

The 703 converts pounds and inches into the metric result, so both formulas give the same number.

## What do BMI numbers mean?

| BMI | Adult category (CDC) |
| --- | --- |
| Below 18.5 | Underweight |
| 18.5 to under 25 | Healthy weight |
| 25 to under 30 | Overweight |
| 30 to under 35 | Obesity, class 1 |
| 35 to under 40 | Obesity, class 2 |
| 40 or more | Obesity, class 3 (severe) |

## Worked examples

| Height | Weight | Calculation | BMI | Category |
| --- | --- | --- | --- | --- |
| 5 ft 9 in (69 in) | 160 lb | 703 × 160 ÷ 69² | 23.6 | Healthy weight |
| 5 ft 4 in (64 in) | 175 lb | 703 × 175 ÷ 64² | 30.0 | Obesity, class 1 |
| 175 cm | 70 kg | 70 ÷ 1.75² | 22.9 | Healthy weight |
| 160 cm | 45 kg | 45 ÷ 1.60² | 17.6 | Underweight |

## What is a healthy weight for my height?

Rearrange the formula: healthy weight runs from 18.5 × height² to just under 25 × height² (height in metres, weight in kg). For someone 175 cm tall that is 56.7 kg to 76.6 kg. The calculator above shows this range for whatever height you enter, in pounds or kilograms.

## What BMI does not tell you

BMI is a quick screening number. It does not separate fat from muscle, and it does not show where fat is stored. Two people with the same BMI can have very different health. Use it as a starting point and discuss your results with a healthcare professional.

More everyday tools: the [age calculator](/age-calculator/) and the [percentage calculator](/percentage-calculator/) for working out a percentage change in weight.
