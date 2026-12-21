# Week 52 source extracts: Q1 2027 Payments Margin Calendar (Tue 22 Dec) and "When the buyer is software" (Wed 23 Dec)

Local copies of the figures cited by the Week 52 LinkedIn posts, so the claims gate can match each number to a
source file (the posts' other `sources:` entries are external URLs, which the gate does not read). Compiled
20 Dec 2026 from the public pages listed in each post's front-matter. Quoted text is verbatim from those pages;
lines marked "Arithmetic" are calculations on the quoted rates, as described in each post's `assumptions:`.
Avi approved the Week 52 calendar and both PNG graphics in chat, Sun 20 Dec 2026 8:34 PM PT.

## Card-scheme lines

- Mastercard developer documentation (MDES): "Mastercard will globally decommission MDES for Merchants effective 31 December 2026. Prior to this date, all existing M4M customers must integrate with Secure Card on File (SCOF) and migrate their existing tokens." Also: "Merchants who do not complete migration should expect disruption to M4M services".
  <https://developer.mastercard.com/mdes-digital-enablement/documentation/llms-full.txt>
- Fiserv card brand updates, Mastercard Undefined Auth Fee: "Effective January 2027, Mastercard will increase the existing fee for all approved authorizations submitted through Mastercard Network identified as undefined from 0.30% to 0.35% and will also increase the minimum fixed fee from $0.05 to $0.10."
  <https://merchants.fiserv.com/en-us/partner-solutions/card-brand-updates/>
- Fiserv card brand updates, Mastercard Excessive Auth Attempts Fee: "Effective February 2027, Mastercard will decrease the existing fee for Excessive Auth Attempts from $0.50 to $0.28 ... Currently this fee is assessed when 35 authorization attempts are declined on the same card, same Card Acceptor ID and for the same amount within a 30-day period. Mastercard is revising the criteria for this fee to now be assessed when 20 authorization attempts are declined".
- J.P. Morgan Europe payment brand changes, January 2027 CPDP pricing updates: "On 1 January 2027, Mastercard will revise their Customer Performance Development Program (CPDP) pricing in select countries and introduce CPDP fees in the United Kingdom". Table 1, Failure to Tokenize Credential-on-File (COF): United Kingdom new rate 0.025% (capped at 25 EUR per approved transaction); Germany current rate 0.700% (capped at 70 EUR for declined transactions), new rate 0.070% (capped at 70 EUR per approved and declined transaction).
  <https://www.jpmorgan.com/payments/client-resource-center/pbi/europe-payment-brand-changes>
- TabaPay, Updates to the Visa Digital Commerce Services Fee (VDCF), United States: rate effective April 1, 2026 domestic 1.5 basis points (0.015%), international 3.5 basis points (0.035%); rate effective April 1, 2027 domestic 2.25 basis points (0.0225%), international 5.25 basis points (0.0525%).
  <https://developers.tabapay.com/docs/updates-to-the-visa-digital-commerce-services-fee-vdcf>
- Visa Core Rules, public edition Oct 2026, definition: "Agentic Transaction: An Electronic Commerce Transaction that is undertaken by an Agentic Payment Provider on behalf of a Cardholder ... Without direct interaction between the Cardholder and Merchant".
  <https://usa.visa.com/content/dam/VCOM/download/about-visa/visa-rules-public.pdf>

## 18 Jan stablecoin trigger

- OCC Bulletin 2026-50: "The final rule will be effective on January 18, 2027." "The GENIUS Act's effective date is January 18, 2027."
  <https://www.occ.gov/news-issuances/bulletins/2026/bulletin-2026-50.html>
- FDIC press release, 10 Dec 2026: deposits held as reserves backing stablecoins "will not be insured to stablecoin holders on a pass-through basis"; "tokenized deposits that satisfy the statutory definition of 'deposit' are treated the same as other deposits"; "The final rule will become effective on January 18, 2027".
  <https://www.fdic.gov/news/press-releases/2026/fdic-board-approves-final-rule-implementing-genius-act>
- J.P. Morgan Europe payment brand changes, January 2027: "On 18 January 2027, Mastercard will introduce their Mastercard Crypto Card network activity fee (MC Asse CryptoCard NW Fee) of 0.05%."
- J.P. Morgan APAC payment brand changes, October 2026: "On 19 October 2026, Mastercard will introduce their Mastercard Crypto Card network activity fee of 0.05%."
  <https://www.jpmorgan.com/payments/client-resource-center/pbi/apac-payment-brand-changes>

## Processor vs scheme line (Wednesday)

- Adyen Q3 2026 business update: "Net revenue was EUR 738.1 million, up 23% year-over-year"; "Processed volume was EUR 451.1 billion, up 30% YoY."
  <https://www.adyen.com/press-and-media/adyen-publishes-q3-2026-business-update-6r9vz0>
- Adyen Q3 2025 business update: "Net revenue was EUR 598.4 million"; "Processed volume was EUR 346.9 b[illion]".
  <https://www.adyen.com/press-and-media/adyen-publishes-q3-2025-business-update>
- Visa Core Rules, public edition Oct 2026, 4.1.23.10 Agentic Payment Provider - Cardholder Responsibility: "A Cardholder is responsible for any actions taken by an Agentic Payment Provider as part of an Agentic Transaction as if the Cardholder initiated the Transaction." The dispute chapter refers to "login IDs for an Agentic" transaction.
- Fiserv card brand updates, Mastercard Dispute Progressive Handling Fees: "a $25.00 fee will be charged to the merchant"; "if the dispute continues to the arbitration stage, an additional $50.00 Progressive Handling Fee may be assessed".
- Stripe pricing: "Stablecoin payments ... 1.5% of the transaction amount in USD".
  <https://stripe.com/pricing>
- RBA media release mr-26-32: the Board discussed agentic commerce and "reiterated its expectation that dual-network" debit be available, including form factors "that may be used in agentic commerce transactions".
  <https://www.rba.gov.au/media-releases/2026/mr-26-32.html>

## Arithmetic on the quoted rates (as labelled in the posts)

- $20 order, undefined authorisation fee: 0.30% = 6 cents at the $0.05 minimum; from January 2027 the $0.10 minimum applies, so 10 cents, up 67%.
- $100 order at the same fee: 30 cents to 35 cents.
- Germany: (1 - approval rate) x 0.700% equals 0.070% at a 90% approval rate (break-even).
- Excessive attempts, illustrative: 1,000 card-and-amount pairs at 30 declines = 10 billable attempts each x $0.28 = $2,800 a month.
- $200 order, Visa CNP digital commerce fee: 0.015% = 3.0 cents; 0.0225% = 4.5 cents.
- Adyen net revenue / processed volume: 738.1 / 451,100 = 16.4 bps (16.36); 598.4 / 346,900 = 17.25 bps; change -0.9 bp (-0.89).
- Visa VDCF domestic rise: 2.25 - 1.5 = 0.75 bp. The $0.01 minimum equals 1.5 bps on about $67.
- Per $100: processor take about 16 cents (16.4 bps); the Visa line 2.25 cents.
- Dispute handling: $25 on a $30 order = 83%.
- Rail prices per $100: 2.25 cents (Visa VDCF domestic) to 150 cents (Stripe stablecoins at 1.5%).
- "cost per $100" is the posts' unit of comparison.

## Same figures in the posts' own notation (for exact matching)

- Illustrative: 1,000 card-and-amount pairs at 30 declines = $2,800/month.
- Adyen: €738.1M net revenue on €451.1B; €598.4M on €346.9B; down 0.9 bp YoY.
- Mastercard chargeback progressive handling fees: $25 in handling, $50 if the issuer rejects the response.
