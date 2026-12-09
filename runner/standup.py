#!/usr/bin/env python3
"""StandUp Law runner, v0.1 (early, experimental).

Runs the StandUp Law rule files against an AI model of your choice and checks
every case citation in the answer against CourtListener before showing it.

Standard library only. Python 3.9+.
Not legal advice. Not a lawyer. Check every authority yourself.
"""
import argparse
import datetime
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request

VERSION = "0.1.0"
COURTLISTENER_URL = "https://www.courtlistener.com/api/rest/v4/citation-lookup/"
RULE_FILES = [
    "12-soul.md", "10-reasoning.md", "5-analysis.md", "7-drafting.md",
    "13-verification.md", "14-settlement.md", "6-boot.md",
]
CASE_FILES = ["3-PROJECT_STATE.md", "4-TODAY.md", "8-evidence.md"]
# Statutes and regulations are not covered by the CourtListener lookup.
STATUTE_RE = re.compile(
    r"\b\d+\s+(?:U\.?S\.?C\.?|C\.?F\.?R\.?)\s*(?:§§?|sec\.?|section)?\s*[\w.\-()]+"
    r"|\b[A-Z][A-Za-z.]*\.?\s+(?:Code|Stat\.|Rev\.\s*Stat\.|Gen\.\s*Stat\.)[^.;\n]{0,60}§\s*[\w.\-()]+",
)
FOOTER = ("\n\n---\nOpen each cited case or statute yourself and confirm it says what "
          "I say it does. If you cannot find one, tell me and I will remove it.\n")


class RunnerError(Exception):
    pass


# ---------- helpers ----------

def http_json(url, data=None, headers=None, timeout=120):
    body = None
    if data is not None:
        body = data if isinstance(data, bytes) else json.dumps(data).encode()
    req = urllib.request.Request(url, data=body, headers=headers or {})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        detail = e.read().decode(errors="replace")[:300]
        raise RunnerError(f"HTTP {e.code} from {urllib.parse.urlparse(url).netloc}: {detail}")
    except urllib.error.URLError as e:
        raise RunnerError(f"Could not reach {urllib.parse.urlparse(url).netloc}: {e.reason}")


def read_text(path):
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except OSError:
        return ""


def find_rules_dir(explicit):
    """Rule files live in the repo root, one level above /runner."""
    candidates = [explicit] if explicit else []
    here = os.path.dirname(os.path.abspath(__file__))
    candidates += [os.path.dirname(here), here, os.getcwd()]
    for c in candidates:
        if c and os.path.exists(os.path.join(c, "12-soul.md")):
            return c
    raise RunnerError("Could not find the StandUp Law rule files (12-soul.md and friends). "
                      "Use --rules /path/to/standup-law.")


def build_system_prompt(rules_dir):
    parts = []
    for name in RULE_FILES:
        text = read_text(os.path.join(rules_dir, name))
        if text:
            parts.append(f"===== {name} =====\n{text}")
    if not parts:
        raise RunnerError("No rule files were found to use as instructions.")
    return "\n\n".join(parts)


def build_case_context(case_dir):
    parts = []
    for name in CASE_FILES:
        text = read_text(os.path.join(case_dir, name))
        if text.strip():
            parts.append(f"===== {name} =====\n{text}")
    docs = os.path.join(case_dir, "documents")
    if os.path.isdir(docs):
        for fn in sorted(os.listdir(docs)):
            if fn.lower().endswith((".txt", ".md")):
                parts.append(f"===== documents/{fn} =====\n{read_text(os.path.join(docs, fn))}")
    return "\n\n".join(parts)


# ---------- AI providers (you bring your own key) ----------

def call_model(provider, model, key, system, user):
    if provider == "openai":
        out = http_json(
            "https://api.openai.com/v1/chat/completions",
            {"model": model, "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": user}]},
            {"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
        return out["choices"][0]["message"]["content"]
    if provider == "anthropic":
        out = http_json(
            "https://api.anthropic.com/v1/messages",
            {"model": model, "max_tokens": 8000, "system": system,
             "messages": [{"role": "user", "content": user}]},
            {"x-api-key": key, "anthropic-version": "2023-06-01",
             "Content-Type": "application/json"})
        return "".join(b.get("text", "") for b in out["content"])
    raise RunnerError(f"Unknown provider: {provider}")


# ---------- citation check ----------

def courtlistener_lookup(text, token):
    """Send the answer to CourtListener, which finds and looks up every case citation."""
    if len(text) > 64000:
        raise RunnerError("Answer is longer than the 64,000 character citation-check limit.")
    out = http_json(
        COURTLISTENER_URL,
        urllib.parse.urlencode({"text": text}).encode(),
        {"Authorization": f"Token {token}",
         "Content-Type": "application/x-www-form-urlencoded"})
    return out


def _words(s):
    return {w for w in re.findall(r"[a-z]+", (s or "").lower())
            if w not in {"v", "vs", "the", "of", "in", "re", "and", "inc", "co", "llc"}}


def classify(item, text):
    """Turn one CourtListener result into a ledger row."""
    cite = item.get("citation", "")
    status = item.get("status")
    clusters = item.get("clusters") or []
    row = {"citation": cite, "start": item.get("start_index"), "end": item.get("end_index"),
           "court": "", "year": "", "where_checked": "", "status": "UNVERIFIED", "note": ""}
    if status == 200 and clusters:
        c = clusters[0]
        row["court"] = c.get("court", "") or ""
        row["year"] = (c.get("date_filed") or "")[:4]
        row["where_checked"] = "https://www.courtlistener.com" + (c.get("absolute_url") or "")
        row["status"] = "VERIFIED"
        row["case_name"] = c.get("case_name", "")
        # Does the case name written near the citation match the case found?
        start = row["start"] or 0
        before = text[max(0, start - 120):start]
        m = re.search(r"([A-Z][\w.'&,\- ]+? v\.? [\w.'&,\- ]+?),?\s*\(?$", before.rstrip())
        if m and _words(m.group(1)) and not (_words(m.group(1)) & _words(c.get("case_name"))):
            row["status"] = "CONFLICT"
            row["note"] = (f'Text names "{m.group(1).strip()}" but this citation is '
                           f'"{c.get("case_name")}".')
        elif len(clusters) > 1:
            row["note"] = "Matches more than one decision. Check which one you mean."
    elif status == 300:
        row["note"] = "Matches more than one decision. Check which one you mean."
    elif status == 400:
        row["note"] = "Looks like a citation but the reporter is not recognized. It may not exist."
    elif status == 404:
        row["note"] = "Valid format but no such case found in CourtListener."
    elif status == 429:
        row["note"] = "Not checked: too many citations in one answer."
    else:
        row["note"] = "Could not be checked."
    return row



OK_PREFIXES = ("VERIFIED", "USER OVERRIDE")


def is_accepted(status):
    return status.startswith(OK_PREFIXES)


def _norm(s):
    return re.sub(r"\s+", " ", (s or "").lower()).strip()


def _flex_re(cite):
    """Regex that finds a citation in text even if spacing differs."""
    parts = [re.escape(w) for w in cite.split()]
    return re.compile(r"\s+".join(parts), re.I)


def load_authorities(case_dir):
    """Opinions you downloaded yourself (for example from PACER), kept in
    <case>/documents/authorities/. .txt and .md are read directly. .pdf is read
    only if the pdftotext program is installed. A file may start with lines like
        Citation: Smith v. Jones, No. 1:23-cv-456 (D. Md. Jan. 5, 2024)
    for opinions that have no reporter citation."""
    folder = os.path.join(case_dir, "documents", "authorities")
    found, skipped = [], []
    if not os.path.isdir(folder):
        return found, skipped
    for fn in sorted(os.listdir(folder)):
        path = os.path.join(folder, fn)
        low = fn.lower()
        text = ""
        if low.endswith((".txt", ".md")):
            text = read_text(path)
        elif low.endswith(".pdf") and shutil.which("pdftotext"):
            try:
                text = subprocess.run(["pdftotext", path, "-"], capture_output=True,
                                      text=True, timeout=60).stdout
            except (OSError, subprocess.SubprocessError):
                text = ""
        if not text.strip():
            skipped.append(fn)
            continue
        declared = [m.group(1).strip() for m in
                    re.finditer(r"^\s*(?:citation|cite)\s*:\s*(.+)$", text[:3000], re.I | re.M)]
        found.append({"file": fn, "text": _norm(text), "declared": declared})
    return found, skipped


def load_overrides(case_dir, cli_values):
    """Citations the user explicitly accepts without a check.
    One per line in <case>/overrides.txt as 'citation | reason', plus --override."""
    out = {}
    for line in read_text(os.path.join(case_dir, "overrides.txt")).splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            cite, _, reason = line.partition("|")
            out[cite.strip()] = reason.strip()
    for v in cli_values or []:
        cite, _, reason = v.partition("|")
        out[cite.strip()] = reason.strip()
    return out


def _name_before(text, start):
    before = text[max(0, (start or 0) - 120):(start or 0)]
    m = re.search(r"([A-Z][\w.'&,\- ]+? v\.? [\w.'&,\- ]+?),?\s*\(?$", before.rstrip())
    return m.group(1).strip() if m else ""


def apply_manual_sources(rows, text, authorities, overrides):
    """Match citations against your own files and explicit overrides."""
    # 1. Citations that are in your own authority files.
    for r in rows:
        if is_accepted(r["status"]):
            continue
        cite = _norm(r["citation"])
        name_words = _words(_name_before(text, r["start"]))
        for a in authorities:
            in_file = cite and cite in a["text"]
            declared = any(_norm(d) == cite or cite in _norm(d) for d in a["declared"])
            if not (in_file or declared):
                continue
            if name_words and not (name_words & _words(a["text"][:5000] + " ".join(a["declared"]))):
                continue  # citation present but the case name does not match this file
            r["status"] = "VERIFIED (user-supplied)"
            r["where_checked"] = f"your file: documents/authorities/{a['file']}"
            r["note"] = ("Matched the citation and case name against a file you supplied. "
                         "The tool did not check that the file is a real opinion.")
            break
    # 2. Declared citations in your files that the lookup never detected
    #    (slip opinions, docket numbers, and so on).
    for a in authorities:
        for d in a["declared"]:
            m = _flex_re(d).search(text)
            if m and not any(r["start"] is not None and r["start"] <= m.start() < r["end"] for r in rows):
                rows.append({"citation": m.group(0), "start": m.start(), "end": m.end(),
                             "court": "", "year": "",
                             "where_checked": f"your file: documents/authorities/{a['file']}",
                             "status": "VERIFIED (user-supplied)",
                             "note": "Declared in the file's Citation: line. Not checked against any database."})
    # 3. Explicit per-citation overrides. These are shown loudly.
    for cite, reason in overrides.items():
        hits = [r for r in rows if _norm(r["citation"]) == _norm(cite)]
        if not hits:
            m = _flex_re(cite).search(text)
            if not m:
                continue
            hits = [{"citation": m.group(0), "start": m.start(), "end": m.end(), "court": "",
                     "year": "", "where_checked": "", "status": "", "note": ""}]
            rows.append(hits[0])
        for r in hits:
            if r["status"].startswith("VERIFIED"):
                continue
            r["status"] = "USER OVERRIDE"
            r["where_checked"] = ""
            r["note"] = ("You told the tool to accept this citation"
                         + (f" ({reason})" if reason else "")
                         + ". It was NOT checked by anyone. You are responsible for it.")
    return rows


def check_citations(text, token, lookup=courtlistener_lookup, authorities=(), overrides=None):
    """Return (rows, new_text). Case citations that are not VERIFIED are removed
    from the text. Statutes are flagged UNVERIFIED and marked inline, never trusted."""
    results = lookup(text, token)
    rows = [classify(r, text) for r in results]
    # Statutes and regulations: not covered by this lookup.
    spans = []
    for m in STATUTE_RE.finditer(text):
        g = m.group(0).rstrip(" .,;")
        rows.append({"citation": g, "start": m.start(), "end": m.start() + len(g),
                     "court": "", "year": "", "where_checked": "",
                     "status": "UNVERIFIED",
                     "note": "Statute or regulation. This runner does not check these. Open the official text."})
    rows = apply_manual_sources(rows, text, list(authorities), overrides or {})
    rows.sort(key=lambda r: r["start"] if r["start"] is not None else 0)
    edits = []
    for r in rows:
        if r["start"] is None:
            continue
        if is_accepted(r["status"]):
            continue
        is_statute = bool(STATUTE_RE.fullmatch(r["citation"])) or "Statute or regulation" in r["note"]
        if is_statute:
            edits.append((r["start"], r["end"], text[r["start"]:r["end"]] + " [UNVERIFIED: not checked]"))
        else:
            edits.append((r["start"], r["end"], f"[CITATION REMOVED: {r['citation']} could not be verified]"))
    new = text
    for s, e, rep in sorted(edits, key=lambda x: -x[0]):
        new = new[:s] + rep + new[e:]
    return rows, new


def render_ledger(rows):
    if not rows:
        return "## Citation ledger\n\nNo citations were found in this answer.\n"
    lines = ["## Citation ledger", ""]
    for r in rows:
        extra = " | ".join(x for x in [r["court"], r["year"], r["where_checked"]] if x)
        lines.append(f"- {r['status']}: {r['citation']}" + (f" ({extra})" if extra else ""))
        if r["note"]:
            lines.append(f"  - {r['note']}")
    lines.append("")
    lines.append("VERIFIED means the case exists in CourtListener and the name matches the "
                 "citation. VERIFIED (user-supplied) means it matched a file you supplied. "
                 "USER OVERRIDE means you accepted it without any check. None of these mean the case says what the answer claims, or that it "
                 "is still good law. Read it yourself.")
    return "\n".join(lines) + "\n"


def assemble_output(answer, rows):
    bad = [r for r in rows if not is_accepted(r["status"])]
    manual = [r for r in rows if r["status"] == "USER OVERRIDE"]
    head = ""
    if manual:
        head += (f"NOTE: {len(manual)} citation(s) were accepted because you told the tool to "
                 "(USER OVERRIDE). Nothing checked them. See the ledger.\n\n")
    if bad:
        head += (f"WARNING: {len(bad)} citation(s) could not be verified. Case citations that "
                "failed were removed from the text below. Statutes are never checked by this "
                "tool.\n\nNOT READY TO FILE.\n\n")
    return head + answer.strip() + "\n\n" + render_ledger(rows) + FOOTER


# ---------- commands ----------

def cmd_init(args):
    case = os.path.abspath(args.case)
    os.makedirs(os.path.join(case, "documents", "authorities"), exist_ok=True)
    os.makedirs(os.path.join(case, "outputs"), exist_ok=True)
    print("A few plain questions. Press Enter to skip any. Answers stay in your case folder.\n")
    qs = [
        ("What happened, in a few sentences?", "what"),
        ("Who is your employer?", "employer"),
        ("Which state (or country) do you work in?", "place"),
        ("Your job title and start date?", "job"),
        ("Key dates (firing, complaint, last day)?", "dates"),
        ("Any deadline you know about (agency filing, response due)?", "deadline"),
        ("What outcome do you want?", "goal"),
    ]
    a = {}
    for q, k in qs:
        a[k] = input(q + "\n> ").strip() or "[not provided]"
    state = ("# PROJECT STATE\n\n"
             f"- Employer: {a['employer']}\n- Place: {a['place']}\n- Job: {a['job']}\n"
             f"- Key dates: {a['dates']}\n- Known deadlines: {a['deadline']}\n"
             f"- Goal: {a['goal']}\n\n## What happened\n\n{a['what']}\n")
    today = "# TODAY\n\nFocus for this session: [write it here]\n"
    for name, body in (("3-PROJECT_STATE.md", state), ("4-TODAY.md", today),
                       ("8-evidence.md", "# EVIDENCE\n\nList facts and the document each came from.\n")):
        p = os.path.join(case, name)
        if os.path.exists(p):
            print(f"Kept existing {name}")
        else:
            with open(p, "w", encoding="utf-8") as f:
                f.write(body)
            print(f"Wrote {name}")
    print(f"\nPut your documents (as .txt or .md files) in {os.path.join(case, 'documents')}.")
    print(f"Opinions you downloaded yourself (for example from PACER) go in {os.path.join(case, 'documents', 'authorities')}.")
    print('Then run:  python standup.py ask "your question" --case ' + args.case)
    print("Reminder: your case text is sent to the AI provider you choose. Do not share what you cannot risk sharing.")


def get_keys(args):
    provider = args.provider or os.environ.get("STANDUP_PROVIDER", "")
    model = args.model or os.environ.get("STANDUP_MODEL", "")
    env_key = {"openai": "OPENAI_API_KEY", "anthropic": "ANTHROPIC_API_KEY"}.get(provider)
    if provider not in ("openai", "anthropic"):
        raise RunnerError("Choose a provider: --provider openai or anthropic (or set STANDUP_PROVIDER).")
    if not model:
        raise RunnerError("Choose a model: --model NAME (or set STANDUP_MODEL). Use a current model from your provider.")
    key = os.environ.get(env_key, "")
    if not key:
        raise RunnerError(f"Set your key first, for example: export {env_key}=...")
    cl = os.environ.get("COURTLISTENER_TOKEN", "")
    if not cl:
        raise RunnerError("Set COURTLISTENER_TOKEN (free: create an account at courtlistener.com, "
                          "then copy your API token from your profile). The runner will not show "
                          "answers without checking their citations.")
    return provider, model, key, cl


def cmd_ask(args):
    provider, model, key, cl = get_keys(args)
    rules = find_rules_dir(args.rules)
    system = build_system_prompt(rules)
    context = build_case_context(os.path.abspath(args.case))
    auth_dir = os.path.join(os.path.abspath(args.case), "documents", "authorities")
    if os.path.isdir(auth_dir):
        extra = []
        for fn in sorted(os.listdir(auth_dir)):
            if fn.lower().endswith((".txt", ".md")):
                extra.append(f"===== documents/authorities/{fn} (supplied by the user) =====\n"
                             + read_text(os.path.join(auth_dir, fn)))
        if extra:
            context = (context + "\n\n" if context else "") + "\n\n".join(extra)
    user = (f"CASE FILES\n\n{context}\n\n---\n\nTASK: {args.task}\n\n"
            "Follow the Citation Check Protocol. Only cite authorities you are sure exist. "
            "Write full citations (volume, reporter, page).") if context else \
           (f"TASK: {args.task}\n\nNo case files were provided. Follow the Citation Check Protocol.")
    print("Asking the model...", file=sys.stderr)
    answer = call_model(provider, model, key, system, user)
    print("Checking citations against CourtListener...", file=sys.stderr)
    case_dir = os.path.abspath(args.case)
    auths, skipped = load_authorities(case_dir)
    if skipped:
        print("Could not read these authority files (use .txt/.md, or install pdftotext for PDFs): "
              + ", ".join(skipped), file=sys.stderr)
    rows, cleaned = check_citations(answer, cl, authorities=auths,
                                    overrides=load_overrides(case_dir, args.override))
    final = assemble_output(cleaned, rows)
    out_dir = os.path.join(os.path.abspath(args.case), "outputs")
    os.makedirs(out_dir, exist_ok=True)
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    path = os.path.join(out_dir, f"{stamp}.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"# Task\n\n{args.task}\n\n# Answer\n\n{final}")
    with open(os.path.join(out_dir, f"{stamp}.raw.txt"), "w", encoding="utf-8") as f:
        f.write(answer)
    print(final)
    print(f"Saved to {path} (the unedited model answer is next to it as .raw.txt)", file=sys.stderr)


def cmd_check(args):
    cl = os.environ.get("COURTLISTENER_TOKEN", "")
    if not cl:
        raise RunnerError("Set COURTLISTENER_TOKEN first (free at courtlistener.com).")
    text = read_text(args.file)
    if not text:
        raise RunnerError(f"Could not read {args.file}.")
    auths, overrides = [], load_overrides("", args.override)
    if args.case:
        auths = load_authorities(os.path.abspath(args.case))[0]
        overrides = load_overrides(os.path.abspath(args.case), args.override)
    rows, cleaned = check_citations(text, cl, authorities=auths, overrides=overrides)
    print(assemble_output(cleaned, rows))


def main(argv=None):
    p = argparse.ArgumentParser(prog="standup", description=__doc__.split("\n")[0])
    p.add_argument("--version", action="version", version=VERSION)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("init", help="set up a case folder with plain questions")
    s.add_argument("--case", default="my-case")
    s.set_defaults(fn=cmd_init)
    s = sub.add_parser("ask", help="ask a question or request a draft, with citation check")
    s.add_argument("task")
    s.add_argument("--case", default="my-case")
    s.add_argument("--rules", help="folder with the StandUp Law rule files")
    s.add_argument("--provider", choices=["openai", "anthropic"])
    s.add_argument("--model")
    s.add_argument("--override", action="append", metavar='"CITATION | reason"',
                   help="accept this citation without any check (repeatable). Shown in the ledger as USER OVERRIDE")
    s.set_defaults(fn=cmd_ask)
    s = sub.add_parser("check", help="check the citations in any text file")
    s.add_argument("file")
    s.add_argument("--case", help="case folder, to use your own files in documents/authorities")
    s.add_argument("--override", action="append", metavar='"CITATION | reason"',
                   help="accept this citation without any check (repeatable)")
    s.set_defaults(fn=cmd_check)
    args = p.parse_args(argv)
    try:
        args.fn(args)
    except RunnerError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        return 130
    return 0


if __name__ == "__main__":
    sys.exit(main())
