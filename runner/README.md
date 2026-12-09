# StandUp Law runner (v0.1, early and experimental)

A small command line program that runs the StandUp Law rule files for you, so you do not have to paste them into a chat project by hand. After every answer it checks each case citation against CourtListener and removes any it cannot verify.

Not legal advice and not a lawyer. Untested on real cases. Read every authority yourself.

## What it does

- `init` asks plain questions and sets up your case folder (`3-PROJECT_STATE.md`, `4-TODAY.md`, `8-evidence.md`).
- `ask` sends your question, your case files and the rule files to the AI model you choose. Then it checks the citations and writes a ledger.
- `check` runs the citation check on any text file, for example an answer from another tool.

## What you need

- Python 3.9 or newer. Nothing to install: it uses only the standard library.
- An API key from OpenAI or Anthropic (you pay them directly).
- A free CourtListener token: make an account at courtlistener.com and copy the API token from your profile.

## Use it

```
git clone https://github.com/standuplaw/standup-law
cd standup-law/runner

export OPENAI_API_KEY=...          # or ANTHROPIC_API_KEY
export COURTLISTENER_TOKEN=...
export STANDUP_PROVIDER=openai     # or anthropic
export STANDUP_MODEL=...           # a current model name from your provider

python standup.py init --case my-case
# put your documents as .txt or .md files in my-case/documents
python standup.py ask "What deadlines should I worry about?" --case my-case
python standup.py check some-answer.txt
```

Answers are saved in `my-case/outputs/`, with the unedited model answer next to each one as `.raw.txt`.

## Your own opinions (manual override)

Some opinions are not in CourtListener, for example ones you pulled from PACER by hand. Two ways to use them:

1. **Supply the file.** Put the opinion as a `.txt` or `.md` file in `my-case/documents/authorities/`. (PDF works only if the `pdftotext` program is installed.) The model sees the file, and a citation is marked **VERIFIED (user-supplied)** when the citation and the case name both match that file. For an opinion with no reporter citation (a slip opinion or docket number), start the file with a line like:
   `Citation: Doe v. Acme Corp., No. 1:23-cv-456 (D. Md. Jan. 5, 2024)`
   The tool only checks that your file matches the citation. It cannot tell if the file is a real opinion.
2. **Override one citation.** Add `--override "998 U.S. 222 | my PACER copy"` to `ask` or `check`, or list citations one per line in `my-case/overrides.txt` (`citation | reason`). The ledger shows **USER OVERRIDE** and the output starts with a note. Nothing checks these. You are responsible for them.

Citations that match neither stay UNVERIFIED and are removed.

## How the citation check works

CourtListener finds every case citation in the answer and looks it up. Each one gets a status:

- **VERIFIED**: the case exists and its name matches the citation.
- **UNVERIFIED**: not found, not a real reporter, or ambiguous. Case citations that fail are removed from the text.
- **VERIFIED (user-supplied)** and **USER OVERRIDE**: see above.
- **CONFLICT**: the citation exists but belongs to a different case than the name written next to it. Removed.

If anything fails, the output starts with a warning and "NOT READY TO FILE".

Limits, plainly:

- VERIFIED does not mean the case says what the answer claims, or that it is still good law. It checks that the authority exists.
- Statutes and regulations are not checked. They are marked "[UNVERIFIED: not checked]". Open the official text.
- CourtListener covers US case law. Other countries are not covered.
- Your case text goes to the AI provider you choose. Do not share what you cannot risk sharing.

## Tests

```
python -m unittest
```
