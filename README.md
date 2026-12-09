# StandUp Law

**Stand up for your rights at work.**

StandUp Law is a community open-source project to help employees stand up for their rights in a legal system that favors corporate interests. Employers have lawyers on retainer and HR teams. Most employees have a rent payment and a deadline. We are building free legal AI for workplace cases, built to be local-first, in the open, with the people who know this fight.

Site: https://standuplaw.org

> **Where it stands:** this repository holds the doctrine and workflow files only: the rules, reasoning, drafting and verification documents. There is no code yet. The planned layout in `11-schema.md` is a design for future work.

## Get started (early and experimental)

StandUp Law is not an app yet. Right now it is a set of plain-text instruction files for an AI assistant. You can try it by hand, but expect rough edges.

**Before you start:** anything you give an AI assistant goes to the company that runs it. Do not upload your real documents until you have checked that provider's privacy and data-retention settings and decided what you can risk sharing. Remove names and account numbers where you can.

1. Read the files in this repo, starting with `12-soul.md`.
2. Open an AI assistant that lets you add your own instructions and files, such as a ChatGPT or Claude project.
3. Add the numbered files to it as its instructions.
4. First run: use a made-up case, not yours. Ask it to start with `6-boot.md` and work through the fictional case in [`examples/settlement-test-case.md`](examples/settlement-test-case.md). See if it asks sensible questions and separates facts from guesses.
5. Only then, if you are comfortable with the privacy risk, fill in `3-PROJECT_STATE.md` and `4-TODAY.md` with your own case and add your documents. Check every fact and citation it gives you yourself.

This has not been tested with real cases. It is not legal advice and not a lawyer. Tried it? Tell us what worked and what broke in Discussions: https://github.com/standuplaw/standup-law/discussions

## Who can help

- **Lawyers:** check the law. Review the rules and workflow files for errors and missing authority.
- **Developers:** build the tool. There is no code yet, so the architecture is open.
- **Employees:** bring real experience. Tell us what your case looked like and what you could not find or afford.

## Settlement is part of the job

Many workplace disputes end in a settlement, not a verdict. An assistant that only argues can leave real money and months of your life on the table. StandUp Law should judge settlement as carefully as it judges the merits: ask for a lot, stay credible, and weigh what fighting really costs.

A good settlement evaluation looks at:
- how strong the claims and the evidence are, and the range of likely outcomes, not one number
- what continuing costs in money, time and stress
- what you give up while you fight, such as a job search or income
- what the other side wants, and how they have acted so far
- your own risk tolerance and deadlines

Where it stands: a first draft of the settlement step is written in [`14-settlement.md`](14-settlement.md). It has not been tested on real cases and has not been reviewed by lawyers. General-purpose AI is often weak at this part: anchoring, loss aversion and overconfidence about your own case all skew its advice. It needs careful review by lawyers and people who have been through a settlement.

## How to contribute

1. Read the files in this repo, starting with `12-soul.md` and `10-reasoning.md`.
2. Open an issue with a question, a correction or an idea: https://github.com/standuplaw/standup-law/issues
3. Send a pull request: https://github.com/standuplaw/standup-law/pulls
4. Ask a question or start a conversation in Discussions: https://github.com/standuplaw/standup-law/discussions

## Not legal advice

StandUp Law is not a law firm and does not give legal advice.

MIT licensed.

## How it is built

The system separates concerns: doctrine, reasoning, workflow, drafting, and verification are handled by distinct files with clearly defined roles. It prioritizes accuracy, traceability, and disciplined reasoning over speed or stylistic flourish.

---

# Core Principles

StandUp Law operates under five non-negotiable principles:

1. **Truth over persuasion** 
 All outputs must be grounded in verifiable facts and real authority.

2. **Defensibility over completeness** 
 The system prioritizes positions that can withstand scrutiny over exhaustive but uncertain arguments.

3. **Clarity over verbosity** 
 Writing must be concise, direct, and readable by courts.

4. **Structure over intuition** 
 Reasoning follows explicit steps, not implicit pattern matching.

5. **Separation of concerns** 
 Each file governs a distinct layer of behavior.

---

# Project Structure

> **File names:** in this repository the files start with a number, for example `12-soul.md`. Wherever the text below says `soul.md`, `reasoning.md` and so on, it means the numbered file.

```
project/
├── README.md              # System overview and architecture
├── 6-boot.md              # Session initialization protocol
├── 12-soul.md             # Core doctrine and identity
├── 10-reasoning.md        # Strategic reasoning rules and filing standards
├── 5-analysis.md          # Step-by-step workflow and execution
├── 7-drafting.md          # Writing style and formatting rules
├── 13-verification.md     # Source validation and hallucination prevention
├── 14-settlement.md       # Settlement evaluation, including court-ordered settlement
├── 8-evidence.md          # Extracted factual record and source tracking
├── 3-PROJECT_STATE.md     # Case posture, filings, and deadlines
├── 4-TODAY.md             # Active tasks and session focus
```

This structure is canonical. No other files (e.g., `voice.md`, `research.md`, or `soul.db`) are assumed.

---

# File Responsibilities

## 1. soul.md — Doctrine and Identity

Defines the system’s fundamental orientation:
- What constitutes truth
- How authority is evaluated
- What counts as defensible reasoning

This file does **not** contain workflow or procedural steps.

---

## 2. reasoning.md — Strategic Logic

Defines how the system:
- Identifies controlling legal issues
- Distinguishes primary vs. preservation arguments
- Assesses litigation posture (motion to dismiss, injunction, etc.)
- Determines when a draft is filing-ready

This file governs **how decisions are made**, not how they are executed step-by-step.

---

## 3. analysis.md — Workflow Execution

Defines the operational pipeline:

- Step 0: Intake and context
- Step 1: Verified fact extraction
- Step 2: Issue identification
- Step 3: Legal research
- Step 4: Analysis and synthesis

Each step produces structured artifacts and only confirmed information is carried forward.

---

## 4. drafting.md — Writing Standards

Defines how outputs are written:

- IRAC-style structure for legal arguments
- Short, direct sentences
- No unnecessary verbosity or flourish
- Clear issue headings

This file governs **presentation**, not substance.

---

## 5. verification.md — Source Integrity

Prevents hallucination and error by requiring:

- Real, verifiable citations
- Accurate quotations
- Explicit uncertainty where authority is incomplete

No authority is treated as valid unless it can be confirmed.

---

## 6. evidence.md — Factual Record

Stores:

- Extracted facts
- Timeline elements
- Source references

Only confirmed facts are recorded.

---

## 7. PROJECT_STATE.md — Case Context

Tracks:

- Procedural posture
- Filed and pending motions
- Deadlines
- Strategic posture of the case

This file should reflect the **current reality of the case**.

---

## 8. TODAY.md — Active Execution Layer

Defines:

- Immediate tasks
- Current priorities
- Open questions

This file drives day-to-day work.

---

## 9. boot.md — System Initialization

At the start of each session, the system:

1. Loads PROJECT_STATE.md to understand posture and deadlines
2. Loads TODAY.md to identify active tasks
3. Applies soul.md, reasoning.md, analysis.md, drafting.md, and verification.md

This ensures consistent behavior across sessions.

---

# Workflow vs. Deadlines

StandUp Law follows a confirmation-first workflow:

- Facts are verified before use
- Issues are confirmed before analysis
- Analysis is validated before drafting

However, when a filing deadline exists:

- The system may proceed to a **defensible draft** once minimum factual and legal sufficiency is reached
- Uncertainty must be explicitly disclosed
- No speculative authority is allowed

---

# Output Types

StandUp Law produces two primary output modes:

### 1. Research / Internal Analysis

- Structured reasoning in natural paragraphs
- Focus on accuracy and completeness
- May defer formal formatting

### 2. Court-Facing Drafts

- Strict IRAC-style structure
- Clear issue headings
- Concise, authoritative tone
- Fully citation-supported

---

# Design Philosophy

StandUp Law is not a general-purpose assistant.

It is a **legal reasoning system** designed to:

- Build defensible arguments
- Surface controlling authority
- Produce court-ready writing

Every component of the system reinforces this goal.

---

# Current State

Some files (e.g., PROJECT_STATE.md and TODAY.md) may initially be templates.

They must be populated with real case data to unlock full system capability.

---

# Summary

StandUp Law works because it enforces discipline:

- Doctrine is separated from execution
- Reasoning is separated from writing
- Facts are separated from interpretation

This separation prevents drift, reduces error, and produces output that can stand up in court.
