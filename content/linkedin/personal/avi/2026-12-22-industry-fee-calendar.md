---
id: li-personal-2026-12-22-industry-fee-calendar
channel: linkedin-personal
kind: post
schedule: '2026-12-22T08:30:00-08:00'
status: approved
standing_permission: SP-1
status_note: 'Approved by Avi in chat, Sun 20 Dec 2026 8:34 PM PT: "Approve W52, open & merge PR, attach PNGs, hand off to W&L" (SP-1). Approval note: Avi, 2026-12-20 20:34 PT. Personal-first: company page reshares about an hour later. Image attached at approval. Do not tag anyone.'
owner: content-studio
sources:
- research/sources/w52-fee-calendar-and-buyer-is-software-sources.md
- https://merchants.fiserv.com/en-us/partner-solutions/card-brand-updates/
- https://www08.wellsfargomedia.com/assets/pdf/small-business/merchant/merchant-passthrough-fees.pdf
- https://developer.mastercard.com/mdes-digital-enablement/documentation/llms-full.txt
- https://www.jpmorgan.com/payments/client-resource-center/pbi/europe-payment-brand-changes
- https://developers.tabapay.com/docs/updates-to-the-visa-digital-commerce-services-fee-vdcf
- https://usa.visa.com/content/dam/VCOM/download/about-visa/visa-rules-public.pdf (Oct 2026 edition, definition of Agentic Transaction)
- https://www.occ.gov/news-issuances/bulletins/2026/bulletin-2026-50.html (OCC final rule, 21 Oct 2026, effective 18 Jan 2027)
- https://www.fdic.gov/news/press-releases/2026/fdic-board-approves-final-rule-implementing-genius-act (FDIC final rule, 10 Dec 2026; 2-business-day redemption, reserves not pass-through insured, effective 18 Jan 2027)
- https://www.psr.org.uk/publications/policy-statements/ps261-market-review-of-card-scheme-and-processing-fees-final-decision-information-transparency-and-complexity-remedy-pricing-governance-remedy/ (PS26/1, pricing governance from end Nov 2026, ITC from July 2027)
- https://www.psr.org.uk/news-and-updates/latest-news/news/psr-requires-greater-transparency-from-mastercard-and-visa/ (PS26/3, 1 Dec 2026)
- https://www.slaughterandmay.com/insights/financial-regulation-weekly-bulletin/financial-regulation-weekly-bulletin-10-december-2026/ (Financial Services and Markets Bill [HL], Commons committee stage complete 3 Dec 2026)
- https://commonslibrary.parliament.uk/research-briefings/cbp-10886/ (Bill abolishes the PSR, transfers its responsibilities to the FCA)
- https://www.bankofengland.co.uk/paper/2026/ps/final-sterling-denominated-systemic-stablecoins-ps-and-code-of-practice (published 15 Dec 2026)
- https://www.mayerbrown.com/en/insights/publications/2026/12/stablecoin-payments-and-the-uk-crypto-perimeter-what-has-changed (UK Amending Regulations made 18 Nov 2026)
- https://www.jpmorgan.com/payments/client-resource-center/pbi/apac-payment-brand-changes (Mastercard crypto-funded card fee, 18 Jan Europe and Canada)
links:
- 2026-11-expert-pieces-linkedin-personal-fee-calendar
assumptions:
- 'The 1 Feb example (1,000 card-amount pairs at 30 declines = 10 billable attempts each at $0.28) is labelled illustrative in the post. Cents-per-order figures and the 90 percent Germany approval-rate break-even are arithmetic on the cited rates: (1 - approval rate) x 0.700% equals 0.070% at 90 percent. The line that UK rules give grounds to demand dated, traceable schedules is judgement. The PSR pricing-governance direction binds the schemes, and the transparency direction (July 2027) gives acquirers fee-reconciliation information. It does not itself give merchants a right.'
fields:
  format: image post
  image: content/linkedin/company/assets/2026-w52/tue-fee-calendar.png
  image_alt: 'The Q1 2027 Payments Margin Calendar: a timeline of seven dated changes from 31 Dec to 1 Apr (MDES for Merchants decommissioned 31 Dec; undefined authorisation fee 1 Jan US; non-tokenised card-on-file fee 1 Jan UK/EU; GENIUS Act live and Mastercard crypto-funded card fee 18 Jan; excessive authorisation attempts 1 Feb; Visa card-not-present digital commerce fee 1 Apr), plus a UK leverage panel on PSR to FCA milestones from 30 Nov to 15 Dec.'
  first_comment: "The Margin Wars Briefing: one tactic a month you can run on Monday. Free, by invitation: https://themarginwars.com/briefing"
---
Nine days from now, seven Q1 dates start hitting payment statements across card schemes and stablecoin rails.

None of the card lines will show up in your blended rate.

They land on separate statement lines that product, risk, engineering, treasury and finance each assume someone else owns. Here is the Q1 2027 Payments Margin Calendar, in cents and basis points:

Card-scheme lines:
- 31 Dec: Mastercard decommissions MDES for Merchants. Unmigrated tokens face disruption—that hits stored-card approvals, worse than a fee.
- 1 Jan (US): Undefined authorisation fee rises from 0.30% ($0.05 min) to 0.35% ($0.10 min). A $20 order jumps from 6¢ to 10¢ (+67%).
- 1 Jan (UK/EU): Mastercard's non-tokenised card-on-file fee reaches the UK at 0.025% per approval. Germany shifts from 0.700% on declines to 0.070% on all attempts (90% approval break-even).
- 1 Feb (US): Excessive attempts drop from 35 declines in 30 days to 20, then $0.28 per attempt. Illustrative: 1,000 card-and-amount pairs at 30 declines = $2,800/month.
- 1 Apr (US): Visa CNP digital commerce fee rises from 0.015% to 0.0225% domestic (0.035% to 0.0525% international). A $200 order moves from 3.0¢ to 4.5¢, per auth message. Under Visa's rules, an agent-initiated purchase is e-commerce—it inherits every CNP line above.

The 18 Jan stablecoin double trigger:
- US: The GENIUS Act takes effect with final OCC (21 Oct) and FDIC (10 Dec) rules—permitted issuers, 1:1 reserves, 2-business-day redemption (FDIC). Reserves lack pass-through deposit insurance; tokenized deposits stay insured. Stablecoin settlement is now a licensed, reserve-priced rail.
- Europe & Canada: Mastercard's 0.05% crypto-funded card fee lands the same day.

Your UK leverage:
The PSR's pricing-governance direction on Visa and Mastercard fee decisions took effect end-Nov, UK profitability reporting was confirmed 1 Dec, the bill folding the PSR into the FCA cleared Commons committee 3 Dec, and the Bank of England published its final sterling stablecoin Code of Practice on 15 Dec. That gives you grounds to press for dated, traceable schedules—not a blended pass-through.

Monday:
1. Build one register: date, statement line, notice, owner. Rank by bps of your volume.
2. Cap soft-decline retries below 20 per card and amount in 30 days.
3. Price licensed stablecoin and tokenized-deposit settlement against cards before 18 Jan.
4. Demand your acquirer's written schedule and challenge any line you cannot trace.

Unowned statement lines do not stay flat. They compound.

https://themarginwars.com/writing?utm_source=linkedin&utm_medium=social&utm_campaign=2026-11-expert-pieces&utm_content=personal-fee-calendar

Views are my own.
