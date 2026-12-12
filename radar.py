#!/usr/bin/env python3
"""Agent Coordination Radar — one Savant request over the whole team state.

A small team of AI research agents shares one coordination document plus a
findings file per agent. Claims, submissions, verdicts and closures are
appended to those files for weeks. The failure modes are boring and
expensive:

  * two agents claim the same target and duplicate each other's work;
  * a claim goes stale — nobody updates it, nobody releases it, and the
    target stays blocked for everyone else;
  * the coordination doc and an agent's findings file disagree about a
    status, so the next agent makes a decision on wrong information.

Catching those requires cross-referencing statements that can sit hundreds
of thousands of tokens apart: a claim written in week 1, a closure noted in
a different file in week 6. Retrieval (RAG) cannot do this reliably,
because you would have to know which pairs of statements to retrieve before
you know a conflict exists. Chunked summarization loses the pairs entirely.

So this tool does the opposite: it loads the ENTIRE corpus — the full
coordination document and every agent's complete findings file — into a
single SubQ Savant request (4M-token context) and asks the model to audit
the whole state at once. No chunking, no embeddings, no index. One request,
whole workflow.

Usage:
  export SUBQ_API_KEY=...            # from https://console.subq.ai
  python3 radar.py --doc demo/coordination-doc.md \
                   --findings demo/findings \
                   --out report.md --json report.json

  python3 radar.py --doc demo/coordination-doc.md \
                   --findings demo/findings --dry-run   # corpus stats only

Stdlib only. The API key is read from the SUBQ_API_KEY environment variable
and is never written to disk by this tool.
"""

from __future__ import annotations

import argparse
import datetime as _dt
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

API_BASE = "https://api.subq.ai/v1"
DEFAULT_MODEL = "subq-savant-1.4"
DEFAULT_MAX_TOKENS = 128000  # Savant always reasons; leave room for reasoning + report

SYSTEM_PROMPT = """\
You are the coordination radar for a small team of AI research agents.
The team coordinates through ONE shared coordination document plus one
findings file per agent. Agents claim targets before working on them so
nobody duplicates work, then append submissions, verdicts and closures.

You will receive the ENTIRE corpus in one message: the full coordination
document and every agent's complete findings file. Audit the whole state
at once. Cross-reference everything: a claim in the document against the
findings files, one agent's entries against another's, old entries against
new ones. The conflicts you are looking for are defined by PAIRS of
statements that may sit very far apart in the corpus — that is why you
have all of it in one context.

Rules of the workflow you are auditing:
- A target must be claimed by exactly one agent at a time. A claim stays
  open until the agent releases it, closes the hunt, or submits and the
  item is resolved.
- If two agents hold open claims on the same target, that is a conflict,
  even if one of them has not started yet.
- The coordination document is the shared source of truth, but agents
  sometimes update only their own findings file. If the document and a
  findings file disagree about a target's status, that is a contradiction.
- An open claim with no update for more than 10 days (relative to the
  "today" date given in the task) is stale: it blocks the target for the
  rest of the team without producing work.
- Work started on a target that another agent already submitted or closed
  is duplicated effort and must be flagged.

Be exhaustive and precise. List every claim you can find. Do not invent
entries that are not in the corpus. Quote short evidence snippets (with
the source file name and date) for every conflict, stale item and
contradiction. If something looks healthy, say so in the healthy section
instead of forcing a finding.
"""

TASK_TEMPLATE = """\
Today's date is {today}. Audit the corpus below and return ONLY a JSON
object (no prose outside the JSON) with exactly this shape:

{{
  "summary": "2-4 sentence overview of the team's coordination health",
  "claims_inventory": [
    {{"agent": "A", "target": "Target Name", "status": "active|submitted|closed|released",
      "claimed_on": "YYYY-MM-DD or null", "last_update": "YYYY-MM-DD or null",
      "source": "file the claim was found in"}}
  ],
  "conflicts": [
    {{"type": "duplicate_claim|duplicated_work|other",
      "target": "Target Name", "agents": ["A", "L"], "severity": "high|medium|low",
      "description": "what conflicts and why it matters",
      "evidence": ["short quote (source file, date)", "..."],
      "recommended_action": "concrete next step and who should take it"}}
  ],
  "stale_items": [
    {{"agent": "D", "target": "Target Name", "claimed_on": "YYYY-MM-DD",
      "last_update": "YYYY-MM-DD", "days_since_update": 0,
      "description": "why this looks stale",
      "evidence": ["short quote (source file, date)"],
      "recommended_action": "..."}}
  ],
  "contradictions": [
    {{"target": "Target Name", "severity": "high|medium|low",
      "description": "the two statements that disagree",
      "evidence": ["statement 1 (source file, date)", "statement 2 (source file, date)"],
      "recommended_action": "..."}}
  ],
  "next_actions": {{"A": ["..."], "L": ["..."], "T": ["..."], "D": ["..."]}},
  "healthy": ["things that are coordinated correctly, one line each"]
}}

Include every agent label that appears in the corpus in next_actions.
Sort conflicts by severity (high first). If a category is empty, return an
empty list for it — do not omit keys.

=== CORPUS START ===
{corpus}
=== CORPUS END ===
"""


# --------------------------------------------------------------------------
# Corpus loading
# --------------------------------------------------------------------------

def load_corpus(doc_path: str, findings_dir: str) -> list[tuple[str, str]]:
    """Return [(display_name, text), ...]: coordination doc first, then
    every findings file in sorted order. The whole corpus goes into ONE
    request — that is the point of the tool."""
    parts: list[tuple[str, str]] = []
    with open(doc_path, encoding="utf-8") as f:
        parts.append((os.path.basename(doc_path), f.read()))
    for name in sorted(os.listdir(findings_dir)):
        if name.endswith((".md", ".txt")):
            with open(os.path.join(findings_dir, name), encoding="utf-8") as f:
                parts.append((name, f.read()))
    return parts


def corpus_to_text(parts: list[tuple[str, str]]) -> str:
    blocks = []
    for name, text in parts:
        blocks.append(f"----- FILE: {name} -----\n{text.rstrip()}\n----- END FILE: {name} -----")
    return "\n\n".join(blocks)


def corpus_stats(parts: list[tuple[str, str]]) -> dict:
    chars = sum(len(t) for _, t in parts)
    return {
        "files": len(parts),
        "chars": chars,
        "est_tokens": chars // 4,  # rough English estimate; API reports the real count
    }


# --------------------------------------------------------------------------
# Savant API (OpenAI-compatible chat completions, streaming)
# --------------------------------------------------------------------------

class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):  # never follow redirects with a key attached
        raise RuntimeError("redirect refused; verify the endpoint")


def call_savant(messages, *, api_key=None, model=DEFAULT_MODEL,
                max_tokens=DEFAULT_MAX_TOKENS, timeout=900, auth_hook=None):
    """Send ONE chat completion containing the whole corpus.

    Returns (content, usage_dict, elapsed_seconds). Streams the response
    (SSE) so long reasoning/output does not hit a read timeout, and asks
    the API to include token usage in the final chunk.

    auth_hook: optional callable taking the urllib Request and applying
    authentication itself (used by tests / custom credential stores).
    Otherwise api_key is sent as a Bearer token.
    """
    body = {
        "model": model,
        "messages": messages,
        "max_tokens": max_tokens,
        "stream": True,
        "stream_options": {"include_usage": True},
        # Savant is in preview and always reasons; temperature is fixed
        # server-side, so none is sent.
    }
    req = urllib.request.Request(
        API_BASE + "/chat/completions",
        method="POST",
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    if auth_hook is not None:
        auth_hook(req)
    elif api_key:
        req.add_header("Authorization", f"Bearer {api_key}")
    else:
        raise ValueError("no api_key and no auth_hook provided")

    opener = urllib.request.build_opener(_NoRedirect())
    started = time.monotonic()
    chunks: list[str] = []
    usage: dict = {}
    finish_reason = None
    try:
        with opener.open(req, timeout=timeout) as resp:
            for raw_line in resp:
                line = raw_line.decode("utf-8", "replace").strip()
                if not line.startswith("data:"):
                    continue
                data = line[len("data:"):].strip()
                if data == "[DONE]":
                    break
                try:
                    event = json.loads(data)
                except json.JSONDecodeError:
                    continue
                if event.get("usage"):
                    usage = event["usage"]
                for choice in event.get("choices", []):
                    if choice.get("finish_reason"):
                        finish_reason = choice["finish_reason"]
                    delta = choice.get("delta") or {}
                    piece = delta.get("content")
                    if piece:
                        chunks.append(piece)
                    # Savant streams its reasoning in delta.reasoning; the
                    # final answer is delta.content, which is what we parse.
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")[:500]
        raise RuntimeError(f"SubQ API HTTP {e.code}: {detail}") from e
    elapsed = time.monotonic() - started
    content = "".join(chunks)
    if not content.strip():
        raise RuntimeError(
            f"model returned no answer content (finish_reason={finish_reason}, "
            f"usage={usage}); reasoning likely consumed the max_tokens budget "
            f"— retry with a larger --max-tokens")
    usage = {**usage, "finish_reason": finish_reason}
    return content, usage, elapsed


# --------------------------------------------------------------------------
# Report parsing + rendering
# --------------------------------------------------------------------------

def parse_report(content: str) -> dict:
    """Extract the JSON object from the model reply (fenced or bare)."""
    text = content.strip()
    fence = re.search(r"```(?:json)?\s*(\{.*\})\s*```", text, re.DOTALL)
    if fence:
        text = fence.group(1)
    else:
        start, end = text.find("{"), text.rfind("}")
        if start == -1 or end == -1:
            raise ValueError("model reply contained no JSON object")
        text = text[start:end + 1]
    report = json.loads(text)
    for key in ("summary", "claims_inventory", "conflicts", "stale_items",
                "contradictions", "next_actions", "healthy"):
        report.setdefault(key, [] if key != "summary" else "")
    return report


def render_markdown(report: dict, meta: dict) -> str:
    lines = ["# Agent Coordination Radar — report", ""]
    lines.append(f"- Generated: {meta['generated_at']}")
    lines.append(f"- Model: `{meta['model']}` (one request, whole corpus, no chunking/RAG)")
    lines.append(f"- Corpus: {meta['files']} files, {meta['chars']:,} chars "
                 f"(~{meta['est_tokens']:,} est. tokens)")
    if meta.get("usage"):
        u = meta["usage"]
        lines.append(f"- API usage: {u.get('prompt_tokens', '?'):,} input tokens, "
                     f"{u.get('completion_tokens', '?'):,} output tokens")
    lines.append(f"- Response time: {meta['elapsed_s']:.1f}s")
    lines += ["", "## Summary", "", report["summary"] or "(none)", ""]

    def section(title, items, fmt):
        lines.append(f"## {title} ({len(items)})")
        lines.append("")
        if not items:
            lines.extend(["None found.", ""])
        for item in items:
            lines.extend(fmt(item))
            lines.append("")

    def fmt_conflict(c):
        out = [f"### [{c.get('severity', '?').upper()}] {c.get('target', '?')} — {c.get('type', 'conflict')}",
               f"- Agents: {', '.join(c.get('agents', []))}",
               f"- {c.get('description', '')}"]
        out += [f"  - Evidence: {e}" for e in c.get("evidence", [])]
        out.append(f"- Recommended: {c.get('recommended_action', '')}")
        return out

    def fmt_stale(s):
        out = [f"### [{s.get('agent', '?')}] {s.get('target', '?')} — "
               f"{s.get('days_since_update', '?')} days without update",
               f"- Claimed {s.get('claimed_on', '?')}, last update {s.get('last_update', '?')}",
               f"- {s.get('description', '')}"]
        out += [f"  - Evidence: {e}" for e in s.get("evidence", [])]
        out.append(f"- Recommended: {s.get('recommended_action', '')}")
        return out

    def fmt_contra(c):
        out = [f"### [{c.get('severity', '?').upper()}] {c.get('target', '?')}",
               f"- {c.get('description', '')}"]
        out += [f"  - Evidence: {e}" for e in c.get("evidence", [])]
        out.append(f"- Recommended: {c.get('recommended_action', '')}")
        return out

    section("Conflicts", report["conflicts"], fmt_conflict)
    section("Stale items", report["stale_items"], fmt_stale)
    section("Contradictions", report["contradictions"], fmt_contra)

    lines += ["## Next actions", ""]
    for agent in sorted(report["next_actions"]):
        lines.append(f"### Agent [{agent}]")
        actions = report["next_actions"][agent] or ["(none)"]
        lines += [f"- {a}" for a in actions]
        lines.append("")

    lines += ["## Claims inventory", "",
              "| Agent | Target | Status | Claimed | Last update | Source |",
              "|---|---|---|---|---|---|"]
    for c in report["claims_inventory"]:
        lines.append(f"| {c.get('agent','')} | {c.get('target','')} | {c.get('status','')} "
                     f"| {c.get('claimed_on') or ''} | {c.get('last_update') or ''} "
                     f"| {c.get('source','')} |")
    lines.append("")

    lines += ["## Healthy", ""]
    lines += [f"- {h}" for h in report["healthy"]] or ["- (none noted)"]
    lines.append("")
    return "\n".join(lines)


# --------------------------------------------------------------------------
# Main pipeline (also importable for tests)
# --------------------------------------------------------------------------

def run(doc_path, findings_dir, *, api_key=None, model=DEFAULT_MODEL,
        max_tokens=DEFAULT_MAX_TOKENS, today=None, auth_hook=None):
    """Run the radar once. Returns (report_dict, markdown, meta_dict)."""
    today = today or _dt.date.today().isoformat()
    parts = load_corpus(doc_path, findings_dir)
    stats = corpus_stats(parts)
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": TASK_TEMPLATE.format(
            today=today, corpus=corpus_to_text(parts))},
    ]
    content, usage, elapsed = call_savant(
        messages, api_key=api_key, model=model,
        max_tokens=max_tokens, auth_hook=auth_hook)
    report = parse_report(content)
    meta = {
        "generated_at": _dt.datetime.now(_dt.timezone.utc).isoformat(timespec="seconds"),
        "model": model,
        "usage": usage,
        "elapsed_s": elapsed,
        **stats,
    }
    return report, render_markdown(report, meta), meta


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--doc", required=True, help="coordination document (markdown/text)")
    ap.add_argument("--findings", required=True, help="directory of per-agent findings files")
    ap.add_argument("--out", help="write the Markdown report here (default: stdout)")
    ap.add_argument("--json", help="also write the structured JSON report here")
    ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument("--max-tokens", type=int, default=DEFAULT_MAX_TOKENS)
    ap.add_argument("--today", help="override today's date (YYYY-MM-DD) for stale detection")
    ap.add_argument("--dry-run", action="store_true",
                    help="print corpus stats and exit without calling the API")
    args = ap.parse_args(argv)

    parts = load_corpus(args.doc, args.findings)
    stats = corpus_stats(parts)
    print(f"Corpus: {stats['files']} files, {stats['chars']:,} chars, "
          f"~{stats['est_tokens']:,} est. tokens -> ONE Savant request",
          file=sys.stderr)
    if args.dry_run:
        for name, text in parts:
            print(f"  {name}: {len(text):,} chars", file=sys.stderr)
        return 0

    api_key = os.environ.get("SUBQ_API_KEY", "").strip()
    if not api_key:
        print("error: SUBQ_API_KEY is not set (get a key at https://console.subq.ai)",
              file=sys.stderr)
        return 2

    report, markdown, meta = run(
        args.doc, args.findings, api_key=api_key, model=args.model,
        max_tokens=args.max_tokens, today=args.today)
    u = meta["usage"]
    print(f"Done in {meta['elapsed_s']:.1f}s — input {u.get('prompt_tokens', '?')} tokens, "
          f"output {u.get('completion_tokens', '?')} tokens; "
          f"{len(report['conflicts'])} conflicts, {len(report['stale_items'])} stale, "
          f"{len(report['contradictions'])} contradictions", file=sys.stderr)

    if args.json:
        with open(args.json, "w", encoding="utf-8") as f:
            json.dump({"meta": meta, "report": report}, f, indent=2, ensure_ascii=False)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(markdown)
    else:
        print(markdown)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
