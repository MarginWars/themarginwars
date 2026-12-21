---
id: li-personal-2026-12-23-thought-buyer-is-software
channel: linkedin-personal
kind: post
schedule: '2026-12-23T08:30:00-08:00'
status: approved
standing_permission: SP-1
status_note: 'Approved by Avi in chat, Sun 20 Dec 2026 8:34 PM PT: "Approve W52, open & merge PR, attach PNGs, hand off to W&L" (SP-1). Approval note: Avi, 2026-12-20 20:34 PT. Personal-first: company page reshares about an hour later. Image attached at approval. Do not tag anyone.'
owner: content-studio
sources:
- research/sources/w52-fee-calendar-and-buyer-is-software-sources.md
- https://www.adyen.com/press-and-media/adyen-publishes-q3-2026-business-update-6r9vz0 (EUR 738.1M net revenue, EUR 451.1B processed, volume +30% YoY)
- https://www.adyen.com/press-and-media/adyen-publishes-q3-2025-business-update (EUR 598.4M net revenue, EUR 346.9B processed)
- 'https://usa.visa.com/content/dam/VCOM/download/about-visa/visa-rules-public.pdf (Oct 2026 edition: Agentic Transaction definition; 1.7.6.1; 4.1.23.x; Chapter 11 evidence)'
- https://developers.tabapay.com/docs/updates-to-the-visa-digital-commerce-services-fee-vdcf
- https://merchants.fiserv.com/en-us/partner-solutions/card-brand-updates/ (Mastercard chargeback progressive handling fees)
- https://stripe.com/pricing
- https://www.jpmorgan.com/payments/client-resource-center/pbi/apac-payment-brand-changes
- https://www.jpmorgan.com/payments/client-resource-center/pbi/europe-payment-brand-changes
- https://www.rba.gov.au/media-releases/2026/mr-26-32.html
- https://docs.stripe.com/payments/cards/mastercard-tlid
- https://support.checkout.com/hc/en-us/articles/33589249067538-Mastercard-Transaction-Link-Identifier
links:
- 2026-11-expert-pieces-linkedin-personal-buyer-is-software
assumptions:
- 'The 16.4 and 17.25 bps figures are computed from the net revenue and processed volume in Adyens own Q3 2026 and Q3 2025 updates. Cents-per-$100 and order-size break-evens are arithmetic on the cited rates. The paragraph beginning My read is labelled judgement. The 1 Feb illustration in the Tuesday post is labelled illustrative.'
fields:
  format: image post
  image: content/linkedin/company/assets/2026-w52/wed-buyer-is-software.png
  image_alt: 'When the buyer is software, there is no button to brand. A bar chart compares one processor''s net revenue per euro processed (-0.89 bp, Q3 2025 to Q3 2026) with one Visa card-not-present digital commerce fee line (+0.75 bp from 1 Apr 2027). Below: branded checkout owned the human click, branded button, stored credential and checkout data; agent purchases arrive as a token, liability follows the agent''s instruction, rails become a cost line, and the payment record joins them up. Checkout, fraud and disputes, treasury and FX, and acquiring each hit their own target, and nobody owns cost per $100.'
  first_comment: "The Margin Wars Briefing: one tactic a month you can run on Monday. Free, by invitation: https://themarginwars.com/briefing"
---
When the buyer is software, there is no button to brand.

Processing prices like a commodity—while scheme lines quietly take the spread.

Adyen's Q3 2026 update: €738.1M net revenue on €451.1B (16.4 bps), down 0.9 bp YoY (€598.4M on €346.9B, 17.25 bps) as volume rose 30% and net revenue 23%.

Beside it, one scheme line: Visa's US CNP digital commerce fee rises 0.75 bp in April (1.5 to 2.25 bps on orders above ~$67). Per $100, the processor's whole take is ~16¢; that one Visa line is 2.25¢.

Negotiate the processor, leave scheme lines unowned, and you fight over the smaller number.

Branded checkout earned its premium by owning the click, the stored credential and the checkout data. An agent takes all three.

1. Credential. Visa's Core Rules (Oct 2026) define an agentic transaction as e-commerce "without direct interaction between the Cardholder and Merchant". The credential arrives as a token from Visa or an enabler—not your checkout.

2. Liability. The cardholder answers for the agent "as if the Cardholder initiated the Transaction", and the issuer pays the acquirer if processed per those instructions. The catch: the agent provider holds the instruction. Visa's dispute chapter mentions "agentic" twice—both as a login ID.

Dispute costs are fixed-fee: an auth-related Mastercard chargeback runs $25 in handling, $50 if the issuer rejects your response (Fiserv). On a $30 order, $25 is 83%.

3. Rail. Published rail prices span 2.25¢ to 150¢ per $100, none like-for-like: Stripe lists stablecoins at 1.5%, Mastercard's 0.05% crypto-funded card fee hit Australia 19 Oct and reaches Europe and Canada 18 Jan, and the RBA (19 Nov) expects dual-network debit in every form factor, agents included.

My read, a judgement: the hard part is the org chart, not the stack. Leaders trade volume for contribution margin and unified stacks for speed. Checkout, fraud, treasury and acquiring each hit target while nobody owns cost per $100.

A unified stack unifies your half of the payment. The agent's half stays fragmented—and that is where margin leaks.

Monday:
1. Name one owner of cost per $100 across checkout, fraud, disputes, treasury and acquiring.
2. Label each payment by initiator and credential; price every rail in ¢ per $100 from your statements.
3. Contract for the agent provider's login ID and instruction expiry.
4. Keep an exit: link IDs from payments processed elsewhere may be yours to supply.
5. Join auth, clearing, fee and dispute data in one place.

Margin follows whoever can label, price and defend each payment.

https://themarginwars.com/writing?utm_source=linkedin&utm_medium=social&utm_campaign=2026-11-expert-pieces&utm_content=personal-buyer-is-software

Views are my own.
