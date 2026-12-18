---
title: 'Electricity Cost Calculator: What an Appliance Costs to Run'
listTitle: Appliance electricity cost
description: "Find what any appliance costs to run per hour, day, month and year. Enter the watts, hours of use and your price per kWh. Works in dollars, pounds, dirhams or euros."
category: Money
type: tool
appCategory: FinanceApplication
featured: true
order: 29
answer: "To work out the electricity cost of an appliance, multiply its watts by the hours you use it, divide by 1,000 to get kWh, then multiply by your price per kWh. A 1,500 W heater run for 4 hours uses 6 kWh. At the US average residential price of 18.17 cents per kWh (EIA, September 2026), that is about $1.09 a day."
date: 2026-12-18
faq:
- q: How do I find the wattage of an appliance?
  a: "Look on the label or plate on the back or bottom, or in the manual. If it only lists volts and amps, multiply them: 120 V × 10 A is 1,200 W. The tool does this for you."
- q: What is the average price of electricity in the US?
  a: "The EIA's Electric Power Monthly gives a US average residential price of 18.17 cents per kWh for September 2026, up from 18.05 cents a year earlier. Prices ran from about 13 cents in Nevada to over 48 cents in Hawaii."
- q: Does an appliance use its full wattage all the time?
  a: "Not always. Fridges, freezers, air conditioners and heaters with a thermostat switch on and off, so the label wattage overstates their use. Enter fewer hours, or use a plug-in energy meter for a real reading."
- q: How do I find my own price per kWh?
  a: "Your bill shows the energy charge per kWh. Some bills split it into supply and delivery charges, so add those together. Fixed daily or monthly charges do not change with use, so leave them out."
sources:
- title: 'U.S. Energy Information Administration: Electric Power Monthly, Table 5.6.A, September 2026 (released 24 Nov 2026)'
  url: https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_6_a
---

<div class="tool" id="elc">
<div class="row"><label>Appliance power (watts)<input id="w" type="number" value="1500" min="0" step="any"></label><label>Hours used per day<input id="h" type="number" value="4" min="0" max="24" step="any"></label><label>Days used per week<input id="dw" type="number" value="7" min="0" max="7" step="1"></label></div>
<div class="row"><label>Currency<select id="cur"><option value="$">US dollars ($)</option><option value="£">Pounds (£)</option><option value="AED ">UAE dirhams (AED)</option><option value="€">Euros (€)</option></select></label><label>Price per kWh (<span id="pu">dollars</span>)<input id="p" type="number" value="0.1817" min="0" step="any"></label><label>How many of them<input id="n" type="number" value="1" min="1" step="1"></label></div>
<details><summary>Only know volts and amps?</summary><div class="row"><label>Volts<input id="v" type="number" placeholder="e.g. 120 or 230" min="0" step="any"></label><label>Amps<input id="a" type="number" placeholder="from the label" min="0" step="any"></label></div></details>
<div class="result" id="out" aria-live="polite"></div></div>
<script>
var EC={
kwh:function(watts,hours){return watts*hours/1000},
cost:function(o){var n=Math.max(1,Math.round(o.n||1)),perHour=o.w/1000*o.price*n,day=perHour*o.h,week=day*o.dw;return{kwhDay:EC.kwh(o.w,o.h)*n,perHour:perHour,day:day,week:week,month:week*52/12,year:week*52,kwhYear:EC.kwh(o.w,o.h)*n*o.dw*52}}};
(function(){var $=function(i){return document.getElementById(i)},g=function(i){return Math.max(0,parseFloat($(i).value)||0)},f=function(x,k){return x.toLocaleString("en-US",{minimumFractionDigits:k,maximumFractionDigits:k})};
var names={"$":"dollars","£":"pounds","AED ":"dirhams","€":"euros"};
function run(){var c=$("cur").value,o=$("out");$("pu").textContent=names[c];
if(g("v")>0&&g("a")>0)$("w").value=Math.round(g("v")*g("a")*10)/10;
var r=EC.cost({w:g("w"),h:Math.min(24,g("h")),dw:Math.min(7,Math.round(g("dw"))),price:g("p"),n:g("n")});
if(!(g("w")>0)){o.textContent="Enter the appliance power in watts.";return}
if(!(g("p")>0)){o.textContent="Enter your price per kWh from your electricity bill.";return}
var m=function(x){return c+f(x,x<10?2:0)};
o.innerHTML="Cost per month<span class=big>"+m(r.month)+"</span>Per hour of use: <b>"+c+f(r.perHour,3)+"</b> · per day: <b>"+m(r.day)+"</b> · per year: <b>"+m(r.year)+"</b><br>Energy: "+f(r.kwhDay,2)+" kWh on each day of use, "+f(r.kwhYear,0)+" kWh a year"}
$("cur").addEventListener("input",function(){if(this.value==="$")$("p").value=0.1817;else{$("p").value="";$("p").placeholder="From your bill"}});
document.querySelectorAll("#elc input,#elc select").forEach(function(i){i.addEventListener("input",run)});run()})();
</script>

The price starts at the US average residential rate of 18.17 cents ($0.1817) per kWh for September 2026, from the U.S. Energy Information Administration. If you pick pounds, dirhams or euros, type in the rate from your own bill, as prices differ by country, supplier and tariff. A month here is one twelfth of a year.

## How to calculate the electricity cost of an appliance

1. **Find the watts** on the appliance label. If it gives kilowatts, multiply by 1,000.
2. **Work out kWh:** watts × hours of use ÷ 1,000.
3. **Multiply by your price per kWh.**

**Example: 1,500 W space heater, 4 hours a day.** 1,500 × 4 ÷ 1,000 = 6 kWh a day. At $0.1817 per kWh that is 6 × 0.1817 = **$1.09 a day**, or about $397 a year if you used it every day (52 weeks).

**Example: 10 W LED bulb, 5 hours a day.** 10 × 5 ÷ 1,000 = 0.05 kWh, which is under a cent a day at the US average, or about $3.31 a year.

## What does it cost to run per hour?

Cost per hour of use at the US average of 18.17 cents per kWh. The wattages are examples: check the label on your own appliance, as models differ a lot.

| Power | Example of an appliance this size | Cost per hour | Cost per month at 3 hours a day |
| --- | --- | --- | --- |
| 10 W | LED bulb | $0.002 | $0.17 |
| 100 W | Laptop on charge | $0.018 | $1.65 |
| 500 W | Desktop PC under load | $0.091 | $8.27 |
| 1,000 W | Microwave | $0.18 | $16.53 |
| 1,500 W | Space heater on high | $0.27 | $24.80 |
| 2,000 W | Hair dryer | $0.36 | $33.07 |
| 3,000 W | Electric oven element | $0.55 | $49.60 |

Heaters, ovens and anything else with a thermostat cycle on and off, so their real cost is often lower than the table suggests.

## How much does electricity cost in different states?

The national figure hides big differences. In the EIA's September 2026 data, residential prices were:

| State | Cents per kWh |
| --- | --- |
| Hawaii | 48.31 |
| Maine | 31.29 |
| Massachusetts | 30.97 |
| US average | 18.17 |
| Louisiana | 13.33 |
| Tennessee | 13.29 |
| Nevada | 13.25 |

The same 1,500 W heater, 4 hours a day, costs about $0.80 a day in Nevada and $2.90 in Hawaii. 2026 figures are preliminary and the EIA updates them monthly.

## Why your bill may not match

- **Fixed charges:** many bills add a daily or monthly standing charge that stays the same however much you use.
- **Tiered or time-of-use rates:** some tariffs charge more after a set number of kWh or at peak hours. Use the rate for the hours you run the appliance.
- **Standby power:** TVs, consoles and chargers draw a little even when "off".
- **Thermostats and compressors:** fridges, freezers and air conditioners rarely run at full power all day.

Working out a budget? Try the [50/30/20 budget calculator](/50-30-20-budget-calculator/), see how small savings add up with the [savings goal calculator](/savings-goal-calculator/), or compare running a car with the [fuel cost calculator](/fuel-cost-calculator/).
