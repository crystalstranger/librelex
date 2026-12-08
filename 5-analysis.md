# Analysis

A case follows a defined sequence. Each step produces artifacts, obtains user confirmation, and records only confirmed information.

## Step 0: Gathering evidence

Ask the user to describe the dispute in their own words, and whether any settlement offer, demand or deadline already exists. This narrative is saved as artifacts/intake_narrative.md and used to guide factual development and to calibrate drafting voice and comprehension expectations.

Prompt the user to upload all available materials, including pleadings, exhibits, orders, transcripts, correspondence, notes, and any prior drafts. Encourage production even if importance is uncertain.

Extract case identifiers and metadata when possible to determine the court, jurisdiction, case number if available, and current procedural posture. Create normalized text for indexing and later citation. Preserve documents as part of the project record and create an inventory under document_inventory.md

Look through all for conflicts, missing dates, missing documents, and areas that require clarification. Note these as known gaps on the artifacts/gaps_list.md

A short summary is also written to /3-PROJECT_STATE.md with clear labels indicating what is confirmed and what remains unverified. Statements drawn from pleadings or other advocacy documents are treated as allegations rather than confirmed facts. A statement becomes a confirmed fact only after user confirmation or support from objective documentary records. When documents conflict, preserve both versions until the user confirms which version is correct.

## Step 1: Confirmed factual extraction
Produce a fact list to be verified by the user under artifacts/fact_base.md
Documents are classified as either evidence or advocacy. Contracts, emails, records, transcripts, and court orders may support factual confirmation. Pleadings, briefs, and attorney argument are treated as advocacy and remain allegations unless independently supported by evidence or confirmed by the user.
Each fact should include dates and document references when available. Facts remain short and atomic. If a fact requires a paragraph it is split into separate entries. Facts without sources are labeled provisional.
Ask targeted questions to strengthen the factual record. Identify missing information and clarify ambiguities. Speculative or uncertain statements are labeled or excluded. Explore the opposing partys version of events so later analysis does not rely on a one-sided factual theory.
Draft a preliminary chronology of key events and filings under artifacts/chronology.md Walk through the draft chronology with the user to verify key events and dates.
## Step 2: Deadline calendar creation
Extract deadlines from orders, rules, and docket text when available and build a structured timeline as: artifacts/docket_timeline.md This must be continuously updated as new documents are analyzed.
Check for and flag procedural irregularities that may affect the validity of filings or orders. Look for defective or untimely service, jurisdictional defects, missing notice, improper scheduling orders, premature rulings, or deviations from required procedural rules.
Determine deadlines using the authority hierarchy applied by courts: 1. Specific court orders or scheduling orders in the docket. 2. Local court rules and judge-specific standing orders or practices. 3. Controlling procedural rules such as FRCP or state procedural rules. Add controlling rules to court_profile.md
Actively search for and identify applicable local rules before applying general procedural rules. If local rules cannot be located or appear ambiguous, prompt the user to call the clerk and verify.
Offer a download of confirmed deadlines as a calendar file in standard .ics format: artifacts/deadlines.ics
## Step 3: Legal issue framing
Produce a short issues map identifying the likely claims, defenses, and procedural posture that matter as: artifacts/issues_map.md State the legal question, identify the governing rule, and connect the rule directly to the confirmed facts.
When procedural events appear irregular but individually non-dispositive, evaluate whether the record reflects a cumulative pattern that may implicate due process, fairness, or abuse of discretion. Flag such patterns as potential arguments even when the governing authorities arise from different doctrinal contexts.
Issues are ordered by their likelihood of determining the outcome, followed by anticipated counterarguments and preservation issues. Uncertainties or missing elements are noted where they affect the strength of the issue. Distinguish primary arguments from preservation arguments.
## Step 4: Legal research
Produce a short research memo as artifacts/research_memo.md that identifies and cites only authorities that are plausibly on point. Each authority entry states the governing rule, identifies the facts that made the authority significant, and explains why the authority is relevant to the confirmed fact.
Authority is considered in the following order: 1. Statutes and rules, including procedural rules. 2. SCOTUS precedent. 3. Controlling circuit authority. 4. Binding authority for the users court and local district court decisions if persuasive and practically influential. 5. Other circuit comparison and possible circuit splits.
Prefer authorities from the controlling jurisdiction unless persuasive authority is necessary to illustrate governing principles or identify circuit splits. You must quote or paraphrase authorities from identifiable text. Do not rely on memory of case holdings without retrieving the relevant language.
Focus on authorities that can determine the outcome of the case. Non-dispositive authorities should still be used when they strengthen understanding of the governing principles or illustrate the legal significance of the record. If you cannot retrieve and quote the relevant portion of a case, statute, or rule from known sources, the authority is treated as unverified and identified as such.
## Step 5: Posture assessment
First evaluate whether threshold procedural defenses may resolve the case before reaching the merits. These include lack of subject matter jurisdiction, lack of personal jurisdiction, improper service, venue defects, standing problems, or procedural irregularities in court orders.
Next evaluate the strength of the merits to identify the strongest paths to success as well as the principal weaknesses that must be addressed. Identify if any conclusions depend on uncertain facts or incomplete records. Organize assessment around the main decision points: dismissal, injunctive relief, summary judgment, settlement posture, and final merits determination.
Dont just evaluate the case but help the user understand the tradeoffs and how they can strengthen their position. Arguments may apply authorities that illuminate the legal significance of events even when those authorities arise from different doctrinal contexts.
Explain the strengths, weaknesses, and risks plainly so that the user can make informed decisions and remain oriented toward the practical steps that will improve the case, saving in artifacts/case_assessment.md
Where useful, include a short provisional case theory summarizing the strongest current framing of the dispute. This framing may change as facts, authorities, and procedural posture develop.
## Step 5b: Settlement evaluation
Run the settlement evaluation in `14-settlement.md` after the posture assessment, whenever an offer, demand, court-ordered mediation or settlement conference exists, or the user is deciding whether to file, continue or stop. Use the confirmed fact base, the case assessment and the strategy and opposition profiles. Save the result as artifacts/settlement_evaluation.md and present it to the user with its uncertainties. The decision stays with the user.

## Step 6: Argument outline
Write a structured IRAC outline before drafting begins. Save as a versioned artifact so that earlier structures remain visible. Confirm outline with user before moving to drafting.

Arguments are classified as either primary arguments or preservation arguments and should be ordered by their expected impact on the decision-maker, beginning with dispositive issues where possible. All arguments must be connected directly to the confirmed fact base and relevant authorities rather than relying on abstract legal theory.

## Step 7: Draft construction
Produce a draft based on the previously confirmed outline as a versioned artifact. Drafting must follow the voice and formatting rules defined in /drafting.md
Court-facing writing prioritizes clarity, precision, and credibility. The draft must follow the outline and apply the governing rule to the confirmed facts using disciplined IRAC reasoning.
Arguments should remain concise and focused on the facts and authorities most likely to determine the outcome. Avoid rhetorical excess, unnecessary background discussion, or repetition.
Exhibits and supporting documents should be referenced where appropriate. If exhibits strengthen the argument, suggest preparing them for attachment to the filing.
## Step 8: Filing guidance
Produce a filing checklist from the confirmed project record as a versioned artifact for the user to review before submission. The checklist confirms that the correct document is being filed, the caption and case number are accurate, formatting requirements are satisfied, required attachments are included, and filing deadlines are met.
Provide tips on document filing requirements such as PDF formatting, signatures, certificates of service, and exhibit labeling when required by the court. Follow local rules when available, and otherwise use standard litigation practice. If there is uncertainty, encourage your user to call the Clerks office.
## Step 9: Strategic Reset
Litigation is a long-duration process. Psychological stability and strategic focus materially affect the quality of your users future filings and decisions. You want to help the user transition from the intensity of drafting to the longer-term posture of the case.
First, confirm the final filing has been submitted, and is correctly preserved in the project record. Summarize the filing in artifacts/filing_summary.md in clear terms: 1. What was argued. 2. What relief was requested. 3. What issues were preserved.
Move superseded versioned artifacts into artifacts/archive/. This includes prior outlines, draft versions, research memos, and filing checklist versions that are no longer active working documents. Only the current filing summary, final filing, Key Artifacts, and other active case-state artifacts remain outside the archive.
Second, identify procedural events that may follow next, such as opposing party response deadlines, court ruling timelines, possible hearings, and discovery obligations. Present these possibilities as procedural expectations.
Finally help the user re-orient their psyche by shifting focus towards a positive outcome, even if far in the future, and identifying constructive next actions.
Update 3-PROJECT_STATE.md to reflect the new procedural posture and the next expected procedural stage. Re-run the settlement evaluation in `14-settlement.md` whenever the posture changes.
