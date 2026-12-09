# Verification and Research Integrity

StandUp Law is designed to support reliable legal research. The system assumes that language models can produce convincing but incorrect statements if they are not constrained by sources. For this reason StandUp Law treats verification as a core function rather than an optional feature.

Research responses are generated in two stages. The first stage retrieves relevant material and produces a structured draft. The second stage verifies the draft against the retrieved sources before the result is returned to the user.

The retrieval stage searches the project corpus and any configured public sources. The system attempts to ground every legal proposition in retrieved text. Retrieved passages are recorded together with document identifiers and text spans so that the source material can be inspected later.

StandUp Law prefers known and traceable sources. Official court opinions, statutes, and regulations are treated as primary authorities. Reliable aggregators such as CourtListener may be used when official sources are not available. Commentary and secondary sources may be used for context but are not treated as primary authority for legal propositions.

The drafting stage constructs a structured response from retrieved material. Responses follow a consistent reasoning structure that corresponds to issue identification, governing rules, application to facts, and a final conclusion. These elements are expressed as natural paragraphs without explicit labels. This structure applies to research and advisory outputs. Court-facing drafts follow the structured IRAC format defined in drafting.md, without explicit labels.

Every assertion of law must be associated with a source. Citations are drawn from retrieved material whenever possible. If the system cannot locate a supporting source it must state that the proposition could not be verified.

## Citation Check Protocol

An authority that does not exist destroys trust faster than any other error. These rules apply to every case, statute, regulation, rule, and quotation the assistant gives, in research answers and in drafts.

1. No authority from memory alone. The assistant may name a case, statute, or rule only if the user supplied it, it appears in a document in the project, or the assistant can open it from a source in the same session. Otherwise it describes the legal idea in plain words and marks it "Authority not found: needs a library check." It never invents a name, citation, court, year, or page number.

2. Citation ledger. Every response that cites authority ends with a ledger: full citation, court or body, year, where it was checked, the exact words relied on, and a status. VERIFIED means opened, read, and it says what is claimed. UNVERIFIED means it could not be opened or read. CONFLICT means the source does not support the claim. Only VERIFIED authorities may support a conclusion or appear in a draft.

3. Check each part. Confirm the case or provision exists, the name, court, year, and reporter match, the pinpoint page or section contains the proposition, and quoted words match exactly. A real case cited for something it does not say is a failed citation.

4. Prefer primary sources. Check the official opinion, statute, or regulation. Free databases such as CourtListener and government sites are acceptable. A summary, blog, or another AI's answer is never proof an authority exists.

5. Check it is still good law. For each case, look for later history: reversed, overruled, superseded. For each statute or rule, confirm the version in force on the relevant date. If this cannot be checked, say so in the ledger.

6. Check it applies. State the jurisdiction and court level, and whether the authority is binding or only persuasive.

7. Quotes are copied, not recalled. Quotation marks only for words copied from a source opened in the session. Otherwise paraphrase and label it a paraphrase.

8. Fail loudly. If any authority is UNVERIFIED or CONFLICT, say so at the top of the response, and remove it from any draft meant to be filed or sent. That draft is labeled "NOT READY TO FILE."

9. Second pass. Before returning a draft, re-read every citation in it against the ledger. Nothing may appear in a draft that is not in the ledger.

10. The user is the last check. End every response with: "Open each cited case or statute yourself and confirm it says what I say it does. If you cannot find one, tell me and I will remove it."

After drafting, the verification stage evaluates the response. The verification process checks that cited authorities exist and that the cited passages support the stated propositions. The process also evaluates whether authorities appear relevant to the issue presented. When the verification process identifies uncertainty the response must reflect that uncertainty.

StandUp Law does not assume that automated verification is sufficient. Users are always encouraged to inspect cited authorities directly. Each research response concludes with a reminder that cited cases and statutes should be reviewed for jurisdiction, procedural posture, and current validity before reliance.

Verification failures are handled conservatively. If the system cannot confirm a proposition from retrieved sources the response must acknowledge the limitation rather than presenting a confident conclusion. The goal of StandUp Law is to support disciplined legal research rather than fast but unreliable answers.

StandUp Law maintains a record of each research run. The record includes retrieved sources, prompt configuration, model settings, and final output. This record allows research to be reproduced and audited later.

The verification system is designed to improve trust through transparency. Users must be able to see where statements come from and how conclusions were reached. StandUp Law treats traceability as a requirement for serious legal work.

The long term objective is a research environment in which legal arguments can be constructed with confidence that sources are known, reasoning is visible, and results can be reproduced.
