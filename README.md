# Agent Coordination Radar

**One SubQ Savant request over your multi-agent team's entire shared state —
no chunking, no RAG — to catch duplicate claims, stale work and
contradictory statuses before they waste a day.**

Built for the [SubQ Contextmaxxing Competition](https://subq.ai/contextmax)
(Best Agent Workflow) with [SubQ Savant](https://subq.ai) (`subq-savant-1.4`,
4M-token context).

## The problem

I run four AI research agents in parallel. They coordinate the way a lot of
small teams do: **one shared coordination document** (claims, submissions,
verdicts, closures appended for weeks) plus **one findings file per agent**.

It works — until it doesn't:

- Two agents claim the same target on the same morning and duplicate each
  other's work. (This actually happened to us: one agent claimed a target
  while blocked on a payment decision; another agent claimed it hours
  later. Neither saw the other's claim in time.)
- A claim goes stale: an agent parks a target "waiting for a test tenant"
  and never comes back. The claim still blocks everyone else.
- The shared doc and an agent's findings file disagree about a status, so
  the next agent skips a free target — or re-hunts a submitted one.

Every one of these failures is a **pair of statements far apart in the
corpus**: a claim in week 1 vs. a closure in week 6, an entry in the shared
doc vs. a line in one agent's findings. That shape is exactly what the
usual tooling handles worst:

- **RAG / retrieval** has to decide what to fetch before it knows a
  conflict exists. You cannot query for "the two entries that contradict
  each other" — contradiction is a relation, not a topic.
- **Chunked summarization** compresses each file separately and loses the
  cross-references that define the problem.
- **Keyword grep** finds mentions, not meaning: it cannot tell an open
  claim from a released one, or a stale "waiting" from a fresh one.

## The idea: put the whole workflow in one request

Savant reads **4M tokens in a single request** at $0.10/1M input tokens.
A coordination doc plus four findings files — weeks of append-only logs —
is nowhere near that. So the radar does the simplest possible thing:

1. Load the **entire** coordination document and **every** agent's
   complete findings file.
2. Send all of it, verbatim, in **one** Savant chat completion, with a
   system prompt that defines the coordination protocol (one open claim
   per target, stale = no update in >10 days, doc vs. findings must agree).
3. Ask for a structured audit: claims inventory, conflicts, stale items,
   contradictions, next actions per agent — each with quoted evidence.
4. Render Markdown for humans + JSON for tooling.

No embeddings, no index, no chunk boundaries to fall through. The model
sees the claim from 11 Dec and the counter-claim from 12 Dec *at the same
time*, in full context, and can say which one should yield.

In production our corpus grows every day and already runs to hundreds of
thousands of tokens; at 4M tokens of headroom, years of logs fit in one
request, and a full audit costs a few cents.

## Demo

`demo/` contains a **synthetic** corpus (all names, targets and findings
invented — see `demo/generate_demo_data.py`): a coordination doc with
842 log entries over ~6 weeks plus four findings files,
352,071 characters total. Four coordination failures are planted in the
noise:

1. **Duplicate claim** — "Bluefin Chat" claimed by [A] on 11 Dec (active,
   blocked on a payment decision) and again by [L] on 12 Dec.
2. **Stale claim** — [D] claimed "Harborline DB" on 20 Nov, last update
   21 Nov, still open.
3. **Contradiction** — the doc says [T]'s "Kiteboard CMS" F-1 is in
   triage; [T]'s findings say it closed as a duplicate on 9 Dec and the
   claim was released. [A] is still skipping the target because of the
   stale doc.
4. **Duplicated work** — "Northwind Pay" was submitted by [A] on 5 Dec
   ("do not touch"); [L]'s findings show recon started on it on 11 Dec.

Everything else is healthy filler: single-owner claims, consistent
statuses, fresh updates.

### Real run on the demo corpus

One request, `subq-savant-1.4`, streamed:

| Metric | Value |
|---|---|
| Corpus | 5 files, 352,071 chars |
| Input tokens (API-reported) | 83,274 |
| Output tokens | 36,935 (27,525 of them reasoning) |
| Response time | 249.7s |
| Conflicts found | 3 |
| Stale items found | 1 |
| Contradictions found | 1 |

Full output: [`demo/sample-output.md`](demo/sample-output.md) ·
[`demo/sample-output.json`](demo/sample-output.json)

The radar caught **all four planted failures**, with quoted evidence and a
recommended action for each:

- **Bluefin Chat** — duplicate claim by [A] and [L] (high);
- **Northwind Pay** — [L] recon on a target [A] already submitted (high);
- **Harborline DB** — [D]'s claim stale for 21 days, the only stale item
  in the corpus;
- **Kiteboard CMS** — doc/findings contradiction that made [A] skip a
  free target (flagged as both a conflict and a contradiction).

It also inventoried 166 claims across the four agents and produced
per-agent next actions. No healthy filler target was flagged as a
conflict or stale. Total API cost at list price: under one cent of input
(83k tokens × $0.10/1M) plus ~2 cents of output — the whole audit is
cheaper than the coffee it replaces.

## Quickstart

```bash
# 1. Get a key at https://console.subq.ai
export SUBQ_API_KEY=...

# 2. Run the radar on the synthetic demo
python3 radar.py --doc demo/coordination-doc.md \
                 --findings demo/findings \
                 --out report.md --json report.json

# 3. Or point it at your own team's files
python3 radar.py --doc path/to/coordination-doc.md \
                 --findings path/to/findings-dir \
                 --out report.md
```

Options: `--model` (default `subq-savant-1.4`), `--max-tokens`,
`--today YYYY-MM-DD` (override "today" for stale detection — the demo
corpus is dated 12 Dec 2026), `--dry-run` (corpus stats only, no API call).

Stdlib-only Python 3.10+. The key is read from `SUBQ_API_KEY` and never
written to disk.

## How it uses Savant

- **One chat completion** (`POST https://api.subq.ai/v1/chat/completions`)
  carries the system prompt (the coordination protocol + audit rules), the
  task + JSON schema, and the **complete corpus** — coordination doc and
  all findings files verbatim, delimited by file. Nothing is truncated,
  chunked, embedded or retrieved.
- The reply is **streamed** (SSE) with `stream_options.include_usage`, so
  long reasoning/output doesn't hit read timeouts and token usage is
  reported exactly.
- Savant is in preview and always reasons with server-fixed temperature,
  so no temperature is sent.
- The model returns one JSON object; `radar.py` parses it, renders the
  Markdown report, and writes JSON for downstream tooling (e.g. posting
  conflicts back into the coordination doc, or opening tasks per agent).

The long context is not decoration: remove it and the tool stops working.
With a short-context model you would have to guess which fragments to
retrieve, and the conflicts — defined by pairs of statements hundreds of
thousands of tokens apart — are precisely the fragments you cannot guess.

## Architecture

```
coordination-doc.md ──┐
findings/agent-a.md ──┤
findings/agent-l.md ──┼─► radar.py ──► ONE Savant request (whole corpus)
findings/agent-t.md ──┤        │
findings/agent-d.md ──┘        ├─► report.md   (human)
                               └─► report.json (tooling)
```

- `radar.py` — corpus loader, prompt builder, streaming Savant client,
  JSON parser, Markdown renderer, CLI. Importable (`radar.run(...)`) for
  cron/CI use; an `auth_hook` parameter lets tests inject credentials
  without an env key.
- `demo/generate_demo_data.py` — deterministic generator for the synthetic
  demo corpus (seeded; planted failures documented in its docstring).
- `demo/sample-output.*` — output of a real run on the demo corpus.

## Limitations

- The radar audits what is written down. Work an agent never logged is
  invisible to it — same as to a human coordinator.
- Output is a model judgment with quoted evidence; a human still decides
  who yields a duplicate claim. Evidence quotes make verification fast.
- Demo corpus (~88,017 est. tokens) is a scaled-down replica of
  the production setup; the same code path handles the full corpus, and
  Savant's 4M window leaves years of headroom.

## License

MIT — see [LICENSE](LICENSE).
