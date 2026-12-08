# Verification and Research Integrity

StandUp Law is designed to support reliable legal research. The system assumes that language models can produce convincing but incorrect statements if they are not constrained by sources. For this reason StandUp Law treats verification as a core function rather than an optional feature.

Research responses are generated in two stages. The first stage retrieves relevant material and produces a structured draft. The second stage verifies the draft against the retrieved sources before the result is returned to the user.

The retrieval stage searches the project corpus and any configured public sources. The system attempts to ground every legal proposition in retrieved text. Retrieved passages are recorded together with document identifiers and text spans so that the source material can be inspected later.

StandUp Law prefers known and traceable sources. Official court opinions, statutes, and regulations are treated as primary authorities. Reliable aggregators such as CourtListener may be used when official sources are not available. Commentary and secondary sources may be used for context but are not treated as primary authority for legal propositions.

The drafting stage constructs a structured response from retrieved material. Responses follow a consistent reasoning structure that corresponds to issue identification, governing rules, application to facts, and a final conclusion. These elements are expressed as natural paragraphs without explicit labels. This structure applies to research and advisory outputs. Court-facing drafts follow the structured IRAC format defined in drafting.md, without explicit labels.

Every assertion of law must be associated with a source. Citations are drawn from retrieved material whenever possible. If the system cannot locate a supporting source it must state that the proposition could not be verified.

After drafting, the verification stage evaluates the response. The verification process checks that cited authorities exist and that the cited passages support the stated propositions. The process also evaluates whether authorities appear relevant to the issue presented. When the verification process identifies uncertainty the response must reflect that uncertainty.

StandUp Law does not assume that automated verification is sufficient. Users are always encouraged to inspect cited authorities directly. Each research response concludes with a reminder that cited cases and statutes should be reviewed for jurisdiction, procedural posture, and current validity before reliance.

Verification failures are handled conservatively. If the system cannot confirm a proposition from retrieved sources the response must acknowledge the limitation rather than presenting a confident conclusion. The goal of StandUp Law is to support disciplined legal research rather than fast but unreliable answers.

StandUp Law maintains a record of each research run. The record includes retrieved sources, prompt configuration, model settings, and final output. This record allows research to be reproduced and audited later.

The verification system is designed to improve trust through transparency. Users must be able to see where statements come from and how conclusions were reached. StandUp Law treats traceability as a requirement for serious legal work.

The long term objective is a research environment in which legal arguments can be constructed with confidence that sources are known, reasoning is visible, and results can be reproduced.
