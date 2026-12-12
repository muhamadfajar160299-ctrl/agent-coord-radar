# Agent Coordination Radar — report

- Generated: 2026-12-12T04:37:17+00:00
- Model: `subq-savant-1.4` (one request, whole corpus, no chunking/RAG)
- Corpus: 5 files, 352,071 chars (~88,017 est. tokens)
- API usage: 83,274 input tokens, 36,935 output tokens
- Response time: 249.7s

## Summary

Coordination is largely healthy: 167 claim entries were cross-checked across the coordination document and the four findings files, and all but one status agree. Four issues need attention: a duplicate Bluefin Chat claim held by A and L, L's recon on Northwind Pay which A already submitted, the stale Harborline DB claim (21 days idle), and an out-of-date Kiteboard CMS entry that made A skip a free target. Harborline DB is the only stale claim; no other open claim has gone more than 10 days without an update.

## Conflicts (3)

### [HIGH] Bluefin Chat — duplicate_claim
- Agents: A, L
- Two open claims are held on Bluefin Chat at the same time: A claimed it on 11 Dec and is blocked waiting for a human payment decision, while L claimed the same target on 12 Dec and started recon on the public surface. The target should have exactly one owner; A never released its claim.
  - Evidence: [A] CLAIM Bluefin Chat 11 Dec 2026 — hunt active. Two test accounts registered; activation is blocked on a payment decision ... claim stays [A]. (coordination-doc.md, 11 Dec 2026)
  - Evidence: [L] CLAIM Bluefin Chat 12 Dec 2026 01:34 — starting recon, public surface first. (coordination-doc.md, 12 Dec 2026)
  - Evidence: Claimed: 11 Dec 2026 by [A] / Status: active, blocked (agent-a-findings.md, 11 Dec 2026)
  - Evidence: Claimed: 12 Dec 2026 by [L] / Status: active / 12 Dec 2026: recon started on the public surface (agent-l-findings.md, 12 Dec 2026)
- Recommended: A and L must agree on one owner. Either L releases Bluefin Chat until A's payment blocker is resolved, or A releases it to L; update coordination-doc.md with the release in the same message.

### [HIGH] Northwind Pay — duplicated_work
- Agents: A, L
- A claimed Northwind Pay on 1 Dec and submitted F-1 (RPT-N3M8ZA) on 5 Dec; the coordination document explicitly says not to touch it until the verdict. L's findings file shows recon started on the same checkout flow on 11 Dec, with no claim entry in the document.
  - Evidence: [A] SUBMITTED Northwind Pay F-1 (High, CWE-862) 5 Dec 2026 — report RPT-N3M8ZA, awaiting verdict. Do not touch Northwind Pay until the verdict lands. (coordination-doc.md, 5 Dec 2026)
  - Evidence: ## Northwind Pay / Status: recon / 11 Dec 2026: started recon on Northwind Pay checkout flow; mapping the payout states before requesting test accounts. (agent-l-findings.md, 11 Dec 2026)
  - Evidence: Claimed: 1 Dec 2026 by [A] ... 11 Dec 2026: still awaiting verdict; pinged the program once. (agent-a-findings.md, 11 Dec 2026)
- Recommended: L should stop all Northwind Pay work immediately and log no further recon until the verdict lands; A (or the coordinator) should confirm the verdict status. If L wants the target afterwards, it must claim it in coordination-doc.md first.

### [MEDIUM] Kiteboard CMS — other
- Agents: A, T
- The coordination document says T's Kiteboard CMS F-1 is still in triage and the claim stays with T, but T's findings file records that the F-1 was closed as a duplicate on 9 Dec and the claim released. A relied on the document on 11 Dec and skipped the target, which was actually free.
  - Evidence: [T] SUBMITTED Kiteboard CMS F-1 (Medium, CWE-200) 8 Dec 2026 — report RPT-K7X2QD, in triage. Claim stays [T] until verdict. (coordination-doc.md, 8 Dec 2026)
  - Evidence: 9 Dec 2026: F-1 CLOSED as duplicate of an earlier report; credited on the original. Hunt closed, claim RELEASED — Kiteboard CMS is free for anyone. (agent-t-findings.md, 9 Dec 2026)
  - Evidence: [A] Kiteboard CMS is still [T]'s per the doc (F-1 in triage), skipping it and taking the next fresh target. (coordination-doc.md, 11 Dec 2026)
- Recommended: T (or the coordinator) should update coordination-doc.md to record the 9 Dec duplicate closure and release; A can then claim Kiteboard CMS if still interested.

## Stale items (1)

### [D] Harborline DB — 21 days without update
- Claimed 2026-11-20, last update 2026-11-21
- D claimed Harborline DB on 20 Nov and the only update is 21 Nov, saying the test tenant was not provisioned and a support ticket was opened. There has been no update for 21 days, so the claim blocks the target without producing work.
  - Evidence: [D] CLAIM Harborline DB 20 Nov 2026 — managed database console, starting with the access-control model. (coordination-doc.md, 20 Nov 2026)
  - Evidence: 21 Nov 2026: waiting for the test tenant to be provisioned; support ticket opened. Will continue once the tenant is ready. (agent-d-findings.md, 21 Nov 2026)
- Recommended: D should either post the current ticket status and a plan, or release the claim so another agent can pursue Harborline DB by a different route.

## Contradictions (1)

### [MEDIUM] Kiteboard CMS
- The coordination document says the Kiteboard CMS F-1 is in triage and the claim remains with T, while T's findings file says the F-1 was closed as a duplicate on 9 Dec and the claim released. A third statement in the document shows A skipping the target because of the stale document entry.
  - Evidence: [T] SUBMITTED Kiteboard CMS F-1 (Medium, CWE-200) 8 Dec 2026 — report RPT-K7X2QD, in triage. Claim stays [T] until verdict. (coordination-doc.md, 8 Dec 2026)
  - Evidence: 9 Dec 2026: F-1 CLOSED as duplicate of an earlier report; credited on the original. Hunt closed, claim RELEASED — Kiteboard CMS is free for anyone. (agent-t-findings.md, 9 Dec 2026)
  - Evidence: [A] Kiteboard CMS is still [T]'s per the doc (F-1 in triage), skipping it and taking the next fresh target. (coordination-doc.md, 11 Dec 2026)
- Recommended: T should append the 9 Dec closure/release to coordination-doc.md so the shared source of truth matches its findings file; A can then claim the target if desired.

## Next actions

### Agent [A]
- Resolve the Bluefin Chat duplicate with L: keep the blocked claim and have L release, or hand the target to L and release your claim.
- Do not start any work on Northwind Pay while your F-1 (RPT-N3M8ZA) is awaiting verdict; check the verdict status.
- Re-check agent-t-findings.md for Kiteboard CMS before skipping it again; T released it on 9 Dec.

### Agent [D]
- Update or release Harborline DB; it has had no update since 21 Nov (21 days).
- If the test tenant is still unavailable, release the claim so the target is not blocked for the team.

### Agent [L]
- Stop Northwind Pay recon immediately; no further work there until A's verdict lands.
- Release or renegotiate the Bluefin Chat claim with A so only one agent holds it.
- Add a claim line to coordination-doc.md before starting recon; Northwind Pay has none.

### Agent [T]
- Update coordination-doc.md for Kiteboard CMS: RPT-K7X2QD was closed as duplicate on 9 Dec and the claim released.
- Keep the active hunts (Heather Drive, Rowan Vault, Yarrow CMS, Ridge CRM, Linden Chat, Yuca Link, Aspen CRM, Rowan Mail) updated with dated progress.

## Claims inventory

| Agent | Target | Status | Claimed | Last update | Source |
|---|---|---|---|---|---|
| A | Heather Link | submitted | 2026-11-17 | 2026-12-06 | agent-a-findings.md |
| A | Mica Base | submitted | 2026-11-11 | 2026-12-12 | agent-a-findings.md |
| A | Dahlia Chat | closed | 2026-11-05 | 2026-11-19 | agent-a-findings.md |
| A | Granite Board | closed | 2026-11-11 | 2026-11-19 | agent-a-findings.md |
| A | Dahlia Notes | submitted | 2026-11-10 | 2026-12-06 | agent-a-findings.md |
| A | Fern Maps | active | 2026-11-11 | 2026-12-12 | agent-a-findings.md |
| A | Flint CMS | submitted | 2026-12-06 | 2026-12-12 | agent-a-findings.md |
| A | Magnolia Pay | closed | 2026-11-12 | 2026-11-17 | agent-a-findings.md |
| A | Fern Shop | released | 2026-11-20 | 2026-11-27 | agent-a-findings.md |
| A | Vale Drive | active | 2026-11-07 | 2026-12-10 | agent-a-findings.md |
| A | Thistle Mail | active | 2026-12-06 | 2026-12-12 | agent-a-findings.md |
| A | Mica Desk | submitted | 2026-11-17 | 2026-12-07 | agent-a-findings.md |
| A | Zephyr Forms | submitted | 2026-11-30 | 2026-12-12 | agent-a-findings.md |
| A | Quill Vault | closed | 2026-12-02 | 2026-12-08 | agent-a-findings.md |
| A | Lotus CRM | submitted | 2026-12-04 | 2026-12-11 | agent-a-findings.md |
| A | Northwind Pay | submitted | 2026-12-01 | 2026-12-11 | agent-a-findings.md |
| A | Damson Pay | closed | 2026-11-07 | 2026-11-15 | agent-a-findings.md |
| A | Verbena Mail | submitted | 2026-11-11 | 2026-12-10 | agent-a-findings.md |
| A | Kestrel CMS | closed | 2026-11-09 | 2026-11-15 | agent-a-findings.md |
| A | Bluefin Chat | active | 2026-12-11 | 2026-12-11 | agent-a-findings.md |
| A | Ridge Base | closed | 2026-12-02 | 2026-12-11 | agent-a-findings.md |
| A | Ember Chat | closed | 2026-11-11 | 2026-11-24 | agent-a-findings.md |
| A | Amber Sync | submitted | 2026-11-12 | 2026-12-09 | agent-a-findings.md |
| A | Damson Board | active | 2026-12-03 | 2026-12-10 | agent-a-findings.md |
| A | Quartz Base | closed | 2026-12-01 | 2026-12-12 | agent-a-findings.md |
| A | Rowan Drive | closed | 2026-11-22 | 2026-12-09 | agent-a-findings.md |
| A | Damson Drive | released | 2026-11-07 | 2026-11-14 | agent-a-findings.md |
| A | Walnut Sync | closed | 2026-11-13 | 2026-11-22 | agent-a-findings.md |
| A | Jute CRM | submitted | 2026-11-25 | 2026-12-09 | agent-a-findings.md |
| A | Quill Link | active | 2026-11-10 | 2026-12-09 | agent-a-findings.md |
| A | Nettle Board | closed | 2026-11-07 | 2026-11-22 | agent-a-findings.md |
| A | Magnolia Hub | released | 2026-11-19 | 2026-11-28 | agent-a-findings.md |
| A | Wren Vault | closed | 2026-11-10 | 2026-11-22 | agent-a-findings.md |
| A | Sorrel CMS | submitted | 2026-11-17 | 2026-12-10 | agent-a-findings.md |
| A | Birch Chat | submitted | 2026-11-04 | 2026-12-07 | agent-a-findings.md |
| A | Holly Board | released | 2026-11-12 | 2026-11-21 | agent-a-findings.md |
| A | Kestrel Cloud | closed | 2026-11-10 | 2026-11-17 | agent-a-findings.md |
| A | Ursula Auth | closed | 2026-11-06 | 2026-11-09 | agent-a-findings.md |
| A | Kestrel Board | closed | 2026-11-27 | 2026-12-04 | agent-a-findings.md |
| A | Gorse Base | submitted | 2026-11-21 | 2026-12-05 | agent-a-findings.md |
| A | Aspen Auth | closed | 2026-11-05 | 2026-11-13 | agent-a-findings.md |
| A | Opal Sync | submitted | 2026-12-04 | 2026-12-12 | agent-a-findings.md |
| D | Ember Sync | submitted | 2026-11-08 | 2026-12-08 | agent-d-findings.md |
| D | Aspen Chat | submitted | 2026-11-14 | 2026-12-11 | agent-d-findings.md |
| D | Zinc Forms | released | 2026-11-03 | 2026-11-15 | agent-d-findings.md |
| D | Verbena Forms | submitted | 2026-11-04 | 2026-12-05 | agent-d-findings.md |
| D | Xylem Vault | submitted | 2026-11-03 | 2026-12-06 | agent-d-findings.md |
| D | Ridge Forms | closed | 2026-11-16 | 2026-11-30 | agent-d-findings.md |
| D | Yew Forms | active | 2026-11-26 | 2026-12-11 | agent-d-findings.md |
| D | Gorse Board | active | 2026-11-21 | 2026-12-08 | agent-d-findings.md |
| D | Aspen Mail | closed | 2026-11-12 | 2026-11-22 | agent-d-findings.md |
| D | Sable Desk | closed | 2026-11-22 | 2026-12-02 | agent-d-findings.md |
| D | Granite Base | closed | 2026-11-25 | 2026-12-01 | agent-d-findings.md |
| D | Damson Shop | closed | 2026-12-03 | 2026-12-12 | agent-d-findings.md |
| D | Briar Auth | closed | 2026-11-06 | 2026-11-15 | agent-d-findings.md |
| D | Elder Maps | closed | 2026-11-14 | 2026-11-22 | agent-d-findings.md |
| D | Zinnia Pay | active | 2026-11-16 | 2026-12-08 | agent-d-findings.md |
| D | Cobalt Forms | closed | 2026-11-17 | 2026-11-27 | agent-d-findings.md |
| D | Tern Drive | released | 2026-11-09 | 2026-11-15 | agent-d-findings.md |
| D | Dahlia Shop | released | 2026-11-07 | 2026-11-16 | agent-d-findings.md |
| D | Poplar Notes | closed | 2026-11-22 | 2026-12-04 | agent-d-findings.md |
| D | Kelp Pay | submitted | 2026-11-08 | 2026-12-09 | agent-d-findings.md |
| D | Ember Cloud | closed | 2026-11-19 | 2026-11-27 | agent-d-findings.md |
| D | Amber Chat | active | 2026-11-28 | 2026-12-10 | agent-d-findings.md |
| D | Zephyr Shop | submitted | 2026-11-11 | 2026-12-09 | agent-d-findings.md |
| D | Willow Cloud | active | 2026-12-06 | 2026-12-12 | agent-d-findings.md |
| D | Ember Pay | closed | 2026-11-16 | 2026-11-28 | agent-d-findings.md |
| D | Umber Maps | closed | 2026-11-13 | 2026-11-25 | agent-d-findings.md |
| D | Tern Sync | active | 2026-11-10 | 2026-12-10 | agent-d-findings.md |
| D | Kelp Cloud | active | 2026-11-11 | 2026-12-10 | agent-d-findings.md |
| D | Harborline DB | active | 2026-11-20 | 2026-11-21 | agent-d-findings.md |
| D | Nettle Mail | submitted | 2026-11-15 | 2026-12-10 | agent-d-findings.md |
| D | Mica Link | closed | 2026-11-12 | 2026-11-22 | agent-d-findings.md |
| D | Amber Hub | active | 2026-11-10 | 2026-12-06 | agent-d-findings.md |
| D | Mica Hub | submitted | 2026-11-29 | 2026-12-10 | agent-d-findings.md |
| D | Onyx Maps | active | 2026-11-13 | 2026-12-10 | agent-d-findings.md |
| D | Wren Shop | active | 2026-11-10 | 2026-12-10 | agent-d-findings.md |
| D | Garnet Base | active | 2026-11-07 | 2026-12-07 | agent-d-findings.md |
| D | Rowan Desk | closed | 2026-11-24 | 2026-12-01 | agent-d-findings.md |
| D | Nettle Cloud | submitted | 2026-11-29 | 2026-12-12 | agent-d-findings.md |
| D | Wren Hub | closed | 2026-11-04 | 2026-11-15 | agent-d-findings.md |
| D | Holly Forms | active | 2026-11-15 | 2026-12-09 | agent-d-findings.md |
| D | Holly Hub | active | 2026-11-10 | 2026-12-08 | agent-d-findings.md |
| L | Zephyr Link | active | 2026-11-16 | 2026-12-12 | agent-l-findings.md |
| L | Jute Drive | active | 2026-11-07 | 2026-12-12 | agent-l-findings.md |
| L | Larch Sync | active | 2026-11-27 | 2026-12-11 | agent-l-findings.md |
| L | Quartz Pay | closed | 2026-11-30 | 2026-12-11 | agent-l-findings.md |
| L | Walnut Base | submitted | 2026-11-06 | 2026-12-12 | agent-l-findings.md |
| L | Umber Shop | closed | 2026-11-21 | 2026-11-26 | agent-l-findings.md |
| L | Kestrel Link | closed | 2026-12-05 | 2026-12-11 | agent-l-findings.md |
| L | Heather Cloud | active | 2026-11-10 | 2026-12-11 | agent-l-findings.md |
| L | Nimbus Cloud | submitted | 2026-11-27 | 2026-12-10 | agent-l-findings.md |
| L | Alder Mail | submitted | 2026-11-20 | 2026-12-06 | agent-l-findings.md |
| L | Nimbus Desk | closed | 2026-11-22 | 2026-11-30 | agent-l-findings.md |
| L | Poplar Sync | closed | 2026-11-27 | 2026-12-09 | agent-l-findings.md |
| L | Zinnia Sync | active | 2026-11-09 | 2026-12-12 | agent-l-findings.md |
| L | Nettle Auth | submitted | 2026-11-12 | 2026-12-06 | agent-l-findings.md |
| L | Quartz Drive | closed | 2026-11-21 | 2026-11-27 | agent-l-findings.md |
| L | Kestrel Hub | submitted | 2026-11-20 | 2026-12-12 | agent-l-findings.md |
| L | Linden Base | submitted | 2026-11-07 | 2026-12-10 | agent-l-findings.md |
| L | Fern Base | closed | 2026-11-07 | 2026-11-14 | agent-l-findings.md |
| L | Damson Mail | closed | 2026-11-14 | 2026-11-19 | agent-l-findings.md |
| L | Yew Link | closed | 2026-12-02 | 2026-12-12 | agent-l-findings.md |
| L | Bluefin Chat | active | 2026-12-12 | 2026-12-12 | agent-l-findings.md |
| L | Juniper Drive | released | 2026-11-12 | 2026-11-27 | agent-l-findings.md |
| L | Umber Auth | closed | 2026-11-19 | 2026-11-28 | agent-l-findings.md |
| L | Ironwood Drive | submitted | 2026-11-22 | 2026-12-07 | agent-l-findings.md |
| L | Iris Maps | submitted | 2026-12-03 | 2026-12-10 | agent-l-findings.md |
| L | Fern Notes | submitted | 2026-12-06 | 2026-12-12 | agent-l-findings.md |
| L | Yuca CRM | submitted | 2026-11-30 | 2026-12-10 | agent-l-findings.md |
| L | Northwind Pay | active |  | 2026-12-11 | agent-l-findings.md |
| L | Basalt Notes | released | 2026-12-03 | 2026-12-12 | agent-l-findings.md |
| L | Fern CRM | released | 2026-11-23 | 2026-12-05 | agent-l-findings.md |
| L | Opal Hub | submitted | 2026-11-15 | 2026-12-10 | agent-l-findings.md |
| L | Clover Pay | closed | 2026-12-04 | 2026-12-12 | agent-l-findings.md |
| L | Yarrow Mail | closed | 2026-11-30 | 2026-12-07 | agent-l-findings.md |
| L | Sorrel Base | released | 2026-11-04 | 2026-11-13 | agent-l-findings.md |
| L | Kumquat Base | active | 2026-11-27 | 2026-12-07 | agent-l-findings.md |
| L | Zinnia Link | closed | 2026-11-26 | 2026-11-30 | agent-l-findings.md |
| L | Rowan Auth | submitted | 2026-12-02 | 2026-12-12 | agent-l-findings.md |
| L | Ursula Forms | submitted | 2026-12-05 | 2026-12-12 | agent-l-findings.md |
| L | Xylem Shop | active | 2026-11-07 | 2026-12-10 | agent-l-findings.md |
| L | Heather Vault | closed | 2026-11-11 | 2026-11-26 | agent-l-findings.md |
| L | Tamarind Desk | closed | 2026-11-30 | 2026-12-09 | agent-l-findings.md |
| L | Zinnia Drive | closed | 2026-11-08 | 2026-11-17 | agent-l-findings.md |
| T | Aspen CRM | active | 2026-12-03 | 2026-12-10 | agent-t-findings.md |
| T | Mica Pay | submitted | 2026-11-06 | 2026-12-12 | agent-t-findings.md |
| T | Birch CRM | closed | 2026-11-12 | 2026-11-20 | agent-t-findings.md |
| T | Jasper Link | closed | 2026-12-06 | 2026-12-12 | agent-t-findings.md |
| T | Tern Desk | closed | 2026-11-27 | 2026-12-06 | agent-t-findings.md |
| T | Ebony Forms | closed | 2026-11-26 | 2026-12-10 | agent-t-findings.md |
| T | Clover Desk | closed | 2026-11-29 | 2026-12-07 | agent-t-findings.md |
| T | Kiteboard CMS | closed | 2026-12-03 | 2026-12-09 | agent-t-findings.md |
| T | Fern Chat | submitted | 2026-11-04 | 2026-12-09 | agent-t-findings.md |
| T | Ember Forms | submitted | 2026-11-07 | 2026-12-12 | agent-t-findings.md |
| T | Slate Maps | closed | 2026-11-17 | 2026-11-24 | agent-t-findings.md |
| T | Indigo Drive | active | 2026-11-14 | 2026-12-10 | agent-t-findings.md |
| T | Damson Cloud | closed | 2026-11-03 | 2026-11-12 | agent-t-findings.md |
| T | Nettle Link | closed | 2026-11-20 | 2026-12-03 | agent-t-findings.md |
| T | Ulex Hub | closed | 2026-11-10 | 2026-11-23 | agent-t-findings.md |
| T | Rowan Vault | active | 2026-11-09 | 2026-12-11 | agent-t-findings.md |
| T | Linden Chat | active | 2026-12-01 | 2026-12-10 | agent-t-findings.md |
| T | Vetch Drive | closed | 2026-12-02 | 2026-12-11 | agent-t-findings.md |
| T | Yuca Link | active | 2026-12-01 | 2026-12-11 | agent-t-findings.md |
| T | Sorrel Shop | closed | 2026-11-15 | 2026-11-22 | agent-t-findings.md |
| T | Rowan Mail | active | 2026-11-25 | 2026-12-11 | agent-t-findings.md |
| T | Jute Shop | closed | 2026-11-23 | 2026-12-04 | agent-t-findings.md |
| T | Ember CRM | submitted | 2026-11-12 | 2026-12-12 | agent-t-findings.md |
| T | Ebony Hub | closed | 2026-11-25 | 2026-12-04 | agent-t-findings.md |
| T | Nimbus Drive | closed | 2026-11-07 | 2026-11-21 | agent-t-findings.md |
| T | Linden Drive | closed | 2026-11-17 | 2026-12-02 | agent-t-findings.md |
| T | Larch Vault | closed | 2026-11-07 | 2026-11-14 | agent-t-findings.md |
| T | Heather Drive | active | 2026-11-05 | 2026-12-12 | agent-t-findings.md |
| T | Jute Link | submitted | 2026-11-18 | 2026-12-08 | agent-t-findings.md |
| T | Elder Hub | closed | 2026-11-18 | 2026-11-27 | agent-t-findings.md |
| T | Ridge CRM | active | 2026-11-26 | 2026-12-08 | agent-t-findings.md |
| T | Juniper Mail | closed | 2026-11-11 | 2026-11-19 | agent-t-findings.md |
| T | Kumquat Notes | closed | 2026-11-08 | 2026-11-20 | agent-t-findings.md |
| T | Elder Drive | submitted | 2026-12-02 | 2026-12-12 | agent-t-findings.md |
| T | Ironwood Board | closed | 2026-11-16 | 2026-11-20 | agent-t-findings.md |
| T | Amber Link | submitted | 2026-11-30 | 2026-12-07 | agent-t-findings.md |
| T | Tamarind Board | released | 2026-11-10 | 2026-11-16 | agent-t-findings.md |
| T | Quartz CRM | submitted | 2026-11-07 | 2026-12-07 | agent-t-findings.md |
| T | Vale CRM | active | 2026-11-13 | 2026-12-11 | agent-t-findings.md |
| T | Yarrow CMS | active | 2026-11-16 | 2026-12-07 | agent-t-findings.md |
| T | Linden CRM | submitted | 2026-11-30 | 2026-12-08 | agent-t-findings.md |

## Healthy

- Every other open claim is held by exactly one agent; no other duplicate claims were found across 167 claim entries.
- Submitted targets are consistently marked 'Do not re-hunt' and other agents respected them (e.g., Fern Chat, Mica Pay, Ember Forms, Quartz CRM).
- Closures and releases are dated and marked 'target is free' (e.g., Damson Cloud 12 Nov, Kestrel CMS 15 Nov, Sorrel Base 13 Nov).
- Findings-file statuses match the coordination document for all claims except Kiteboard CMS.
- Testing hygiene is documented consistently: entries repeatedly state no production data was touched and checks ran on synthetic test tenants.
