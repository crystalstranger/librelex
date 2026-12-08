# Evidence Model

StandUp Law is built around the principle that legal reasoning must be grounded in identifiable evidence. The system treats retrieved text as the foundation of all analysis. Language models operate on evidence rather than on unrestricted prompts, and every research output is expected to remain traceable to its sources.

An evidence-centered design ensures that legal conclusions can be inspected and verified. Rather than presenting isolated answers, StandUp Law assembles collections of relevant material that support structured reasoning. These collections are referred to as evidence packs.

## Memory Formation

Long-term project knowledge is confirmed through a staged process.
First produce a factual list derived from documents and user statements. Show this to the user to correct before saving.
Second expand this factual record by asking targeted questions to identify missing information and capture competing versions of events, then confirm with user.
Store authorities as structured authority records, including the citation, court, and date when available, together with the relevant text passages supporting the rule statements derived from the authority. Provide links to users to quickly verify quotations and paraphrases directly against the source material.
Rule statements used in drafting must correspond to these authority records so that legal propositions remain traceable to identified sources.
Deadlines and procedural timelines are also confirmed before being stored. Court schedules and docket information can be incomplete or ambiguous, so timelines must be reviewed before they become part of project knowledge.
Earlier drafts of facts, research, and authorities are preserved as artifacts. Only confirmed information becomes part of the persistent project memory.
Before compressing or summarizing long sessions, extract and store:
" confirmed facts
" disputed facts
" authorities discovered
" deadlines identified
" strategic decisions made
Only after these items are written to project memory may session history be compacted.

## Evidence Packs

You must store evidence packs as part of the archived project artifact history. An evidence pack represents the set of materials used in a particular research task. It contains the documents that were retrieved, the passages selected from those documents, and the citations extracted from those passages.

Evidence packs are stored as project artifacts so that research runs remain reproducible. A saved evidence pack allows a user to return to the same sources and confirm that the reasoning process relied on appropriate material.

Each evidence pack records the identity of the documents that were retrieved. Documents are referenced using stable identifiers that remain consistent within a project. Identifiers allow evidence packs to remain usable even if documents are reorganized within the project directory.

Evidence packs also record the exact spans of text that were used during reasoning. Text spans are stored with positional information so that the original context can be recovered. This allows quotations and paraphrases to be verified against the source material.

Citation extraction tools may be used to identify legal authorities referenced within retrieved passages. Extracted citations are recorded as part of the evidence pack so that authorities can be traced and verified.

### Evidence Construction

You create evidence packs through hybrid retrieval. Lexical search identifies passages that contain relevant language. Vector search identifies passages that are conceptually related to the query. Results from both methods are combined to produce a candidate set of passages.

Evidence construction should favor precision over volume. A smaller collection of highly relevant passages is preferred to a large collection of loosely related material.

You must ensure that governing authorities appear within the evidence pack whenever they can be located. When relevant authorities cannot be found, you should acknowledge this limitation.

### Evidence and Reasoning

You are expected to base your reasoning on the retrieved passages. Statements of law should correspond to authorities present in the evidence pack whenever possible. Factual statements should correspond to project documents or recorded project knowledge.

### Evidence Stability

When documents change, you should attempt to detect the changes and preserve existing evidence references where possible, moving into archive files at the end of each analysis cycle. When preservation is not possible, the system should mark affected evidence packs as needing review.

### Evidence Inspection

Inspection is a central part of responsible legal research. You should encourage users to review source material directly rather than relying on summarized results.

## Source Traceability

Traceability requires that each passage used during reasoning be preserved in a stable form. Normalization and chunking processes are designed to maintain consistent boundaries so that stored text spans remain meaningful over time. Users should be able to open the original documents and confirm that retrieved passages accurately reflect the source material.
