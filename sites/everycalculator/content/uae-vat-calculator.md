---
title: 'UAE VAT Calculator: Add or Remove 5% VAT'
listTitle: UAE VAT 5%
description: Add 5% UAE VAT to a price or extract the VAT from a VAT-inclusive amount in AED. See the net amount, the VAT and the gross total, with the formulas explained.
category: Money
type: tool
appCategory: FinanceApplication
order: 12
answer: "UAE VAT is 5%. To add it, multiply the net price by 1.05: AED 1,000 becomes AED 1,050, with AED 50 VAT. To find the VAT inside a VAT-inclusive price, multiply by 5 and divide by 105: AED 1,050 × 5 ÷ 105 = AED 50. The net price is the total divided by 1.05."
date: 2026-12-04
faq:
- q: What is the VAT rate in the UAE?
  a: The standard rate is 5%. The Federal Tax Authority says VAT applies at 5% to goods and services unless a supply is specifically zero-rated or exempt under the VAT law.
- q: How do I calculate VAT from a total amount in the UAE?
  a: Multiply the VAT-inclusive total by 5 and divide by 105. For AED 525, that is 525 × 5 ÷ 105 = AED 25 VAT, and the price before VAT is AED 500.
- q: When did VAT start in the UAE?
  a: VAT was introduced in the UAE on 1 January 2018.
- q: When does a business have to register for VAT in the UAE?
  a: Registration is mandatory when taxable supplies and imports exceed AED 375,000 a year, and optional above AED 187,500, according to the UAE government portal.
sources:
- title: 'UAE Government Portal (u.ae): Register for VAT (updated Oct 2026)'
  url: https://u.ae/en/information-and-services/finance-and-investment/taxation/vat/valueaddedtaxvat
- title: 'Federal Tax Authority: VAT FAQs (checked Dec 2026)'
  url: https://tax.gov.ae/en/faqs
---

<div class="tool">
<div class="row"><label>I want to<select id="m"><option value="add" selected>Add 5% VAT</option><option value="rem">Remove VAT from a total</option></select></label><label id="al">Amount before VAT (AED)<input id="a" type="number" value="1000" min="0" step="0.01"></label><label>VAT rate (%)<input id="r" type="number" value="5" min="0" step="0.01"></label></div>
<div class="result" id="out"></div></div>
<script>
function r2(v){return Math.round((v+Number.EPSILON)*100)/100}
function vatCalc(mode,amount,rate){var k=rate/100;if(mode==="rem"){var vat=r2(amount*k/(1+k));return{net:r2(amount-vat),vat:vat,gross:r2(amount)}}var v=r2(amount*k);return{net:r2(amount),vat:v,gross:r2(amount+v)}}
function vatRun(){var g=function(id){return parseFloat(document.getElementById(id).value)||0},m=document.getElementById("m").value;
document.getElementById("al").firstChild.nodeValue=m==="rem"?"Amount including VAT (AED)":"Amount before VAT (AED)";
var x=vatCalc(m,g("a"),g("r")),f=function(v){return "AED "+v.toLocaleString("en-US",{minimumFractionDigits:2,maximumFractionDigits:2})};
document.getElementById("out").innerHTML=(m==="rem"?"Amount before VAT<span class=big>"+f(x.net)+"</span>VAT included "+f(x.vat)+" · Total "+f(x.gross):"Total with VAT<span class=big>"+f(x.gross)+"</span>VAT "+f(x.vat)+" · Net "+f(x.net))}
document.querySelectorAll(".tool input,.tool select").forEach(function(i){i.addEventListener("input",vatRun)});vatRun();
</script>

The rate box is set to the UAE standard rate of 5%. Results are rounded to 2 decimal places (fils).

## How do you add 5% VAT in the UAE?

**VAT = net amount × 0.05**

**Total = net amount × 1.05**

A AED 2,400 laptop before VAT has AED 120 VAT, so the customer pays AED 2,520.

## How do you remove VAT from a VAT-inclusive price?

**VAT = total × 5 ÷ 105** (the same as total ÷ 21)

**Net amount = total ÷ 1.05**

A receipt for AED 787.50 includes 787.50 ÷ 21 = AED 37.50 VAT, and the price before VAT was AED 750. Taking 5% off the total gives AED 39.38, which is wrong, because VAT was charged on the lower net price.

## Worked examples

| Net (AED) | VAT 5% | Total (AED) |
| --- | --- | --- |
| 100.00 | 5.00 | 105.00 |
| 250.00 | 12.50 | 262.50 |
| 999.00 | 49.95 | 1,048.95 |
| 10,000.00 | 500.00 | 10,500.00 |
| 375,000.00 | 18,750.00 | 393,750.00 |

## UAE VAT key facts

| Fact | Detail |
| --- | --- |
| Standard rate | 5% |
| Introduced | 1 January 2018 |
| Mandatory registration | Taxable supplies and imports over AED 375,000 a year |
| Voluntary registration | Supplies and imports over AED 187,500 a year |
| Other rates | Some supplies are zero-rated (0%) or exempt under the VAT law. Residential property is generally exempt. |

Whether a specific item is zero-rated or exempt depends on the VAT law and FTA guidance, so check with the Federal Tax Authority or a tax adviser before invoicing at anything other than 5%.

Working out an end-of-service payment? Use the [UAE gratuity calculator](/uae-gratuity-calculator/). For US prices, the [sales tax calculator](/sales-tax-calculator/) adds or removes state sales tax the same way.
