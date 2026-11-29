# UK company: step-by-step setup

One UK private limited company for both lines of work: MHN (study and visa guidance) and the web
studio. This is Track B from `08-international-company.md`. Fees below were correct at last check;
confirm each on the official page before paying.

**What it gives you:** a real company that clients can look up for free on Companies House, that can
sign contracts, send invoices, and hold a business account to receive payments from clients abroad.

**What it does not change:** if you do the work while living in Malaysia, Malaysian immigration and
tax rules still apply to you personally. Start by invoicing clients outside Malaysia, and check your
own pass conditions (EMGS, your university, or the Immigration Department) before taking payment from
Malaysian businesses.

## Decided so far (29 Nov 2026)

- **Name:** the first choice was "MHN INTERNATIONAL LTD", but an active company called **MHN LTD**
  (number 17113111, incorporated March 2026) exists. Companies House ignores words such as
  "International", "Group", "UK", "Services" and "Holdings" when comparing names, so it would very
  likely be refused as the "same as" MHN LTD. Use **MHN INTERNATIONAL ROUTE LTD**, which matches the
  existing brand "MHN International Route". Before filing, confirm it in a normal browser with the
  name availability checker:
  https://find-and-update.company-information.service.gov.uk/company-name-availability
  (A search on 29 Nov 2026 found no company with "MHN International" in its name.)
- **Director's passport:** Sudanese. See "Sudanese passport: what changes" below.

## Sudanese passport: what changes

- **Being a director is allowed.** UK sanctions on Sudan target named people and organisations, not
  Sudanese citizens in general.
- **Identity verification:** try the free GOV.UK ID Check app first; it reads the chip in an
  e-passport. If it does not accept the passport, use a formation agent that is an Authorised
  Corporate Service Provider (ACSP): they verify identity from your documents. Many agents sell a
  non-resident package that includes this, the registered office and the filing.
- **Banking is the hard part.** Payment companies decide case by case, and many treat Sudan as
  high-risk, so expect extra questions or refusals. Living in Malaysia helps, because residence
  usually matters more than nationality. Apply in this order and stop when one approves:
  1. Wise Business
  2. Airwallex
  3. Payoneer
  4. Revolut Business
  Prepare for each: passport, Malaysian pass, proof of Malaysian address (a bill or bank statement),
  the certificate of incorporation, and a short description of the business with a link to the website.
  Answer every question truthfully, including nationality; a false answer gets the account closed and
  the money frozen.
- **Stripe** (card payments): apply after the business account is open. If Stripe refuses, take
  payment by bank transfer to the business account, or by a payment link from the account provider.

## Before you start: decide these

| Item | What to decide | Suggestion |
|---|---|---|
| Company name | Must end in "Ltd" or "Limited" and not be the "same as" an existing name | **MHN INTERNATIONAL ROUTE LTD** (see above). Check: https://find-and-update.company-information.service.gov.uk/company-name-availability |
| Director | At least one person, 16 or older, any nationality, no UK residence needed | You |
| Shareholder | Who owns it | You, 100 shares at £1 each (£100 total, payable later) |
| Person with significant control (PSC) | Anyone owning over 25% | You |
| Business activity (SIC codes) | Up to four codes | 62012 Business and domestic software development; 62020 Information technology consultancy; 85600 Educational support services |
| Registered office | A UK address that receives official post. It is public | A registered-office service, roughly £20 to £60 a year |
| Service address | Where you receive post as director. It is public | The registered-office service, so your home address stays private |
| Registered email | Companies House sends official emails here. It is not public | A dedicated business email |
| Articles of association | The company's rule book | Choose "model articles" (the standard ones). Nothing to write |

## Step 1: Verify your identity (required for directors)

Every director must verify their identity with Companies House before or when the company is formed.

- **Option A, free:** GOV.UK One Login. Use the GOV.UK ID Check app with your passport (it reads the
  chip) and a selfie video. You get a personal code to use when you incorporate.
- **Option B, through an agent:** an Authorised Corporate Service Provider (ACSP), usually a company
  formation agent, verifies you as part of a paid package. Choose this if the app does not accept your
  passport.

## Step 2: Choose how to incorporate

| Route | Cost | Best if |
|---|---|---|
| **Directly with Companies House** (GOV.UK "Set up a private limited company") | £50 government fee, paid by card | You already have a registered-office address and verified identity |
| **Through a formation agent package** | About £50 to £150, often including the government fee, registered office for a year and identity verification | You want one company to handle the address, verification and filing together. Usually the easiest route from abroad |

## Step 3: Incorporate

Fill in the name, registered office, director, shareholder, PSC, SIC codes, model articles and
registered email from the table above. Approval usually comes within about 24 hours. Save:

- the **certificate of incorporation** (PDF)
- the **company number** (8 digits)
- the **authentication code** (needed to file anything later). Keep it private.

## Step 4: Business account and payments

- **Business account:** Wise Business or Revolut Business accept UK companies with directors living
  abroad, but acceptance depends on your nationality and country of residence. Apply to one; if
  refused, try the other.
- **Card payments from clients:** Stripe supports UK companies; link it to the business account.
- **Invoices:** every invoice shows the full company name, company number and registered office.

## Step 5: Show it to clients

- Add the company name, number and Companies House link to `website/verify-us.html` and the web
  studio's footer.
- Use the company name on contracts, invoices and WhatsApp Business profile.

## Every year after that

| Duty | When | Notes |
|---|---|---|
| Confirmation statement | Once a year, from the incorporation date | Small Companies House fee. Confirms details are up to date |
| Annual accounts | Within 9 months of the year end (first ones within 21 months of incorporation) | Even with little income |
| Corporation tax return | After each accounting year | Register with HMRC for corporation tax within 3 months of starting to trade |
| Keep records | Always | Invoices, receipts, bank statements |

A UK online accountant typically costs about £30 to £60 a month and handles accounts, tax return and
confirmation statement. Also ask an accountant whether the company is tax-resident in Malaysia,
because a company managed from Malaysia can be treated as Malaysian for tax.

## Checklist

- [ ] Decide name, check it is free on Companies House
- [ ] Verify identity (GOV.UK One Login, or through an agent)
- [ ] Buy registered-office address (or a formation package that includes it)
- [ ] Incorporate; save certificate, company number and authentication code
- [ ] Open business account (Wise Business or Revolut Business)
- [ ] Connect Stripe for card payments
- [ ] Register for corporation tax with HMRC within 3 months of first trading
- [ ] Add company details to the websites and invoice template
- [ ] Book an accountant before the first year end
