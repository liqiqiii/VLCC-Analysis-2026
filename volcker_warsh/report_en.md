---
layout: default
title: Did the Latin American Debt Crisis End Volcker's High Rates? — And What Would Make Warsh Slow Down? (Sep 17, 2026)
---

# Did the Latin Debt Crisis End Volcker's High Rates?
## And by analogy — what would actually make Warsh slow down?
### September 17, 2026 — Macro / Policy-Regime Analysis

> **The user's ask:** *"If the Russia-Ukraine war is the 1st oil crisis, the US-Iran war is the 2nd oil crisis, and Warsh's hike is the 1979 Volcker moment — then was it the Latin American debt crisis that ended Volcker's high-rate policy? Under that analogy, what would make Warsh slow down?"*

> **TL;DR — the premise is wrong in a way that changes the answer.**
> - **No. The Latin debt crisis did NOT end Volcker's tightening.** The Fed had **already cut twice before Mexico**: the Board voted cut #1 on **July 19, 1982** (effective Jul 20) and cut #2 on **July 30** — **24 and 13 days before** Finance Minister Silva Herzog's **August 12, 1982** call. The effective fed funds rate had already fallen **−1.56pp in July (14.15% → 12.59%) before Mexico said a word.**
> - **Three facts kill the thesis outright.** (1) Two of the seven 1982 cuts pre-date Mexico. (2) On **September 13, 1982 — at the height of the crisis — the Board REFUSED a further cut.** (3) The Fed then **re-tightened +3.13pp** (8.51% Feb-1983 → **11.64% Aug-1984**) *while the debt crisis was getting worse* — Continental Illinois failed in May 1984. At the **Brady Plan (Mar-1989)**, when the debt was finally reduced, fed funds was **9.85% — higher than the 1983 trough.** Rates bottomed **~6.5 years before** the crisis was resolved.
> - **What actually ended it: disinflation had been delivered and paid for.** CPI fell from **14.8% (Mar-1980) to 6.6% at the pivot to 3.8% by Dec-1982**, bought with the deepest post-war recession (**unemployment 10.8%**). The Fed's own history says it plainly: *"By October 1982, inflation had fallen to 5 percent… The Fed allowed the federal funds rate to fall back to 9 percent."* **Goodfriend & King's definitive account of the disinflation does not mention Mexico once.**
> - **What Mexico DID do:** it was an **accelerant and a lock-in**, not a trigger — and the Fed answered it with **liquidity tools, not rate cuts** (a $325m Fed swap inside a **$1.85bn BIS facility**, plus regulatory forbearance). **In private the FOMC admitted the fragility motive** — Vice Chairman Solomon, Aug 24, 1982: *"our putting monetary policy on the back burner because of our concern about fragility. And even though we are doing that, in a certain sense we are not."*
> - **The modern control experiment confirms it: SVB failed Mar 10, 2023 — and the Fed HIKED 25bp on Mar 22 while launching the BTFP.** EFFR went **4.57% → 5.12% (+0.55pp) straight through the banking crisis.** A financial accident gets a liquidity tool, not a pivot.
> - **So for Warsh, the debt-crisis channel is the WRONG tripwire.** The real preconditions are measurable, and **almost none are met**. At Volcker's pivot the **real policy rate was +6.0pp**; after the Sep-16-2026 hike Warsh's is **+0.5pp (headline) / +1.4pp (core)** *(corrected 19 Nov 2026 — see 🔴 banner)*. Unemployment was **9.8%** then, **4.1%** now. **Warsh is at the 1979 starting line, not the 1982 finish line — there is nothing yet to "un-do."**
> - **The single most likely thing that slows Warsh is not a debt crisis — it's Hormuz reopening.** Today's inflation impulse *is* the war: Brent **~$104–108**, Hormuz throughput **~2 mb/d vs 18–20 normal**, headline CPI **3.35%** vs core **2.45%**. **The whole gap between headline and core is the oil shock.** Remove it and the case for further hikes largely dissolves — *without any recession or default.*
> - **⚠️ Cross-report link (matters for positioning):** that same event is the **VLCC super-spike**. [TD3C at ~$1.035M/day](../vlcc_cycles/report_en) and Brent at $107 are **one event, two trades.** A Hormuz normalisation that stops Warsh **also collapses the tanker rate.** Do not own "Fed pivot" and "tanker spike" as if they were independent bets — **they are the same bet, in opposite directions.**
> - **The 1980 false dawn is the reason Warsh will be slow.** Volcker cut **−8.58pp in three months** (17.61% Apr-1980 → 9.03% Jul-1980) at a **−4.12pp real rate**, and was forced to **re-hike +9.87pp**. A chairman appointed explicitly for inflation credibility fears that precedent above all else.
> - **Education/analysis, NOT investment advice.**

---

> **🔴 CORRECTION (19 Nov 2026) — CPI figures were wrong; the conclusion is unchanged.** The Oct-2025 CPI was never published (federal shutdown). `run_volcker_warsh.py` dropped that missing month and then took a row-based `pct_change(12)`, so **every month from Nov-2025 to Oct-2026 was compared with 13 months earlier, not 12.** Aug-2026 headline/core CPI was **3.35% / 2.45%**, not 3.71% / 2.76%. That is the "press figure" F1 had discarded — it was correct. Knock-on corrections, made in place below: real policy rate **+0.52pp / +1.43pp** (was +0.16 / +1.11); gap to Volcker's pivot condition **5.5pp** (was 5.9); headline−core gap **0.90pp** (was 0.95); and §10.2's "restrictive" level becomes **4.375–4.625%, ~2–3 more hikes** (was 4.75–5.00%, ~4). The script now uses date-aligned YoY and pins the observation dates of the 17-Sep snapshot (daily series to 15 Sep, monthly to 31 Aug 2026). Historical data vintages are not frozen, so later revisions can still move figures slightly. Found while writing the [gold × Fed review](../gold_fed/report_en).

---

## ⚠️ Protocol & data-hygiene notice

Applies the repo's **Two-Step Research Protocol**: §2 is the Step-1 draft (core conclusion + 3 supporting / 2 opposing points as *claim → evidence needed*); §3 is the Step-2 strict peer review, which **is not a rewrite** and which **attacks §2, including my own verdict**. §4 onward is the evidence.

**Rule 4 flags — read these before quoting any number:**

| # | Flag |
|---|---|
| **F1** | **CPI conflict — 🔴 RESOLVED AGAINST ME (19 Nov 2026).** The draft used **3.71% / 2.76%** "from FRED" and discarded a press figure of **3.35% / 2.45%**. **The press figure was right.** My script dropped the never-published Oct-2025 print and then took a row-based 12-period change, so every month after Oct-2025 was compared with **13** months earlier. Correct Aug-2026 YoY: headline **3.35% (SA) / 3.40% (NSA)**, core **2.45% / 2.45%**. Real policy rate **+0.52pp / +1.43pp**, versus **+6.0pp** required in 1982 — the conclusion stands; the numbers below are corrected. |
| **F2** | **Policy-rate convention.** FRED's monthly EFFR (3.63%, Aug-2026) **pre-dates** the Sep-16-2026 hike. For "today" I use the **target-range midpoint 3.875%**. Stated wherever used. |
| **F3** | **Credit-spread history is truncated.** This environment's FRED mirror returns `BAMLH0A0HYM2` and `BAMLEMCBPIOAS` starting only **2023-09**. Percentiles are **within that ~3-year window**, not a full history. Levels are reliable; percentiles are not comparable to 1998/2008. |
| **F4** | **Secondary-sourced dates.** Drysdale (May 17, 1982), Penn Square (Jul 5, 1982), Lombard-Wall (Aug 12, 1982), the Dow low (776.92, Aug 12, 1982), Baker Plan (Oct 8, 1985) and Brady Plan (Mar 10, 1989) rest on **secondary sources**; the *months* and consequences are FDIC/Fed-verified, the *exact days* are not. All discount-rate vote dates ARE primary (Board of Governors 1982 Annual Report). |
| **F5** | **Not verified: memoirs.** No passage from Volcker's *Keeping At It*, Silber's biography, or Meltzer Vol. 2 was obtained. **Nothing is quoted from them.** One web summary of Silber contained a factual error (dating Mexico's notification to July 1982) and was discarded entirely. |
| **F6** | **The 2026 macro/geopolitical facts are web-sourced point-in-time** (Warsh hike, Brent, Hormuz throughput, EM refinancing cliff) and are labelled as such. The **1979–89 record and all FRED series are reproducible** via `run_volcker_warsh.py`. |
| **F7** | **The scenario probabilities in §10 are my subjective judgement, not data.** The structure (trigger → threshold → today's reading) is the durable contribution; the weights are opinion and are meant to be replaced with yours. |

---

## §1 — Method

The question is a **cyclical-regime** question, so the repo's **CRule 1 two-cycle backtrack** applies, with the tightening *regime* as the cycle:

- **Reference cycle:** Volcker, Oct-1979 → the 1982 pivot → the 1983-84 re-tightening.
- **Control cycle:** Powell, Mar-2022 → the 2023 SVB shock (a clean natural experiment on "does a financial accident stop a hiking cycle?").
- **Current cycle:** Warsh, Sep-2026 →  ?

The method is deliberately **inverted** relative to how the question was asked. Rather than ask *"was it the debt crisis?"* and hunt for confirming evidence, I:

1. **Establish the dated sequence first** (§4) — because a cause cannot postdate its effect;
2. **Look for disconfirming evidence** (§5) — what did the Fed do when the crisis was *worst*?
3. **Only then** assign causes, and separate **documented fact** from **mainstream interpretation** from **speculation**;
4. **Convert the true causes into measurable tripwires** (§8) and read today's values off the same instruments.

---

## §2 — Step 1: Concise Research Draft

### Core conclusion

**The Latin American debt crisis did not end Volcker's high-rate policy; disinflation did, and the debt crisis merely accelerated an easing already under way and then constrained the Fed from reversing it. By analogy, Warsh will not be slowed by an emerging-market or credit blow-up per se — he will be slowed when the inflation impulse itself fades, which today means primarily when the Hormuz oil shock passes, or when the labour market cracks. Warsh is at the 1979 starting line, not the 1982 finish line: his real policy rate is only +0.5pp headline / +1.4pp core *(corrected 19 Nov 2026 from "~0%")*, so there is nothing yet to un-do.**

### Supporting point 1

**Claim → the Fed's easing chronologically PRE-DATES the Mexican default, so the default cannot be its cause.**
*Evidence needed:* the exact Board vote dates of every 1982 discount-rate change, from a primary Fed source; and the month-by-month effective fed funds rate for 1982. **Obtained — see §4.** Cut #1 voted **Jul 19**, cut #2 voted **Jul 30**, Mexico **Aug 12**. EFFR fell **−1.56pp in July, pre-Mexico.**

### Supporting point 2

**Claim → the Fed behaved *counter* to the debt-crisis thesis at the moments when the thesis predicts maximum easing.**
*Evidence needed:* Fed actions during the crisis peak, and during 1983–84 when the crisis spread. **Obtained — see §5.** The Board **refused** a cut on **Sep 13, 1982**, and **re-tightened +3.13pp into 1984**, when Brazil was being rescued and Continental Illinois failed.

### Supporting point 3

**Claim → the Fed's own stated reasons, and the academic consensus, attribute the pivot to delivered disinflation plus recession — not to foreign debt.**
*Evidence needed:* the stated rationale attached to each discount-rate vote; the Fed's official history; the leading academic account. **Obtained — see §4.3 and §6.** Every 1982 vote cites *market rates* and *restrained money and credit growth*. Goodfriend & King (NBER WP 11562) attribute the October 1982 shift to inflation at ~5% and **do not mention Mexico at all**.

### Opposing point 1 (against my own conclusion)

**Claim → the FOMC privately WAS easing for financial-fragility reasons, so the distinction between "disinflation" and "crisis" is partly artificial.**
*Evidence needed:* FOMC transcripts around the pivot. **Obtained, and it genuinely damages the clean version of my thesis — see §7.** Solomon (Aug 24, 1982): *"our putting monetary policy on the back burner because of our concern about fragility."* Volcker (Sep 24): *"the weaknesses in the financial system remain very evident both internationally and domestically."* Volcker personally instructed that the October directive mention *"the problems of foreign lending in particular… just to indicate that we are someplace in the real world."*

### Opposing point 2 (against my own conclusion)

**Claim → Mexico was a live Fed agenda item BEFORE August 12, so "pre-dates the default" may be measuring the wrong date.**
*Evidence needed:* FOMC discussion of Mexico before August. **Obtained, and it is a real weakness — see §7.** At the **Jun 30–Jul 1, 1982** FOMC, Volcker briefed the Committee on Mexico (*"it's all symptomatic of the international financial markets closing up pretty tightly on Mexico now"*), and the Fed had an existing **$700m swap** with Banco de México. The *stress* was visible ~6 weeks before the *announcement*. My timing argument refutes "**the August 12 default** caused the pivot"; it does **not** fully refute "**international fragility** contributed to it."

### Explicitly marked **unknown**

- Whether Warsh has a private financial-stability threshold — **unknown**; no transcript exists (2026 transcripts are released with a 5-year lag).
- Whether the Hormuz disruption persists — **unknown and unforecastable**; institutional Brent year-end forecasts span **$85 (Goldman) to $140+ (Rystad)**, which is an admission that nobody knows.
- Whether a modern "M1 distortion" equivalent exists to give Warsh technical cover — **unknown; none identified.**

---

## §3 — Step 2: Strict Peer Review (of §2, not a rewrite)

### 1. Facts that need verification

- **"Cut #1 voted July 19, 1982."** Verified against the **Board of Governors 69th Annual Report (1982), "Board Policy Actions — Discount Rates"**, which states the Board approved **seven** reductions in 1982, all of ½ point, from 12% in mid-July to 8½% at year-end. This is primary. ✔
- **"Mexico, August 12, 1982."** Verified: FDIC, *History of the Eighties*, Vol. I, ch. 5, p. 191 — Mexico's finance minister informed the Fed Chairman, the Treasury Secretary and the IMF MD that Mexico could not meet its **August 16** obligation on ~**$80bn** of debt. Federal Reserve History concurs. ✔
- **Bank exposure figures are NOT interchangeable and the draft must not blur them.** Four different authoritative numbers exist: **176%** of capital (nine money-center banks, **Latin America**, Sachs 1988 via Federal Reserve History); **~290%** (same banks, **all LDC**); **147%** of capital and reserves (eight largest banks, **Mexico+Brazil+Venezuela+Argentina only**, FDIC/FFIEC Dec-1982); **217%** (LDC loans / capital+reserves, average money-center bank, year-end 1982, FDIC table 5.1a). **Any use must state the numerator.**
- **Still unverified (F4/F5):** the exact days for Drysdale, Penn Square, Lombard-Wall, the Dow low, Baker and Brady. And **no memoir text was obtained** — the draft correctly quotes none.
- ~~**The 2026 CPI number is contested (F1)**~~ *(Resolved 19 Nov 2026: the conflict was my 13-month comparison bug; the press figure of 3.35% was correct. See the 🔴 banner.)*

### 2. Logical leaps / equivocation (concept substitution)

- **The draft's biggest vulnerability is substituting "the August 12 default" for "the Latin American debt crisis."** These are different objects. The *default* is a dated event; the *crisis* is a process that was visible to the FOMC by **June 30, 1982** and arguably from 1981. The chronology refutes the first, not the second. **§2's own Opposing Point 2 concedes this, which is correct, but the Core Conclusion is still phrased more strongly than the evidence supports.** The defensible claim is: *the Latin debt crisis was neither necessary nor sufficient for the 1982 pivot* — supported by §5 — rather than *"it played no causal role."*
- **"Disinflation did it" is itself a substitution.** Disinflation is not an action; the FOMC's *belief* that disinflation was durable is. The operative variable is **credibility**, which is unobservable. The draft should not present "inflation fell to 5%" as a mechanism without noting it works only via expectations.
- **The Volcker↔Warsh mapping equivocates on "Volcker moment."** Volcker's October 1979 act was a **regime change** — abandoning a fed-funds target for nonborrowed-reserve targeting, deliberately surrendering control of the rate. **Warsh has raised rates 25bp and kept the existing framework.** Calling it "the Volcker moment" imports connotations the policy does not carry. The draft uses the user's framing without auditing it. **§4.1 must do so.**
- **The oil-crisis mapping is also loose.** 1973 was an *embargo* (politically withheld supply); 1979 was a *revolution* (lost production); 2026 is a *chokepoint blockade* (transit denial, with production intact). The third is the most reversible of the three — which cuts directly against a "this is the 1970s again" reading.

### 3. Missing counterexamples / competing explanations

- **The strongest competing explanation is under-weighted: the domestic financial accidents.** Drysdale (May) and **Penn Square (July 5)** precede the July pivot far more tightly than Mexico does. At the **July 15 conference call** Volcker said the Desk had been *"more alert… to keep a little ahead of the market"* and noted *"an undertone of nervousness."* If the draft says fragility mattered, **the fragility that mattered in July was American, not Mexican.** This is *more* damaging to the "Mexico did it" thesis, not less — but the draft under-uses it.
- **A missing counterexample the draft should have supplied: 1980.** Volcker *did* pivot for non-inflation reasons once (the credit-control recession) and it failed. That is the best available evidence on what a Fed chair does under pressure — and it argues Warsh eases *late*. **Added as §6.**
- **A missing modern control: March 2023.** The draft asserts "financial accident ≠ pivot" from 1982 alone, n=1. **SVB gives a second observation, and it agrees.** **Added as §5.3.**
- **Competing explanation not addressed: political pressure.** 2026 has open presidential pressure for cuts. In 1982 the evidence for political capitulation is weak, but the draft dismisses the modern analogue too quickly. It should be listed as a live channel with **low confidence**, since Fed independence is exactly what is being tested.
- **Missing: the fiscal/debt-service channel.** In 1982 US federal debt was ~30% of GDP; today it is far higher, so the *government's own* interest burden is a pressure on policy that had no 1982 analogue. **Not quantified here — flagged as a gap.**

### 4. The most important primary sources to add

1. **Board of Governors, 69th Annual Report (1982), "Board Policy Actions — Discount Rates"** — the only definitive source for every 1982 vote date, including the **September 13 disapproval**. *(Added — §4.3.)*
2. **FOMC transcripts: 6/30–7/1/82, 7/15/82 (call), 8/24/82, 9/24/82 (call), 10/5/82, 12/20–21/82** — the private record, which contradicts the public record. *(Added — §7.)*
3. **Federal Reserve Bulletin, Nov 1982, pp. 691–92 — Volcker, "Remarks on Monetary Policy," Business Council, Oct 9, 1982** — the verbatim M1-de-emphasis rationale. *(Added — §4.4.)*
4. **Federal Reserve Bulletin, Dec 1982, pp. 761–66 — Record of Policy Actions, Oct 5, 1982**, containing the only published reference to *"the financing difficulties of Mexico."* *(Added — §7.)*
5. **FDIC, *History of the Eighties*, Vol. I, chs. 5 and 7** — LDC exposure ratios and Continental Illinois. *(Added — §4.5, §5.)*
6. **Goodfriend & King, "The Incredible Volcker Disinflation," NBER WP 11562 (2005)** — the academic benchmark, notable for **zero mentions of Mexico**. *(Added — §6.)*

### 5. Which sentences are at most speculation, not fact

| Statement in §2 | Correct status |
|---|---|
| "Cut #1 voted Jul 19; Mexico Aug 12; EFFR −1.56pp in July" | **Documented fact** (Board Annual Report; FRED) |
| "The Board refused a cut on Sep 13, 1982" | **Documented fact** (Board Annual Report) |
| "The Fed re-tightened +3.13pp into 1984" | **Documented fact** (FRED) |
| "Disinflation, not the debt crisis, ended the tightening" | **Mainstream historical interpretation**, strongly supported — but an interpretation |
| "The debt crisis was an accelerant and a lock-in" | **Interpretation**, supported by transcripts |
| "Warsh will be slowed by the oil shock fading rather than by a debt crisis" | **Speculation.** A structured, evidence-anchored inference — but a forecast about a named individual with no public reaction function. **Cannot be called fact.** |
| "Warsh is at the 1979 starting line" | **Measurement + interpretation.** The real-rate measurement is fact; the "starting line" framing is interpretation, and it assumes his target is a Volcker-like real rate — which is **not established**. |
| All of §10's probabilities | **Subjective judgement (F7).** Not data. |

> **Reviewer's bottom line:** the chronological and behavioural evidence against "the Latin debt crisis ended the tightening" is **strong and survives scrutiny** — §5 in particular is close to decisive. The **weak point is the forward inference**, which is speculation dressed in historical clothing and must be labelled as such throughout. **The draft's Core Conclusion should be narrowed** from "the debt crisis played no causal role" to "**the debt crisis was neither necessary nor sufficient**," and the **Volcker-moment mapping must be audited before it is used** (§4.1).

---

## §4 — The analogy, audited; and the dated sequence

### §4.1 Does the user's mapping hold? A three-part audit

| Element of the analogy | Verdict | Evidence |
|---|---|---|
| **Russia-Ukraine ≈ 1st oil crisis (1973)** | **Partly.** Both are politically-driven supply disruptions with a re-routing outcome. But 1973 was a *deliberate embargo* against specific countries; 2022 was *sanctions-driven re-routing* in which barrels largely kept flowing to different buyers. **Global supply loss in 2022 was far smaller.** | Crude kept flowing to India/China; the tanker market lengthened ton-miles rather than losing cargo |
| **US-Iran ≈ 2nd oil crisis (1979)** | **Closest of the three, and getting closer.** 1979 = lost Iranian production; 2026 = a **chokepoint blockade**. The IEA calls it *"the largest supply shock in the history of the oil market,"* with ~**3.5 mb/d** of losses since March and **Hormuz throughput ~2 mb/d vs 18–20 normal**. | Brent **~$104–108** (Sep 14-16, 2026) |
| **Warsh ≈ Volcker moment (Oct 1979)** | **Rhetorically yes; substantively NOT YET.** Volcker changed the **operating regime** (nonborrowed-reserve targeting, surrendering rate control), which let the funds rate run to **22.36%**. Warsh has delivered **one 25bp hike to 3.75–4.00%** inside the existing framework — a **+0.5pp real rate**. | §8 |

**The audit's most important finding:** the first two mappings are about **supply shocks**, and they broadly hold. The third is about a **policy regime**, and it does not — yet. **That asymmetry is the answer to the question.** The oil-shock side of the analogy is real, which is why inflation is a live problem; the Volcker side is aspirational, which is why **the "what ends it" question is premature by construction.** You cannot ask what ends a Volcker regime that has not begun.

**One critical disanalogy on inflation itself.** Volcker inherited **a decade of unanchored expectations** — CPI was already **11% in June 1979** *before* the second oil shock landed. Warsh inherits **core CPI of 2.45%**. The same barrel price produces far less second-round inflation when expectations are anchored. **Concretely: today's entire headline-core gap (3.35% − 2.45% = 0.90pp) is the energy shock.** That is why Warsh needs 4%, not 19%.
### §4.2 The dated sequence — the direct answer

Every date below is sourced. **Bold = primary Fed document.**

| Date | Event | Fed funds | Source |
|---|---|---|---|
| Oct 6, 1979 | Volcker's "Saturday Night Special" — switch to nonborrowed-reserve targeting | 13.8% | Fed History |
| Mar 1980 | **CPI peaks: 14.59% (SA) / 14.76% (NSA)** | 17.19% | FRED |
| Apr→Jul 1980 | **THE FALSE DAWN — EFFR collapses 17.61% → 9.03% (−8.58pp) at a −4.12pp real rate** | — | FRED |
| Dec 1980 | Forced re-tightening: **18.90%** (+9.87pp from the July low) | 18.90% | FRED |
| **Jun 1981** | **Monthly EFFR peak 19.10%**; daily peak **22.36% on Jul 22, 1981** | 19.10% | FRED |
| Jul 1981 | NBER recession begins | 19.04% | NBER |
| **Jun 21, 1982** | **Board DISAPPROVES a cut** — "a lower discount rate would not be appropriate" | 14.15% | **1982 Annual Report** |
| **Jun 30–Jul 1, 1982** | **FOMC: Volcker briefs on Mexico** — *"symptomatic of the international financial markets closing up pretty tightly on Mexico now"* | — | **FOMC transcript** |
| Jul 5, 1982 | **Penn Square Bank fails** — largest FDIC payoff to that date; Continental Illinois held ~$1bn of participations | — | FDIC ch. 7 |
| **Jul 15, 1982** | FOMC call — Volcker: *"we were more alert to do so than we might otherwise have been — to keep a little ahead of the market"* | — | **FOMC transcript** |
| **🟢 Jul 19, 1982** | **CUT #1 VOTED: 12% → 11.5%, effective Jul 20** | 12.59% (Jul avg) | **1982 Annual Report** |
| **🟢 Jul 30, 1982** | **CUT #2 VOTED: 11.5% → 11%, effective Aug 2** | — | **1982 Annual Report** |
| **🔴 Aug 12, 1982** | **MEXICO — Silva Herzog informs the Fed Chairman, Treasury Secretary and IMF MD that Mexico cannot meet its Aug 16 obligation on ~$80bn** | 10.12% (Aug avg) | FDIC ch. 5, p. 191 |
| Aug 12, 1982 | Lombard-Wall files Ch. 11; **Dow closing low 776.92** *(both secondary — F4)* | — | secondary |
| **Aug 13, 1982** | CUT #3 voted: 11% → 10.5% (one day after Mexico) | — | **1982 Annual Report** |
| **Aug 26, 1982** | CUT #4 voted: 10.5% → 10% | — | **1982 Annual Report** |
| Aug 30, 1982 | **Fed/Treasury announce the $1.85bn BIS-aegis facility for Banco de México (Fed $325m swap; Treasury $600m)** — *the response to Mexico was LIQUIDITY, not a rate cut* | — | **FRB Bulletin Sep 1982** |
| **🔴 Sep 13, 1982** | **BOARD DISAPPROVES A FURTHER CUT — at the height of the crisis** | 10.31% | **1982 Annual Report** |
| **Oct 5, 1982** | FOMC votes to set **no M1 objective** | 9.71% | **FRB Bulletin Dec 1982** |
| **Oct 9, 1982** | Volcker announces M1 de-emphasis publicly (Business Council, Hot Springs VA) | — | **FRB Bulletin Nov 1982** |
| Oct 8 / Nov 19 / Dec 13, 1982 | Cuts #5, #6, #7 → **8.5%** | 8.95% (Dec) | **1982 Annual Report** |
| Nov 1982 | **Unemployment peaks at 10.8%**; NBER trough | 9.20% | FRED / NBER |
| **Feb 1983** | **EFFR cycle trough: 8.51%** | 8.51% | FRED |

**The answer, in one line:** **two of the seven 1982 cuts were voted before Mexico** — 24 and 13 days before — and the effective fed funds rate had already fallen **−1.56pp in July**, versus **−3.64pp** across the remaining five months. **The easing started first; Mexico then roughly doubled its pace.**

### §4.3 What the Fed said its reasons were — all seven votes

From the **Board of Governors 69th Annual Report (1982)**. Note what is *absent*.

| # | Voted | Effective | Change | **Stated reason** |
|---|---|---|---|---|
| 1 | Jul 19 | Jul 20 | 12 → 11.5 | *"in the context of recent declines in short-term market rates and the relatively restrained growth of money and credit in recent months"* |
| 2 | Jul 30 | Aug 2 | 11.5 → 11 | *"In light of market interest rates and relatively restrained money and credit growth"* |
| 3 | Aug 13 | Aug 16 | 11 → 10.5 | *"moderate growth in money, some indication of reduced credit demands at banks, and declines in market interest rates"* |
| 4 | Aug 26 | Aug 27 | 10.5 → 10 | *"to bring the discount rate into better alignment with short-term market interest rates"* |
| — | **Sep 13** | — | **REFUSED** | *"in light of prevailing conditions in financial markets and of the recent performance of the monetary aggregates"* |
| 5 | Oct 8 | Oct 12 | 10 → 9.5 | *"designed to maintain an appropriate alignment with short-term market rates"* |
| 6 | Nov 19 | Nov 22 | 9.5 → 9 | *"continued progress toward greater price stability and indications of continued sluggishness in business activity"* |
| 7 | Dec 13 | Dec 14 | 9 → 8.5 | *(further reduction; FRB Bulletin Jan 1983)* |

**Not one of the seven cites Latin America, Mexico, or foreign lending.** The recurring justifications are **market rates** and **restrained money and credit growth** — i.e. *the disinflation is working and the discount rate is out of alignment.* Cut #6 is the most explicit: **"continued progress toward greater price stability."**

### §4.4 The technical cover — what Volcker actually said on October 9, 1982

> *"We face over the next few months not just the possibility but the virtual certainty of distortions… in the M1 number… Right now, and over the next few weeks, some **$31 billion of 'all savers certificates' are maturing**… **We know M1 will be affected, but we simply have no way of measuring the degree of that shifting.**… In the circumstances, I do not believe that, in actual implementation of monetary policy, we have any alternative but to attach much less than usual weight to movements in M1 over the period immediately ahead."*
> — **Federal Reserve Bulletin, Nov 1982, pp. 691–92**

And, in the same speech, the explicit denial that anything had changed:

> *"the small reduction in the discount rate — as in the case of the **four changes of similar magnitude in July and August** — **represents no change in the basic thrust of policy**… Lower interest rates in an economy in recession are not unusual and are consistent with the need for recovery."*

**Read that carefully: Volcker himself grouped the post-Mexico cuts with the pre-Mexico ones as a single, unchanged policy.** That is the strongest possible contemporaneous statement against the "Mexico changed the policy" thesis — from the man who would have known.

### §4.5 How big was the exposure? (state the numerator — Peer Review §1)

| Figure | Definition | Source |
|---|---|---|
| **176% of capital** | **Nine** largest US money-center banks' **Latin American** debt, 1982 | Sachs (1988), via Federal Reserve History |
| **~290% of capital** | Same nine banks, **all LDC** debt | Sachs (1988) |
| **147%** of capital + reserves | **Eight** largest banks, **Mexico+Brazil+Venezuela+Argentina only** (~$37bn) | **FDIC ch. 5, p. 191** (FFIEC, Dec-1982) |
| **217%** of capital + reserves | **All LDC** loans, average money-center bank, year-end 1982 | **FDIC ch. 5, table 5.1a** |

Latin American debt outstanding: **$29bn (1970) → $159bn (1978) → $327bn (1982)**. Mexico alone: **~$80bn**.

**This matters for the analogy.** The 1982 banking system was, on the broadest measure, **~2.9× its capital** exposed to debt that was about to be rescheduled. **That is an order of magnitude beyond anything visible today** (§9). The crisis was genuinely existential — **and the Fed still refused to cut on September 13.** That is how much the inflation mandate dominated.
---

## §5 — The decisive refutation: the Fed re-tightened INTO the crisis

This is the section that settles it. If the Latin debt crisis had ended the high-rate policy, rates should have **stayed** down until the crisis was resolved. They did not.

| Date | EFFR | What was happening in the debt crisis |
|---|---|---|
| **Feb 1983** | **8.51%** | **Cycle trough.** Mexico's IMF programme unsettled; Brazil rescue under way ($4.5bn+ of new bank money, BIS bridge) |
| Aug 1983 | **9.56%** | Crisis **spreading** — by Oct-1983, **27 countries owing $239bn** had rescheduled or were doing so |
| **May 1984** | **10.32%** | **Continental Illinois fails** — the largest US bank failure to that date |
| **Aug 1984** | **11.64%** | **Peak of the re-tightening: +3.13pp above the trough**, with the LDC crisis at its worst |
| Oct 1985 | 7.99% | **Baker Plan** — reschedules, does **not** reduce, the debt |
| Mar 1989 | **9.85%** | **Brady Plan** — actual principal forgiveness at last (~$61bn, ~⅓ of the debt, 18 countries, 1989–94) |

**Three observations that are individually damaging and jointly fatal to the thesis:**

1. **The Fed raised rates by +3.13pp while the crisis was worsening.** A crisis that "ended" the tightening evidently did not prevent a new one.
2. **When the debt was finally *reduced* (Brady, Mar-1989), fed funds was 9.85% — HIGHER than the 8.51% trough six years earlier.** The rate cycle and the debt cycle are **decoupled**.
3. **Citibank did not even provision for the losses until 1987** — five years after the "crisis that ended the tightening."

### §5.1 What the Fed actually used on Mexico

Not a rate cut. **A $325m Fed swap inside a $1.85bn BIS-aegis facility (Treasury $600m), announced Aug 30, 1982**, plus **regulatory forbearance** — letting banks delay recognising losses. (FRB Bulletin Sep 1982; FDIC ch. 5.)

**This is the structural lesson, and it is the single most transferable finding in this report:**

> **A central bank answers a solvency/funding crisis with LIQUIDITY and REGULATORY tools, and reserves the policy rate for inflation. The two are deliberately separated.**

### §5.2 The 1982 "separation principle," restated

| Problem | 1982 tool |
|---|---|
| Inflation at 6.6% and falling | The **discount rate / funds rate** |
| Mexico cannot pay $80bn | **Swap lines + BIS bridge + IMF programme** |
| US banks 176–290% of capital exposed | **Regulatory forbearance** (delayed loss recognition) |
| Penn Square depositors | **FDIC payoff** |

### §5.3 The modern control experiment — SVB, March 2023 (n=2)

The 1982 case is a single observation. **2023 provides a second, and it agrees.**

| Month | EFFR | CPI YoY | Event |
|---|---|---|---|
| Feb 2023 | 4.57% | 5.96% | |
| **Mar 2023** | **4.65%** | 4.92% | **SVB fails Mar 10. The Fed HIKES 25bp on Mar 22 and launches the BTFP the same week.** |
| Apr 2023 | 4.83% | 4.95% | |
| Jul 2023 | **5.12%** | 3.29% | |

**EFFR went 4.57% → 5.12% (+0.55pp) straight through the banking crisis.** The liquidity facility (BTFP) and the policy rate moved in **opposite directions on the same day** — the 1982 separation principle, executed in public, in the modern era.

> **Therefore: "a debt/credit crisis will force Warsh to stop" is refuted twice — in 1982 and in 2023.** What a crisis buys you is a **facility**, not a **cut**.

---

## §6 — The 1980 false dawn: why the second pivot needed a +6pp real rate

The user's question assumes the tightening needed an *external* event to end it. The history says the opposite: **the binding constraint was internal — Volcker had already failed once.**

| | Apr 1980 | **Jul 1980** | Dec 1980 | Jun 1981 |
|---|---|---|---|---|
| EFFR | 17.61% | **9.03%** | 18.90% | **19.10%** |
| CPI YoY | 14.59% | 13.15% | 12.35% | 9.70% |
| Unemployment | 6.9% | 7.8% | 7.2% | 7.5% |
| **Real policy rate** | **+3.0pp** | **−4.12pp** | **+6.6pp** | **+9.40pp** |

**Volcker cut −8.58pp in three months, at a NEGATIVE −4.12pp real rate — and was forced to re-hike +9.87pp.** The Fed's own history calls this out:

> *"Volcker's first attempt to lower inflation and inflationary expectations proved insufficient… As unemployment mounted, the Fed eased up, **an action reminiscent of the 'stop-go' policies the public had come to expect**."*
> — Federal Reserve History, "Recession of 1981–82"

And the market punished it: **the 10-year yield rose from ~11% (Oct-1980) to >15% a year later** *"possibly because the market believed the Fed would back down"* (Goodfriend & King 2005). **The premature pivot raised long rates.**

**This is the most important lesson for 2026.** The reason the 1982 pivot came at **+6.0pp real** rather than at −4pp is that **the −4pp pivot had already been tried and had failed publicly.** Warsh — appointed explicitly on inflation credibility, facing open political pressure to cut — is in precisely the position where that precedent binds hardest.

> **Prediction that follows (and is labelled speculation): Warsh's error will be to stop too LATE, not too early.** A chair whose entire mandate is credibility does not risk the 1980 replay.

---

## §7 — The honest counter-case: what the transcripts show

**Peer Review §2 was right that my Core Conclusion was over-stated.** Here is the evidence *against* my own verdict, presented in full.

### 7.1 The FOMC was privately easing for fragility reasons

**Vice Chairman Anthony Solomon (President, FRBNY), August 24, 1982** — the single most damaging quote to my thesis:

> *"We will get more stories, anyway, about our **putting monetary policy on the back burner because of our concern about fragility. And even though we are doing that**, in a certain sense we are not; we are luckily enough consistent with our monetary policy [targets] at the moment."*

**Volcker, same meeting:**

> *"I, frankly, cannot live in these circumstances, given what is going on in the money markets, with violent moves in short-term rates in either direction… it's just the wrong policy, period, during this particular period."*

**Volcker, September 24, 1982 conference call:**

> *"The problems of Mexico have in no way cleared up; the problems of the rest of Latin America are clearly being compounded… **The weaknesses in the financial system remain very evident both internationally and domestically**… they are **not very far back from being on the edge of their chairs**."*

**Governor Lyle Gramley, October 5, 1982:**

> *"I think **the world economy is literally starved for liquidity**… Diets are very good things unless they get out of hand… the patient becomes **anorexic**… I am worried that we have gone on long enough starving the world economy for liquidity."*

### 7.2 Volcker personally put Mexico into the published directive

At the October 5, 1982 meeting, **Volcker instructed the staff to insert the reference**:

> **CHAIRMAN VOLCKER:** *"I think this could use a judicious sentence or two, making some allusion to the strains or pressures… in the banking sector these days and **to the problems of foreign lending in particular** — it needs to be expressed very judiciously — just to indicate that **we are someplace in the real world**… something expressed very calmly, but **not ignored entirely**."*

The resulting sentence, **Oct 5, 1982 Domestic Policy Directive** (FRB Bulletin, Dec 1982, p. 765):

> *"…reflecting some well-publicized problems in recent months of a few banks here and abroad and **the financing difficulties of Mexico**, a more cautious atmosphere in private credit markets has been reflected in wider spreads…"*

**This is the only published Fed reference to Mexico in the entire easing sequence — and it is framed as market *background*, not as a policy *reason*.** But Volcker put it there deliberately, which means it mattered to him.

### 7.3 Mexico was on the agenda six weeks BEFORE August 12

At the **June 30–July 1, 1982** FOMC, Volcker briefed the Committee on Mexico and the Fed provided swap "window-dressing money" ahead of the July 4 Mexican election. **A $700m swap with Banco de México was already outstanding.**

### 7.4 Weighing it — the revised verdict

| Candidate cause | Documentary support | Verdict |
|---|---|---|
| **Delivered disinflation + deep recession** | **Strongest.** All seven stated vote rationales; Fed History; Goodfriend & King (**zero mentions of Mexico**) | **Primary cause** |
| **Domestic financial fragility** (Drysdale, Penn Square) | **Strong, and chronologically the tightest fit to the July pivot** | **Genuine contributing cause** |
| **M1 distortion** | **Documented as the stated reason** (Oct 9 speech) — but transcripts show the Committee knew it doubled as cover | **Proximate mechanism + cover** |
| **Latin debt crisis** | Transcripts show it weighed on the Committee — **but it postdates two cuts, the Board refused a cut mid-crisis, and the Fed re-tightened into it** | **Accelerant and lock-in. Neither necessary nor sufficient.** |
| Political pressure | Volcker framed as resisting Congress; no transcript evidence of capitulation | **Weak** |

> **Revised Core Conclusion (narrowed per Peer Review §2):** *The Latin American debt crisis was **neither necessary nor sufficient** to end Volcker's high-rate policy. It accelerated an easing already under way, supplied a financial-stability rationale, and made reversal harder — but the tightening ended because the **disinflation had been delivered and paid for**, and the Fed proved this by **re-tightening +3.13pp into the worst of the crisis**.*
---

## §8 — Distance to a "Volcker pivot": today's readings on the same instruments

![Volcker vs Warsh](charts/volcker_vs_warsh.png)

*Panel A: the Volcker regime — note the failed 1980 pivot at a negative real rate. **Panel B: the 1982 zoom (daily) — two cuts voted BEFORE Mexico, then a refusal on Sep 13.** Panel C: today.*

![Distance to pivot](charts/distance_to_pivot.png)

| Metric | **Volcker PEAK** (Jun-1981) | **Volcker PIVOT** (Jul-1982) | **TODAY** (post Sep-16-26 hike) |
|---|---|---|---|
| Nominal policy rate | **19.10%** | **12.59%** | **3.875%** (target mid) |
| Headline CPI YoY | 9.70% | 6.56% | **3.35%** |
| Core CPI YoY | 9.38% | 7.68% | **2.45%** |
| **REAL policy rate (headline)** | **+9.40pp** | **+6.03pp** | **+0.52pp** |
| **REAL policy rate (core)** | **+9.72pp** | **+4.91pp** | **+1.43pp** |
| Unemployment | 7.5% | **9.8%** (peak 10.8% Nov-82) | **4.1%** |
| 10-yr Treasury | 13.47% | 13.95% | 4.68% |

**The gap to the 1982 pivot condition is 5.5pp of real policy rate.** *(Was 5.9pp before the 19-Nov CPI correction.)*

> **This is the crux of the whole answer.** The question "what would make Warsh slow down?" presupposes he is going fast. **He is not.** After the hike, the policy rate barely exceeds inflation. **There is no restrictive stance to un-do.** Asking what ends the Warsh tightening today is like asking, in **November 1979**, what would end Volcker's — the answer then would have been "three more years, a 19% funds rate, and a 10.8% unemployment recession," and it would have been right.

---

## §9 — Who is today's "Mexico"? The modern fragility map

The user's instinct — *find the thing that breaks* — is a good one; it is just aimed at the wrong tripwire. Here is where the modern equivalents sit.

| 1982 fragility | 2026 analogue | Reading today | Stressed? |
|---|---|---|---|
| **Nine money-center banks at 176–290% of capital in LDC debt** | US/EU bank EM exposure | European bank EM exposure reported ~**$340bn** *(secondary, unverified)* — **nothing remotely like 2.9× capital** | ❌ **No** |
| **Mexico: $80bn, cannot pay** | EM sovereign refinancing | **~$1.4tn** of EM bonds to refinance late-2026→early-2027, much above 6.5% yields; IMF expects **8–12** restructurings; **40% of low-income countries** at debt-distress risk *(secondary — F6)* | ⚠️ **Building, not breaking** |
| **Credit-market stress** | US high-yield OAS | **2.76%** — **19th percentile** of the available window | ❌ **No — tight** |
| **International lending stress** | **EM corporate OAS** | **1.37%** — **1st percentile; the window LOW was set on Sep 10, 2026** | ❌ **No — at its tightest** |
| **Drysdale / Penn Square** (non-bank leverage) | Private credit, NBFI leverage | **No public accident identified. Opacity is the risk; there is no spread to read.** | ❓ **Unknown** |
| Continental Illinois | A systemically-important failure | None | ❌ **No** |

**⚠️ F3 applies:** those percentiles are within a **~3-year** window only. But the **levels** are unambiguous: **at the exact moment the user asks "where is the debt crisis?", EM corporate credit is at its tightest of the whole available window — set one week ago.**

**The honest summary:** the modern EM stress is a **slow-burn refinancing problem**, not a **sudden solvency shock into an over-levered banking system**. And per §5, even the 1982 version — which *was* existential — produced **swap lines and forbearance, not rate cuts.**

> **The blind spot to name explicitly:** the one box marked ❓ is **private credit / NBFI leverage**, which by construction has **no observable spread**. 1982's surprise (Drysdale, Penn Square) came from exactly that kind of unobserved leverage. **If a 2026 accident happens, it most likely comes from there — and per §5.3 it would still get a facility, not a cut.**

---

## §10 — So what WOULD make Warsh slow down?

Derived from the **actual** 1982 causes (§7.4), not from the debt-crisis myth.

### §10.1 The trigger dashboard

| # | Trigger | 1982 analogue | **Today** | Status |
|---|---|---|---|---|
| **T1** | **The inflation impulse fades** | Headline CPI 6.6%, down **8.0pp** from the 14.6% Mar-80 peak | Headline **3.35%**, core **2.45%** — **the entire 0.90pp gap is energy** | ⚠️ **PARTLY MET** |
| **T2** | **The real policy rate is genuinely restrictive first** | **+6.0pp** headline / **+4.9pp** core | **+0.52pp** / **+1.43pp** | ❌ **NOT MET — the binding gap** |
| **T3** | **The labour market cracks** | Unemployment **9.8%**, +4.2pp from the 5.6% May-79 low; **Sahm +2.23** | **4.1%**, +0.7pp from the 3.4% Apr-23 low; **Sahm +0.30** | ❌ **NOT MET** |
| **T4** | **A financial accident** | Drysdale, Penn Square, Mexico, Lombard-Wall | HY OAS **2.76%**, EM corp OAS **1.37%** (window low) | ❌ **NOT MET** — *and per §5.3 this yields a facility, not a cut* |
| **T5** | **Technical/framework cover** | **$31bn** of all-savers certificates distorting M1 → target dropped Oct-9-82 | **None identified** | ❓ **UNKNOWN** |

### §10.2 The ranked answer

**1. Hormuz reopens — BY FAR the most likely and the fastest (T1).**
Today's inflation problem *is* the war. Brent **~$104–108**; Hormuz throughput **~2 mb/d vs 18–20 normal**; ~**3.5 mb/d** of losses since March (IEA). **Core is already 2.45%.** If transit normalises, headline converges down toward core within roughly two quarters and **the case for further hikes largely dissolves — with no recession and no default required.** This is the *only* path that stops Warsh **without economic damage**, which is exactly why it is the most likely.

**2. The labour market cracks (T3).** The classic path, and the one that actually ended 1982. Watch the **Sahm rule (+0.30 today vs +0.50 trigger vs +2.23 in Jul-1982)**. Slower, and it requires real damage.

**3. Warsh reaches a restrictive real rate and simply stops (T2).** Note the distinction: **"stops hiking" ≠ "cuts."** With core at 2.45%, a ~2pp real rate implies a nominal policy rate around **4.375–4.625%** — i.e. **roughly 2–3 more 25bp hikes**. *(Was "4.75–5.00% / ~4 hikes" before the 19-Nov CPI correction.)* Reaching it is *itself* a form of slowing.

**4. A financial accident (T4) — the user's hypothesis. Ranked LAST on rate impact, and it is not close.** Refuted twice (1982: refused a cut on Sep 13 and re-tightened +3.13pp; 2023: hiked 25bp eleven days after SVB). **Expect a facility, not a pivot.**

**5. Political capitulation — low confidence, non-zero.** Open presidential pressure exists; Warsh's answer has been *"We stay in our lane."* Unmeasurable, and the thing his appointment was supposed to preclude.

### §10.3 Scenario table

**⚠️ F7: the probabilities are my subjective judgement, NOT data. Replace them with yours — the structure is the durable part.**

| # | Scenario | Trigger path | Prob.* | Fed path | Market read-through |
|---|---|---|---|---|---|
| **S1** | **Hormuz normalises within ~2 quarters** | T1 | **35%** | Hike Sep-26 was the last or second-to-last; **on hold through 2027** | Headline → ~2.5%; **long-end rallies**; ⚠️ **VLCC rates collapse** |
| **S2** | **War grinds on; oil stays $100+** | T1 fails | **25%** | **2–4 more hikes toward 4.75–5.00%**; no cuts before 2028 | Real rate finally turns restrictive; **the 1979-style regime actually begins** |
| **S3** | **Labour cracks first (Sahm trips)** | T3 | **15%** | Hiking stops immediately; cuts within ~2 quarters | Classic recession trade; **tanker demand also falls** |
| **S4** | **Financial accident (private credit / NBFI)** | T4 | **15%** | **Facility first, rate path roughly unchanged** (2023 template) | Spreads gap; **do NOT assume a pivot** |
| **S5** | **Inflation re-accelerates; 1980 replay risk** | T1 + T2 fail | **10%** | Hikes beyond 5%; the true Volcker analogy finally arrives | The scenario that would *validate* the user's framing — and it is the tail |

*\*Subjective. Not data.*

### §10.4 ⚠️ The cross-report warning — this is the actionable part

**Scenario S1 (the most likely single path to a Fed pause) is the SAME EVENT as the collapse of the VLCC super-spike.**

| | If Hormuz reopens | If the war grinds on |
|---|---|---|
| **Brent** | falls | stays $100+ |
| **Headline CPI** | converges to ~core | stays elevated |
| **Warsh** | **stops** | **keeps hiking** |
| **TD3C / VLCC rates** | **collapse from ~$1.035M/day** | **stay extreme** |
| **DHT / FRO** | **down** | up |

See the [VLCC cycles report §9–§12](../vlcc_cycles/report_en) for the tanker side. **The implication: "a Fed pause" and "sustained tanker super-profits" are not independent positions — they are opposite sides of one bet on the Strait of Hormuz.** Anyone holding both as diversified exposures is, in fact, **hedged to roughly zero on the dominant variable** while paying the carry on both. This is precisely the correlation-blindness the [portfolio report](../portfolio/report_en) was built to catch.

---

## §11 — Reproduce it yourself

```bash
cd volcker_warsh
python run_volcker_warsh.py
```

Pulls **FRED** (`DFF`, `FEDFUNDS`, `INTDSRUSM193N`, `CPIAUCSL`, `CPILFESL`, `CPIAUCNS`, `CPILFENS`, `UNRATE`, `GS10`, `BAMLH0A0HYM2`, `BAMLEMCBPIOAS`) — no API key — and writes:

| Output | Contents |
|---|---|
| `data/macro_panel_monthly.csv` | full monthly panel incl. real policy rates |
| `data/volcker_1982_path.csv` | the month-by-month 1982 pivot path |
| `data/pivot_preconditions.csv` | §8 comparison table |
| `data/false_dawn_1980.csv` | the 1980 premature pivot |
| `data/pivot_triggers.csv` | §10.1 trigger dashboard |
| `data/retightening_1983_84.csv` | §5 refutation series |
| `data/svb_2023_control.csv` | §5.3 control experiment |
| `charts/volcker_vs_warsh.png` | 3-panel: Volcker era · 1982 daily zoom · today |
| `charts/distance_to_pivot.png` | peak vs pivot vs today |

---

## §12 — Sources

**Primary — Federal Reserve**
1. **Board of Governors, 69th Annual Report (1982)**, *"Board Policy Actions — Discount Rates"* — every 1982 vote date, incl. the **Jun 21 and Sep 13 disapprovals**. [FRASER](https://fraser.stlouisfed.org/files/docs/publications/arfr/1980s/arfr_1982.pdf)
2. **Federal Reserve Bulletin**, Aug / Sep / Oct / Nov / Dec 1982 and Jan 1983 — discount-rate announcements; **"Multilateral Financing for Mexico"** (Sep-82); **Volcker, "Remarks on Monetary Policy," Oct 9, 1982** (Nov-82, pp. 691–92); **Record of Policy Actions, Oct 5, 1982** (Dec-82, pp. 761–66). [FRASER](https://fraser.stlouisfed.org/title/federal-reserve-bulletin-62)
3. **FOMC transcripts**, 6/30–7/1/82, 7/15/82 (call), 8/24/82, 9/24/82 (call), 10/5/82, 12/20–21/82. [federalreserve.gov](https://www.federalreserve.gov/monetarypolicy/fomchistorical1982.htm)

**Official histories / academic**
4. **FDIC, *History of the Eighties — Lessons for the Future*, Vol. I**, ch. 5 *"The LDC Debt Crisis"* and ch. 7 *"Continental Illinois."*
5. **Federal Reserve History**, ["Recession of 1981–82"](https://www.federalreservehistory.org/essays/recession-of-1981-82) and ["Latin American Debt Crisis"](https://www.federalreservehistory.org/essays/latin-american-debt-crisis).
6. **Goodfriend & King, "The Incredible Volcker Disinflation," NBER WP 11562 (2005)** — *zero mentions of Mexico.*
7. **Sachs (1988)**, in Feldstein ed., *International Economic Cooperation* — the 176% / 290% figures (cited via source 5).
8. **NBER**, US Business Cycle Expansions and Contractions.

**Data**
9. **FRED** — series listed in §11.

**Secondary / flagged (F4, F6)**
10. UPI archives (Drysdale, Lombard-Wall); Oklahoma Historical Society (Penn Square); Motley Fool / Yahoo / StatMuse (Dow Aug-1982 closes); IMF "Money Matters" (Baker Plan).
11. 2026 macro/geopolitics: CNBC, Axios, Yahoo Finance, Forbes, InvestmentNews (Warsh's Sep-16-2026 hike); Al Jazeera, Gulf News, FinanceFeeds (Brent, Hormuz); IMF/State Street/Moody's commentary (EM debt).

**Not used (F5):** Volcker, *Keeping At It*; Silber, *Volcker: The Triumph of Persistence*; Meltzer Vol. 2 — **no text obtained; nothing quoted.**

---

## §13 — What would change my mind

| If this happened | It would falsify |
|---|---|
| Warsh cuts, or explicitly signals a pause, **citing financial stability or foreign debt**, with a real rate still near zero | §10.2's ranking — the crisis channel would be live after all |
| A US/EU bank is revealed with EM or private-credit exposure at a **multiple of its capital** (1982-style) | §9's "nothing like 2.9× capital" |
| Hormuz normalises **and** headline CPI does **not** converge toward core within ~2 quarters | §10.2's T1 ranking — the inflation would be domestic, not energy |
| The Sahm rule trips above +0.50 while oil stays high | S3 overtakes S1 |
| Primary evidence emerges that the FOMC cut in July 1982 **because of** Mexico | §4.2 and the entire verdict |

---

*Analysis and education only. **Not investment advice.** Every 1979–89 number is reproducible from FRED via `run_volcker_warsh.py`; every policy date is cited to a primary Federal Reserve document; every 2026 figure is flagged as point-in-time and web-sourced. Where a fact could not be verified, it is marked unverified rather than guessed.*