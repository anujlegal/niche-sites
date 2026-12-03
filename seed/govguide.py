def page(slug,fm,body):
    open(f"sites/govguide/content/{slug}.md","w").write("---\n"+fm.strip()+"\ndate: 2026-12-01\n---\n\n"+body)

page("renew-us-passport-online",'''
title: "How to Renew a US Passport Online: Eligibility, Fees and Steps"
listTitle: "Renew a US passport online"
description: "Step-by-step guide to renewing a US passport online through MyTravelGov: who qualifies, the $130 fee, the digital photo, and how long it takes."
category: US
featured: true
answer: "You can renew a US passport online if your last passport was issued for 10 years, expires within a year or expired less than five years ago, your name has not changed and you are not travelling abroad in the next 8 weeks. Sign in to MyTravelGov with Login.gov, upload a digital photo and pay $130 for a passport book on pay.gov."
howto:
  - "Check you are eligible: 10-year passport, expiring within a year or expired less than five years ago, same name, no international travel within 8 weeks."
  - "Sign in to MyTravelGov with a Login.gov account and choose Renew Your Passport."
  - "Fill in the application and upload a digital JPEG photo."
  - "Pay on pay.gov by card or ACH bank transfer."
  - "Keep your old passport; it will be cancelled. Sign up for status emails a week later."
faq:
  - q: "How much does it cost to renew a US passport online?"
    a: "$130 for an adult passport book, $30 for a passport card or $160 for both. Expedited service is $60 extra."
  - q: "Can I renew online if I am travelling soon?"
    a: "No. Online renewal is not available if you are travelling internationally within 8 weeks. Renew by mail with expedited service or book an in-person appointment instead."
  - q: "Do I need to mail my old passport?"
    a: "No. For online renewal you keep it, but it is cancelled and cannot be used for travel."
sources:
  - title: "US Department of State: Renew my passport online"
    url: "https://travel.state.gov/content/travel/en/passports/have-passport/renew-online.html"
  - title: "US Department of State: Passport fees"
    url: "https://travel.state.gov/content/travel/en/passports/how-apply/fees.html"
''','''## Who can renew online

All of these must be true:

- Your most recent passport was issued for **10 years** (as an adult).
- It **expires within the next year**, or **expired less than five years ago**.
- Your **name is exactly the same** as on that passport, including spelling, hyphens and spacing.
- You are **not travelling abroad in the next 8 weeks**.
- You are renewing a book as a book, a card as a card, or both together.

If any of these do not apply, renew by mail with Form DS-82 or apply in person.

## Fees

| Item | Fee |
| --- | --- |
| Adult passport book renewal | $130 |
| Passport card renewal | $30 |
| Book and card together | $160 |
| Expedited service (optional) | +$60 |
| 1 to 2 day delivery of the book (optional) | +$21.36 |

## Step by step

1. **Sign in** to MyTravelGov using a Login.gov account.
2. Choose **Renew Your Passport** on the home page. Applications open during a limited window each day and close when the daily limit is reached. You can save and come back within 30 days.
3. **Upload a digital photo** in JPEG format. You do not mail a printed photo.
4. **Pay on pay.gov** by credit card, debit card or ACH bank transfer. You get a pending email first, then a confirmation that can take up to 3 days.
5. **Keep your old passport** but do not travel with it. It is cancelled when you apply.
6. About a week later, sign up for **status emails** on the Online Passport Status System.

## How long it takes

Routine processing applies by default. If you need your passport in 3 to 8 weeks, pay for expedited service; if you need it in under 3 weeks, book an in-person appointment at a passport agency.
''')

page("renew-uk-passport-online",'''
title: "How to Renew a UK Passport: Online Fee, Paper Form and Timing"
listTitle: "Renew a UK passport"
description: "What it costs to renew an adult UK passport online (£102) or by paper form (£115.50), who can use the service and what to do if you need it urgently."
category: UK
featured: true
answer: "Renewing an adult UK passport costs £102 online or £115.50 with a paper form. You can use the adult service if you are 16 or over, or turning 16 within 3 weeks. Check HM Passport Office's current processing time before you apply, and do not book travel until the new passport arrives."
howto:
  - "Check the current processing time on GOV.UK."
  - "Apply online and pay £102, or use a paper form and pay £115.50."
  - "Send any documents you are asked for, including your old passport."
  - "Track the application with your reference number."
  - "Receive the new passport by courier or Royal Mail."
faq:
  - q: "How much is a UK passport renewal?"
    a: "£102 online or £115.50 by paper form for an adult passport."
  - q: "Can I travel on my old passport while I renew?"
    a: "Do not book travel until you have the new passport, because it will have a different number from your old one."
  - q: "What if I need a passport urgently?"
    a: "HM Passport Office offers Online Premium and 1 week Fast Track services for urgent cases."
sources:
  - title: "GOV.UK: Renew or replace your adult passport"
    url: "https://www.gov.uk/renew-adult-passport"
''','''## Cost

| How you apply | Fee |
| --- | --- |
| Online | £102 |
| Paper form | £115.50 |

## Who this is for

The adult service is for people aged **16 or over**, or turning 16 within the next 3 weeks. Children need a separate child application, and if you live outside the UK there is a different route.

## Steps

1. **Check the current processing time** on GOV.UK before you start.
2. **Apply online** (cheaper and usually faster) or with a paper form.
3. **Send your old passport** and any documents you are asked for.
4. **Track your application** using the reference number in your confirmation.
5. Your new passport arrives by **courier or Royal Mail** in a plain package. If nobody is in, a card tells you how to collect it.

## Urgent travel

If you need a passport quickly, use the **Online Premium** or **1 week Fast Track** service instead. Do not book travel until the new passport is in your hands, because its number will change.
''')

page("renew-emirates-id",'''
title: "How to Renew Your Emirates ID: Steps, Fees and Late Fines"
listTitle: "Renew an Emirates ID"
description: "How residents and UAE nationals renew an Emirates ID through the ICP website, the UAEICP app or a service centre, with the fee structure and the late renewal fine."
category: UAE
featured: true
answer: "Emirates IDs are renewed through ICP: on the smart services website, the UAEICP app, a typing centre or a customer happiness centre. For residents the card fee is AED 100 for each year of residence visa validity, plus service charges that depend on the channel. Urgent service costs AED 150 more, and late renewal after the grace period is fined AED 20 a day up to AED 1,000."
howto:
  - "Renew your residence visa first if it is also expiring; the ID follows the visa."
  - "Apply on the ICP smart services website, the UAEICP app, a typing centre or a service centre."
  - "Upload or confirm your passport, visa and photo details."
  - "Pay the card fee plus the service fee shown for your channel."
  - "Give biometrics if asked, then track the card status on ICP."
faq:
  - q: "How much does it cost to renew an Emirates ID for expats?"
    a: "The card fee is AED 100 per year of visa validity, plus service and delivery charges that vary by channel. Check the final total on ICP before you pay."
  - q: "Is there a fine for an expired Emirates ID?"
    a: "Yes. After the grace period, a fine of AED 20 per day applies, up to a maximum of AED 1,000."
  - q: "Can I renew my Emirates ID online?"
    a: "Yes, through the ICP smart services website or the UAEICP app. You may still need to visit a centre for biometrics."
sources:
  - title: "UAE Government portal: Emirates ID"
    url: "https://u.ae/en/information-and-services/visa-and-emirates-id/emirates-id"
  - title: "Ajman Government: Renew ID card"
    url: "https://www.ajman.ae/en/happiness-bundle/services/most-used-services/renew-id-card"
''','''## Where to renew

ICP (the Federal Authority for Identity, Citizenship, Customs and Port Security) handles Emirates ID renewals through:

- the **ICP smart services website**
- the **UAEICP app** on iPhone and Android
- **authorised typing centres**
- ICP **customer happiness centres**

Only use official channels. ICP warns residents to get services through its own website and app.

## Fees

| Fee | Amount |
| --- | --- |
| Card fee, residents | AED 100 per year of visa validity |
| Card fee, UAE nationals | AED 100 for a five-year card |
| Service and printing fees | Vary by channel (online, app, typing centre) |
| Urgent service | AED 150 extra, at service centres |
| Late renewal fine | AED 20 a day after the grace period, up to AED 1,000 |

The total you pay is shown before payment. Service charges change, so treat any all-in figure you see online, including here, as a guide only.

## Steps for residents

1. **Renew your residence visa first** if it is expiring. The ID card validity follows the visa.
2. **Start the application** on the ICP website or app, or at a typing centre.
3. **Check your details** and upload anything requested, such as your passport and photo.
4. **Pay** the card fee plus the service fee for your channel.
5. **Give biometrics** if the system asks you to visit a centre.
6. **Track the status** on ICP and collect the card or wait for delivery.
''')
print("ok")
