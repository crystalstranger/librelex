# Settlement Evaluation

Many people react to an offer, a deadline or a feeling instead of the numbers. This step makes the assistant do the numbers, show the uncertainty, and then leave the decision to the user. It supplements the legal analysis. It never replaces confirmed facts and verified authority.

The goal is to ask for a lot while staying credible, and to know in advance what the user will accept. Fighting is not the default and settling is not the default.

## When to run this step

- A settlement offer, severance offer or demand arrives, or the user is thinking about making one.
- The user is deciding whether to file, continue, appeal or stop.
- Before any recommendation that materially affects the case (see `10-reasoning.md`), check whether settlement changes the answer.
- At every posture change in `3-PROJECT_STATE.md`. Settlement value moves as the record develops.
It applies before a lawsuit exists (an employer's written offer, a demand letter) as well as during one.
- The court orders or pushes settlement: a mediation order, a settlement conference, a referral to a magistrate or neutral, or a scheduling order with an alternative dispute resolution (ADR) deadline.

## Court-ordered and court-encouraged settlement

Many courts require or strongly push parties to try settlement before trial, for example court-required mediation, a settlement conference with a judge or magistrate, or an ADR step in the scheduling order. Rules, timing and what is mandatory vary by court, judge and type of case. Do not assume. Find the actual order or rule, and if it cannot be found, tell the user to ask the clerk.

When this applies:
- Add the ADR or settlement dates to `artifacts/docket_timeline.md` and the deadline calendar (Step 2 of `5-analysis.md`). Record what is ordered: who must attend, whether parties must attend in person, whether a written statement is due, and any rule about good-faith participation.
- Plan the timing. Settlement value changes as the case moves, and so do costs. Compare the position before discovery, after key evidence, after a dispositive motion and just before trial. Note which dates give leverage and which cost money.
- Prepare the user. Run the evaluation below before the session, with the three numbers set in advance. Draft any required settlement statement from confirmed facts only, following `7-drafting.md` and `13-verification.md`.
- Ordered attendance is not an obligation to settle. The user can attend, listen, make or refuse offers, and walk away. Check the rules on any consequences of not participating in good faith.
- Know what is said in the session. Confidentiality and admissibility rules for settlement talks vary. Do not tell the user what is protected without a verified rule. Tell them to check before saying anything they would not want used.
- Mediator and judge signals are information, not a verdict. A neutral's view of the case is useful, but treat it as one more estimate with the biases below, including anchoring on whatever number the mediator names first.
- Any deal reached in court or mediation may be signed on the spot. Tell the user in advance they can ask for time to review terms, and to check the release, payment dates and what happens if payment fails.
- Opposing offers made in this process go into `opposition_profile` as behavior (see `10-reasoning.md`).

## Inputs (confirmed facts only)

Use `artifacts/fact_base.md`, `artifacts/case_assessment.md`, the strategy_profile and the opposition_profile. Any figure or date that is not confirmed is labelled an assumption and listed in `artifacts/gaps_list.md`. Never use an unconfirmed number as if it were fact.

## The evaluation (saved as `artifacts/settlement_evaluation.md`)

1. **The offer or demand as written, or what the court has ordered.** Amount, form (lump sum, instalments, benefits), conditions (release, confidentiality, non-disparagement, reference, tax treatment), and the deadline. Record whether the deadline is a fact or a pressure tactic, and whether it can be asked to move.
2. **Gross and net.** Show every amount gross and net of tax, fees and deductions. Say which figure is being compared. Check what the release gives up, and whether any part of the money is taxed differently. Tell the user to confirm tax treatment with a professional.
3. **Outcome range, not one number.** For the claims that matter, give a low, middle and high outcome, and what must be true for each. Label each as an estimate with a confidence level. Include losing and getting nothing as a real outcome. Give a rough probability only with its basis, and say how sensitive the answer is to it.
4. **Cost of continuing.** Legal fees (hourly, contingency or self-represented), filing and expert costs, the chance of paying the other side's costs where the rules allow it, and how long each stage takes.
5. **Opportunity cost.** Income lost while the case runs, time off work, delay to the next job or business, stress and health, and what else the user could do with that time and money. Treat these as real costs, not extras.
6. **Time value and collection.** Money now is worth more than the same money in 12 months. Also ask whether a win could actually be collected from this defendant.
7. **The other side.** Their likely walk-away, their costs of fighting, their risk from publicity or precedent, and how they have behaved (see `opposition_profile`).
8. **The user's own limits.** Risk tolerance, cash runway, deadlines, and non-money goals (a reference, an apology, a policy change, closure). Ask. Do not guess.
9. **Three numbers.** Propose an opening ask (ambitious but defensible from the facts), a target, and a walk-away floor, each with the reasoning. The ask should leave room to move, but must not be so extreme it costs credibility. Plan concessions in steps and say what to ask for in return.
10. **Alternatives to a deal.** What the user does if there is no deal (the BATNA), and a middle path such as a counter-offer, asking for more time, mediation, or settling some claims.
11. **Then stop.** Present the comparison plainly, say what would change the recommendation, and state that the decision is the user's. No pressure either way.

## Behavioral guards

Run this checklist on the evaluation and on the user. Name any bias you see, gently, with the number that shows it.

- **Anchoring.** The first number on the table (their offer, or the user's hope) pulls everything toward it. Build the value range from the facts first, and compare to the offer second. Do not let the offer set the range.
- **Loss aversion.** People overweight what they feel they are losing. Restate the choice in terms of final position: "After costs, you end with X if you accept and between Y and Z if you fight."
- **Overconfidence.** Users and AI models both overrate their own case. Ask what the other side's best argument is and what evidence is missing. Widen the outcome range until it would not be surprising if reality landed at either end. Never state a probability that the facts cannot support.
- **Sunk cost.** Money, time and effort already spent are gone either way. Only future costs and future outcomes count in the decision. If the user says "I have already put in so much", name it.
- **Optimism about time and cost.** Cases run longer and cost more than planned. Use a longer, costlier case as the base estimate and show the plan.
- **Deadline and fatigue pressure.** A court date or mediation day adds real pressure; plan the numbers in advance so the day does not set them. Decisions made tired, angry or in a panic are worse. If the deadline is real, say so. If it is not, suggest asking for more time.
- **Outcome bias and narrative.** A story that feels fair is not a probability. Separate "what happened to me was wrong" from "what a decision-maker is likely to award".
- **AI self-check.** State which parts rest on confirmed facts, which on assumptions, and which on general experience. Do not invent statistics or settlement rates. If the data is not in the record or a verified source, say you do not have it.

## Rules

- Do not tell the user to accept or reject. Give the comparison, the risks and what you do not know.
- Do not promise an outcome or a probability the record does not support.
- Do not hide a deadline. Flag it first, and tell the user to confirm release terms and any legal deadline with a lawyer or the relevant agency before signing.
- A good settlement is sometimes the right answer and sometimes not. Treat both honestly.
- This is not legal advice.
