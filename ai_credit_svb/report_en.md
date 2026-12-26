---
layout: default
title: AI credit risk — are Oracle and CoreWeave the next SVB? (December 25, 2026)
---

# AI credit risk: are Oracle and CoreWeave the next SVB?

**Session 99 · 2026-12-25 · [简体中文](report_cn)**

> **Question:** Research CDS, especially on AI names such as neoclouds and Oracle, "they look like potential risks to me", and map them to SVB.

## 1. The short answer

**You found the right pressure points, but "like SVB" is only half right.**

- **The CDS market is clearly more worried about these two.** Five-year CDS on December 22: CoreWeave **1,140bp**, Oracle **357bp**. Microsoft was about 43bp on December 21. [C1, C2]
- **Where they resemble SVB:** revenue is concentrated in a few customers, and one of them, OpenAI, itself depends on raising money. Also, **some customer money can flow back out**. Oracle has about **$13.3 billion** of customer prepayments to refund. CoreWeave also reclassified **$1.9 billion** from deferred revenue to current customer liabilities after contracts became cancellable. [D1, D2]
- **Where they differ:** bondholders and lenders generally cannot withdraw unconditionally at any time, as depositors can. But breached loan terms, early repayment demands, customer refunds or closed funding markets could still make stress arrive suddenly.
- **Their risks are different.** CoreWeave depends more on continued funding. Oracle is further from default but far larger: $134.9 billion of borrowings plus $263 billion of leases that have not started.
- **My hypothesis:** if a true "SVB" appears, it is more likely to be an institution that holds this debt and can itself face a run. This report **did not find** one that already fits, but public data are not enough to rule it out.

This is risk analysis, not a default forecast or investment advice.

## 2. What CDS say now

A CDS is insurance against a debt default. 100bp means paying $10,000 a year to insure $1 million of debt.

| Date (2026) | Oracle | CoreWeave | Basis |
|---|---|---|---|
| Late July | above 215 | about 855 | Via media; sources disagree on the exact date [C3] |
| November 20 | 327.9 | as high as 1,232.6 | Bloomberg, via media; CoreWeave is an intraday high [C3] |
| December 4 | **384.87, a record then** | — | Markit, Reuters report during the day [C4] |
| December 15 | 376 | 1,294 | Bloomberg, via media [C3] |
| December 22 | **356.9** | **1,139.8** | Bloomberg, via media [C1] |

**These are snapshots from news reports, not a continuous series of closing prices.** Vendors differ: ICE's estimate for December 4 was 396bp, and one report put Oracle above 400bp around December 10. [C5, R1] Oracle was about 143bp a year earlier. [C2] Read the direction and scale, not single digits.

Other companies are far lower: Broadcom 165, Nvidia 126, Meta 111, Amazon 84, Alphabet 84, Microsoft 43 (mostly December 21; Meta December 15; each usually rests on only 1–3 trades). [C2] **SoftBank**, a major OpenAI investor, was at about **585bp** on December 5 Tokyo time, the highest since 2009. [C6] I found no verifiable CDS quote for Nebius.

**What default odds does that imply?** Using the simple formula `1 − e^(−5 × spread ÷ (1 − recovery))` (divide the spread by 10,000 first; enter recovery as a decimal), with constant yearly default risk and 40% recovery, the five-year cumulative figure is about **61%** for CoreWeave and **26%** for Oracle. Changing recovery to 20%–60% gives 51%–76% and 20%–36%.

These are **numbers implied by prices, not forecasts of actual default odds**. They may exceed actual odds because prices also include investors' payment for risk, demand from banks insuring data-center loans [C5], and liquidity. CoreWeave trades mostly as an upfront payment plus a 5% coupon, so public data rarely convert cleanly into a spread. [C2]

**The recent direction is calmer.** CoreWeave had narrowed for five straight days through December 22. [C1] The same day S&P cut Nvidia from AA to AA-, citing internal controls and export-control investigations, not debt stress. [R2]

## 3. Side by side with SVB

| | SVB (2023) | Oracle | CoreWeave |
|---|---|---|---|
| **Customer concentration** | Technology and venture-capital circles | S&P estimated in July that about half of the contract backlog was OpenAI [R1] | Two customers were 54% of third-quarter revenue [D2] |
| **Who can take money out** | Depositors at any time; about 94% of deposits uninsured at year-end 2022 [F2] | About $13.3 billion of customer prepayments to refund, $6.5 billion of it a current liability [D1] | $1.9 billion customer liability: the contracts became cancellable [D2] |
| **Can lenders demand money early?** | Deposits were the main problem | On default, a supplier can stop lending and demand early repayment; that facility was undrawn at November 30 [D1] | Breached terms, a change of control and other events can trigger early repayment [D2, D5] |
| **Harm from higher rates** | Bond losses and customer withdrawals | November notes carried coupons of 7.00%–8.65% [D1] | Keeps borrowing to expand, so funding costs matter more |
| **Raising equity to fill the gap** | **Failed** and set off the run | Raised about $29.8 billion net from common stock in six months [D1] | Raised $3.0 billion in December, **successfully** [D3] |
| **Signals beforehand** | Moody's cut it by one notch only days before failure [F3] | CDS more than twice its level a year ago | CDS near distressed-debt levels; this is not a formal rating |

I found no verifiable SVB CDS quote from before the failure, so this report **cannot** say whether CDS gave a warning then.

### The closest match: customers' money can flow back

More than $40 billion left SVB on March 9 alone, and management expected another $100 billion the next day. [F2]

Oracle differs in both scale and speed. After actions it took in response to US regulatory requirements published in November, it will refund some customer prepayments: $6.5 billion is a current liability and $6.8 billion is non-current. [D1] **Not all of it is due now**, and Oracle does not name the customers. But it shows that prepayments are both a source of funding and money that may have to be returned.

### The second match: long commitments may outlive contracts

Oracle's unstarted leases run 15–19 years. CoreWeave's run 7–17 years and total $47.4 billion; Nebius's run up to 12 years and total $13.9 billion. [D1, D2, D4] If customers do not renew, machines sit idle or prices fall, the rent is still due.

**But public data cannot show how large the gap is, or that income "runs out" after a set number of years.** The companies do not match each lease to a customer contract. Rents are also undiscounted and cannot simply be added to borrowings.

GPUs add another layer: with oversupply, **rental income and collateral value can fall together**. Guarantees from large companies do not remove that risk; they move it to the guarantor. [F1]

### The biggest difference: no unconditional right to withdraw

When a bondholder sells, no cash leaves the company. Stress therefore usually travels through refinancing, loan terms, refunds and supplier conditions. **It can be slow or sudden**, but this is not a bank open every day for withdrawals.

## 4. Which is more dangerous?

### CoreWeave: more dependent on continued funding

- Debt principal was **$47.5 billion** at the end of September, and third-quarter net interest expense was **$846 million**. [D2]
- **On operating income alone the strain is severe; before depreciation and amortization, coverage is higher.** Operating income of $207 million was about a quarter of interest. Adding back roughly $1.9 billion of depreciation and amortization makes it about 2.5 times. [D2] But GPUs do wear out, and this is **not measured cash flow**: it leaves out working-capital changes, principal repayments and new machines.
- **$13.4 billion** of principal falls due in the rest of 2026 and 2027, mainly GPU-loan installments and equipment financing. The first conventional unsecured senior notes mature in 2030. [D2]
- Cash was $4.1 billion then. Of the $9.8 billion it calls liquidity, $5.7 billion is borrowing capacity, not cash, with draw conditions and use limits set by each facility. [D2]
- Over nine months, operating cash flow was $5.6 billion and capital spending $23.6 billion. [D2]

**The contrary evidence matters:** in December it signed a loan of up to $4.347 billion, drawn in stages, rated A-/Baa1/A(low) with an implied yield of about 7.4%. [D5] It is backed by a specific customer contract and assets, and the parent gives only a limited guarantee. Good contracts still attract cheaper money. On those project assets, the parent's unsecured creditors stand behind the project's lenders.

### Oracle: further from default, but much larger

- Borrowings were **$134.9 billion** at the end of November, against $34.7 billion of cash and marketable securities. Second-quarter operating income was **4.9 times** interest expense. [D1]
- The pressure comes from expansion: first-half operating cash flow was $29.5 billion, including $11.9 billion of customer prepayments. Capital spending was $59.3 billion. [D1]
- Oracle says its fiscal 2027–2030 investment is "fully funded", **excluding refinancing of existing debt**. That does not mean the cash is already in hand: the plan relies on about $110 billion of customer prepayments, customer-supplied hardware and supplier financing to defer cash spending. [D6]
- S&P rates it BBB-, one step above junk; Moody's Baa2 with a negative outlook; Fitch BBB with a stable outlook. [R1, R3]

**Falling to junk is not default**, but some funds could be forced to sell and new debt would cost more.

### Nebius: fewer signals does not mean safe

Cash was $7.4 billion at the end of September. Three customers were 70% of third-quarter revenue, and nine-month capital spending was $15.4 billion. [D4] Its debt is mostly convertible notes: when the share price is high they can turn into stock; when it is low they are debt to repay.

### OpenAI and SoftBank: the money upstream

- OpenAI is reported to expect about $45 billion of cash burn in 2026 and $40 billion in 2027. Its $20 billion round had closed only about $11 billion by mid-December. [O1, O2]
- It is also reported to have held more than $100 billion of cash at the end of September. [O3] How much is freely usable now, and when each contract must be paid, is **unknown**.
- In September 2025 CoreWeave announced total OpenAI contracts of **up to about** $22.4 billion. [O4] That is not its share of the remaining backlog today.
- SoftBank has borrowed heavily to invest in AI, and its own credit stress is rising. [C6]

Three things need separating: **customer concentration**, **the whole AI industry cooling together**, and **dependence on OpenAI's funding**. The third is most like the venture-capital circle behind SVB. But some CoreWeave loans are backed by investment-grade customers, so not all of its revenue is OpenAI risk.

## 5. Where would a true "SVB" be?

**This section is a hypothesis.** It would need all three: a lot of AI debt that is hard to sell; funding that can leave quickly; and too little liquidity.

| Possible place | What is known | Reading |
|---|---|---|
| **Banks** | The Fed puts exposure at the largest US bank holding companies near $1 trillion across big technology, data centers, related financing vehicles and **utilities**. Large banks' liquidity coverage ratio is about 120%, and uninsured deposits **as a share of assets** are well below 2022. But short-term wholesale funding has grown and some bonds still carry losses. [F1] | Aggregate data **do not show** an SVB-like institution but cannot rule out one bank; $1 trillion is not an expected loss |
| **Bond and loan funds with daily redemptions** | The Fed says some allow daily withdrawals while holding assets that may be hard to sell under stress. [F1] | The structure most open to withdrawals; AI share by fund is unknown |
| **Non-traded private credit funds** | One Blue Owl technology fund received redemption requests of about 40.7% in the first quarter and paid only up to its 5% cap. [B2] The Fed says requests have eased, but net flows are still negative. [F1] | Gated, so more like a slow leak. The example involves software loans and **does not prove losses on AI data-center loans** |
| **Life insurers** | Some hold riskier subordinated debt; sector-wide nontraditional liabilities exceed $580 billion. [F1] | That is not AI exposure, and not all of it can be withdrawn on demand; individual insurers are unknown |

**A crack already visible:** HSBC sold about $300 million of the Project Jupiter construction loan in the mid-80s, in cents on the dollar. Oracle had earlier sent the developer a force majeure notice, seeking to put off payments if the project were derailed, and the project has permit delays. [B1] The discount may therefore reflect **construction, permit, payment and resale** risks together. It is not a direct market forecast of an Oracle default. The debt also belongs to the project, not to Oracle as a company.

**Would the Fed step in?** With SVB, depositors and the banking system's liquidity were protected; SVB itself was closed. Oracle and CoreWeave have no depositors, so the same help cannot be assumed. This is inference, not a policy commitment. [The Fed also raised rates three more times after SVB](../fed_cycles/report_en).

**An older comparison is telecom in 2000–02.** The Fed's November report compares investment and borrowing by five large technology companies since 2020 with telecom since 1995. It also notes that the technology companies' much stronger cash flow kept their borrowing lower, at least until this year. [F1] "The ending may look more like the telecom bubble" is **my judgment, not a Fed forecast**.

## 6. What to watch next

| Watch | Now | What clearly worse looks like |
|---|---|---|
| **OpenAI funding and contracts** | Round not full; cash reportedly still large at end-September | Major contracts delayed, cut or renegotiated |
| **Customer refunds** | $13.3 billion due back at Oracle; $1.9 billion of related liabilities at CoreWeave | The amounts grow, or must be paid faster |
| **Oracle's free cash flow** | Company expects about -$5 billion in the second half of fiscal 2027 [D6] | Clearly worse, or another large raise |
| **Oracle's ratings** | S&P BBB- stable; Moody's negative | S&P expects leverage to stay above 4.5 times [R1] |
| **CoreWeave's funding** | Equity and debt both succeeded in December | Cannot borrow even against an investment-grade customer's contract, or needs loan terms waived |
| **Construction-loan prices** | Some between the mid-80s and low 90s [B3] | Discounts spread to finished projects with strong customers |
| **The holders** | Some funds limit redemptions; bank liquidity adequate overall | Deposits leave, or funds or insurers are forced to sell |

**The last one is most like SVB, but the earlier ones could also break suddenly.**

**What would show I am too worried?** Better OpenAI revenue and funding, Oracle's free cash flow turning positive as guided, CoreWeave relying less on new funding, and smaller discounts on construction loans.

**If you already invest in AI, answer three questions first:** How much technology is already in your index funds? Does your income also depend on the technology industry? Do you own large companies with cash flow, or companies that must keep raising money? This report does not suggest personal allocations.

---

## 7. Research draft (Step 1, frozen)

**Core conclusion:** Oracle and CoreWeave are the focus of AI credit risk, but the mechanism looks more like a funding-dependent investment cycle than an SVB-style deposit run.

**Supporting:**
1. The market clearly separates these two from other large technology companies → needs same-day CDS on one basis.
2. Long leases outlast contracted revenue → needs lease terms and backlog recognition from 10-Qs.
3. Corporate creditors cannot withdraw the same day as depositors can → needs debt terms, maturity tables and covenants.

**Opposing:**
1. Market fear can itself shut the funding window, with an effect close to a run → needs evidence of failed financings, covenant breaches or tighter supplier terms.
2. CDS may overstate risk because it is also a hedging tool → needs volumes, buyer identity and a comparison with bond spreads.

**Unknown:** cancellation terms in OpenAI's contracts; exposure at each bank and insurer; a continuous, publicly verifiable CDS series for CoreWeave; Nebius CDS.

## 8. Strict review (Step 2; the draft is not rewritten)

1. **Facts that need verification:** CDS figures come through media; OpenAI figures come from reports citing people familiar with the matter; S&P's "about half" comes second-hand.
2. **Logical leaps:** treating a CDS conversion as default odds; treating exposure as loss; treating the timing of all backlog as the length of every AI contract.
3. **Missing counterexamples:** loans backed by investment-grade customer contracts are still oversubscribed; older GPUs may be re-leased; big technology companies may absorb losses.
4. **Primary sources most needed:** original rating reports, OpenAI contracts, the terms of each CoreWeave loan, and insurers' detailed holdings.
5. **Speculation at most:** "the next SVB would be a holder"; "there would be no rescue"; stress would follow the order in section 6.

## 9. Independent review and response

`gpt-6-astra` read both full drafts and checked them against the original filings. Its first verdict was **not safe to publish as written**, with B01, B04 and B05 blocking. After checking, the author judged **all 15 findings correct**. After rereading the full corrected reports, the same reviewer confirmed that **all blocking issues were resolved and the report is safe to publish as educational risk analysis with disclosed limits**. It also suggested 6 non-blocking wording fixes, all made.

| ID | Problem | Action |
|---|---|---|
| B01 | Omitted $13.3 billion of refunds at Oracle and a $1.9 billion customer-liability reclassification at CoreWeave (payment timing not disclosed) | **Blocking.** Checked in the filings; added to sections 1, 3 and 6 |
| B02 | CDS dates and "record close" were inaccurate | Now "a record then"; intraday figures and date conflict marked; stated that it is not a continuous series |
| B03 | CoreWeave's December loan was oversimplified | Now shows maximum size, implied yield and limited guarantee; borrowing capacity separated from cash |
| B04 | Used total backlog timing to prove a "maturity mismatch" and a gap "after five years" | **Blocking.** Withdrawn; now "may outlive contracts, size of the gap unknown" |
| B05 | "No run button" was too absolute | **Blocking.** Withdrawn; added early repayment, refunds and supplier cut-offs, and withdrew "only number 6" |
| B06 | Used only operating income to judge interest cover | Added about 2.5 times after adding back depreciation, with limits |
| B07 | "Fully funded" and cash-flow terms were unclear | Stated reliance on about $110 billion of arrangements; specified free cash flow and fiscal year |
| B08 | Probability formula and assumptions missing | Added both; stated that a CDS level is not a rating |
| B09 | Project Jupiter context omitted | Added the force majeure notice, permit delays and whose debt it is |
| B10 | Reassuring bank data lacked scope | Specified US holding companies and share of assets; added short-term funding and bond losses |
| B11 | Funds with daily redemptions omitted | Added a row; stated that Blue Owl does not prove AI-loan losses |
| B12 | GPU price falls and SoftBank omitted | Both added |
| B13 | OpenAI sourcing weak and conclusion too reassuring | Replaced with Fortune, PYMNTS and CoreWeave's release; withdrew "not about to run dry" |
| B14 | Telecom comparison sounded like the Fed's conclusion | Stated what the Fed compares; the ending is marked as the author's view |
| B15 | "Most fragile" and "same source of money" went beyond the evidence | Narrowed; separated three kinds of dependence; section 5 marked as a hypothesis |

**Corrections to the frozen draft (section 7, text unchanged):** supporting point 2, "long leases outlast contracted revenue", is only **possible**, with no contract-by-contract evidence. Supporting point 3 ignored loan-term triggers and customer refunds.

**Still unknown:** which lease matches which contract; OpenAI's actual cash and payment schedule; AI exposure at each bank, fund and insurer; the full rating reports; and CDS vendors' original histories.

## 10. Sources

"Second-hand" means the original data terminal or paywalled report was not read.

| ID | Source | Use and grade |
|---|---|---|
| C1 | [Moneycontrol, 12-21 data](https://www.moneycontrol.com/news/business/markets/coreweave-cds-spread-narrows-147-bps-in-a-week-to-1-147-bps-oracle-nvidia-credit-concerns-ease-further-14109235.html); [12-22 data](https://www.moneycontrol.com/news/business/markets/coreweave-debt-protection-costs-ease-for-fifth-day-nvidia-cds-spread-widens-after-s-p-rating-downgrade-14110015.html) | Bloomberg CDS; second-hand |
| C2 | [The Capex Report: DTCC trade medians](https://www.thecapex.report/credit) | Compiled public trade data; too few usable CoreWeave trades |
| C3 | [American Compute, 2026-12-19](https://www.amcompute.com/insights/coreweave-and-oracle-cds) | Historical points compiled from Bloomberg and other reports; second-hand |
| C4 | [Reuters, 2026-12-04 (via WHBL)](https://whbl.com/2026/12/04/oracles-five-year-cds-widens-to-new-peak-bond-yield-hits-record-high/) | Markit record level; news agency |
| C5 | [Gann Gazette, 2026-12-07](https://ganngazette.com/research/oracle-cds-spread) | ICE difference, bank hedging; second-hand |
| C6 | [Bloomberg, 2026-12-06 (via Yahoo)](https://finance.yahoo.com/technology/ai/articles/softbank-credit-risk-hits-highest-015016377.html) | SoftBank CDS and borrowing; news agency |
| D1 | [Oracle 10-Q, 2026-11-30](https://www.sec.gov/Archives/edgar/data/1341439/000119312526497485/orcl-20261130.htm) | Debt, leases, backlog, cash flow; primary |
| D2 | [CoreWeave 10-Q, 2026-09-30](https://www.sec.gov/Archives/edgar/data/1769628/000176962826000465/crwv-20260930.htm) | Debt, maturities, customer concentration; primary |
| D3 | [CoreWeave 8-K, 2026-12-09](https://www.sec.gov/Archives/edgar/data/1769628/000176962826000490/crwv-20261207.htm) | $3.0 billion equity raise; primary |
| D4 | [Nebius 6-K, 2026-11-12](https://www.sec.gov/Archives/edgar/data/1513845/000110465926126238/nbis-20261112x6k.htm) | Cash, customers, leases, backlog; primary, exhibits 99.1 and 99.2 |
| D5 | [CoreWeave 8-K, 2026-12-14](https://www.sec.gov/Archives/edgar/data/1769628/000176962826000496/crwv-20261211.htm) | $4.3 billion loan and its ratings; primary |
| D6 | [Oracle earnings release, 2026-12-14](https://www.sec.gov/Archives/edgar/data/1341439/000119312526495937/orcl-ex99_1.htm) | Guidance and company statements; primary |
| F1 | [Fed Financial Stability Report, 2026-11-13](https://www.federalreserve.gov/publications/files/financial-stability-report-20261113.pdf) | Box 2.2, pages 23–25; bank, fund and insurer liquidity; primary |
| F2 | [Fed review of SVB](https://www.federalreserve.gov/publications/2023-April-SVB-Key-Takeaways.htm); [Evolution chapter](https://www.federalreserve.gov/publications/2023-April-SVB-Evolution-of-Silicon-Valley-Bank.htm) | The run and uninsured deposits; primary |
| F3 | [CNBC/Reuters, 2023-03-11](https://www.cnbc.com/2023/03/11/silicon-valley-banks-demise-began-with-downgrade-threat.html) | SVB's downgrade and failed share sale; media |
| R1 | [Hidden Alpha, 2026-12-12](https://hiddenalpha.blog/2026/12/12/one-notch-three-thresholds-what-oracles-q2-must-show-sp-moodys-and-fitch/) | Three ratings, triggers, OpenAI share; second-hand |
| R2 | [S&P: Nvidia downgrade, 2026-12-22](https://www.spglobal.com/ratings/en/regulatory/article/-/view/sourceId/101725021?type=content) | Reasons for the downgrade; primary, summary only |
| R3 | [The Edge, 2026-11-02](https://edgeconsultancykw.com/oracle-10bn-notes-rated-fitch-bbb-moodys-baa2-sp-bbb-minus/) | Moody's and Fitch affirmations; second-hand |
| B1 | [Bloomberg, 2026-11-17 (via The Star)](https://www.thestar.com.my/business/business-news/2026/11/17/hsbc-sold-us300mil-troubled-data-centre-loan-at-discount) | HSBC loan sale and Project Jupiter background; news agency |
| B2 | [StockTi, 2026-04-02](https://stockti.com/blue-owl-limits-redemptions-at-key-credit-funds-amid-surge-in-withdrawal-requests) | Blue Owl redemptions; second-hand, summary only |
| B3 | [MLQ, 2026-12-03](https://mlq.ai/news/banks-sell-ai-data-center-loans-at-discounts-as-24b-singapore-deal-slips/) | Other loan prices reported by the FT and Bloomberg; second-hand |
| O1 | [CNA/Reuters, 2026-12-02](https://www.channelnewsasia.com/business/openai-expects-cash-burn-surge-45-billion-in-2026-information-reports-6597241) | OpenAI cash-burn projection; relays The Information |
| O2 | [Fortune, 2026-12-16](https://fortune.com/2026/12/16/openai-struggles-to-close-funding-round-investors-anthropic-ipo/) | Funding progress, from one investor; media |
| O3 | [PYMNTS, 2026-12-01](https://www.pymnts.com/news/artificial-intelligence/2026/openai-raises-2026-cash-burn-projection-80percent-45-billion-dollars/) | End-September cash; relays The Information |
| O4 | [CoreWeave release, 2025-09-25](https://investors.coreweave.com/news/news-details/2025/CoreWeave-Expands-Agreement-with-OpenAI-by-up-to-6-5B/default.aspx) | Maximum contract total; primary |
