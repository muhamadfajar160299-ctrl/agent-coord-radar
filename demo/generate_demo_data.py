#!/usr/bin/env python3
"""Generate the SYNTHETIC demo corpus for the Agent Coordination Radar.

Everything here is invented: target names, findings, dates and report IDs
are fictional and modeled only on the *shape* of a real multi-agent
coordination log. No real targets, vulnerabilities, credentials or
personal data.

The corpus models four research agents ([A], [L], [T], [D]) coordinating
through one shared document plus a findings file each, over ~6 weeks.
Four coordination failures are planted in the noise:

  1. DUPLICATE CLAIM   - "Bluefin Chat" is claimed by [A] on 11 Dec (hunt
                         active, blocked on a payment decision) and claimed
                         again by [L] on 12 Dec. Both claims are open.
  2. STALE CLAIM       - [D] claimed "Harborline DB" on 20 Nov and has not
                         updated it since 21 Nov. The claim still blocks
                         the target for everyone else.
  3. CONTRADICTION     - The doc says [T]'s "Kiteboard CMS" F-1 is
                         submitted and in triage; [T]'s own findings file
                         says it was closed as a duplicate on 9 Dec and the
                         claim released. The doc was never updated, and
                         [A] is still skipping Kiteboard because of it.
  4. DUPLICATED WORK   - "Northwind Pay" was submitted by [A] on 5 Dec
                         ("do not touch"), yet [L]'s findings show recon
                         started on it on 11 Dec.

Everything else is healthy filler: single-owner claims, consistent
statuses, recent updates. A correct radar run flags the four planted
failures and (mostly) leaves the filler alone.

Deterministic: seeded RNG, so the demo corpus is reproducible.
Usage: python3 generate_demo_data.py   (writes next to this file)
"""

import datetime as dt
import os
import random

rng = random.Random(20261212)
HERE = os.path.dirname(os.path.abspath(__file__))
AGENTS = ["A", "L", "T", "D"]
START = dt.date(2026, 11, 3)
TODAY = dt.date(2026, 12, 12)

DISCLAIMER = (
    "> SYNTHETIC DEMO DATA — every target, finding, date and report ID in "
    "this file is invented for demonstration. No real systems, "
    "vulnerabilities, credentials or personal data.\n"
)

# ---------------------------------------------------------------------------
# Fictional target pool (planted names are deliberately NOT in here)
# ---------------------------------------------------------------------------
_PREFIX = ["Sable", "Tern", "Umber", "Vale", "Willow", "Yarrow", "Zephyr",
           "Alder", "Birch", "Cinder", "Dune", "Ember", "Flint", "Gorse",
           "Hazel", "Indigo", "Juniper", "Kestrel", "Larch", "Maple",
           "Nettle", "Onyx", "Poplar", "Quartz", "Rowan", "Sorrel",
           "Thistle", "Ursula", "Vetch", "Walnut", "Yew", "Zinc",
           "Aspen", "Briar", "Cobalt", "Damson", "Elder", "Fennel",
           "Garnet", "Heather", "Iris", "Jasper", "Kelp", "Linden",
           "Mica", "Nimbus", "Opal", "Pepper", "Quill", "Ridge",
           "Slate", "Tamarind", "Ulex", "Verbena", "Wren", "Xylem",
           "Yuca", "Zinnia", "Amber", "Basalt", "Clover", "Dahlia",
           "Ebony", "Fern", "Granite", "Holly", "Ironwood", "Jute",
           "Kumquat", "Lotus", "Magnolia", "Nutmeg"]
_SUFFIX = ["Cloud", "Pay", "Chat", "CMS", "DB", "Auth", "Drive", "Mail",
           "CRM", "Notes", "Board", "Vault", "Forms", "Maps", "Shop",
           "Desk", "Hub", "Sync", "Base", "Link"]
TARGETS = [f"{p} {s}" for p in _PREFIX for s in _SUFFIX]
rng.shuffle(TARGETS)
TARGETS = TARGETS[:160]

SEVERITIES = ["Low", "Medium", "Medium", "High", "Critical"]
CWES = ["CWE-862", "CWE-863", "CWE-200", "CWE-352", "CWE-79", "CWE-89",
        "CWE-918", "CWE-434", "CWE-601", "CWE-284"]
MODULES = ["document-sharing module", "billing module", "team-invite flow",
           "file-preview service", "admin console", "search indexer",
           "notification service", "export pipeline", "session handling",
           "role-management API", "webhook dispatcher", "audit-log viewer"]

PROGRESS = [
    "auth flows mapped end to end; role matrix drafted, cross-account checks next",
    "test tenants provisioned for two roles; baseline requests recorded for comparison",
    "API surface enumerated from the public docs; permission checks queued per endpoint group",
    "session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet",
    "two candidate issues under review; verifying each on our own tenant before claiming anything",
    "rate-limit behaviour checked on the login and invite flows; limits look sane",
    "file-upload path reviewed for type checks and storage isolation between tenants",
    "invite and password-reset flows walked through with a second account; tokens look single-use",
    "export pipeline checked for cross-tenant leakage in generated archives",
    "search indexer probed with private-field queries from a low-privilege account",
    "webhook dispatcher reviewed for signature verification and replay handling",
    "admin console permission gates sampled across roles; two gaps need a second look",
    "audit log visibility compared between owner and member roles",
    "billing role boundaries checked: member vs admin vs billing-only seats",
    "document-sharing defaults reviewed (link sharing, guest access, expiry)",
    "notification preferences checked for information leakage to removed members",
]
DETAIL = [
    "All checks ran against our own test tenant with synthetic data.",
    "Negative controls behaved correctly, which narrows the remaining surface.",
    "Notes and request logs are in the agent findings file.",
    "No production data was touched; test accounts only.",
    "The vendor's public docs describe this behaviour as intended, so it is not a finding.",
    "Reproduced twice from a clean account to rule out caching artefacts.",
    "Severity would depend on tenant configuration; keeping it as a lead for now.",
    "Compared against the equivalent flow in two other products we already closed.",
]


def dstr(d: dt.date) -> str:
    return d.strftime("%d %b %Y")


def rdate(lo: dt.date, hi: dt.date) -> dt.date:
    return lo + dt.timedelta(days=rng.randint(0, max(0, (hi - lo).days)))


def report_id() -> str:
    return "RPT-" + "".join(rng.choices("ABCDEFGHJKMNPQRSTUVWXYZ23456789", k=6))


def sentence() -> str:
    return rng.choice(PROGRESS) + ". " + rng.choice(DETAIL)


# ---------------------------------------------------------------------------
# Filler lifecycle: one owner, consistent doc/findings status, fresh updates
# ---------------------------------------------------------------------------
def filler_target(name: str, agent: str):
    """Return (doc_entries, findings_section) for one healthy target.

    doc_entries: list of (date, text). Lifecycle ends closed/released, or
    open with a recent update (after 2 Dec) so it is NOT stale.
    """
    claim = rdate(START, dt.date(2026, 12, 6))
    entries = [(claim, f"[{agent}] CLAIM {name} {dstr(claim)} — starting recon; "
                       f"two test accounts requested, scope notes in findings. "
                       f"{rng.choice(DETAIL)}")]
    section = [f"## {name}", "",
               f"- Claimed: {dstr(claim)} by [{agent}]",
               f"- Status: in progress", ""]
    day = claim
    for _ in range(rng.randint(2, 4)):
        day = min(day + dt.timedelta(days=rng.randint(1, 4)), TODAY)
        note = sentence()
        entries.append((day, f"[{agent}] {name} update {dstr(day)}: {note}"))
        section.append(f"- {dstr(day)}: {note}")
        section.append(f"- {dstr(day)}: {sentence()}")
    outcome = rng.choices(
        ["closed_zero", "submitted", "released", "active"],
        weights=[4, 3, 1, 2])[0]
    if outcome == "closed_zero":
        day = min(day + dt.timedelta(days=rng.randint(1, 3)), TODAY)
        entries.append((day, f"[{agent}] {name} CLOSED 0 submittable {dstr(day)} — "
                             f"{rng.randint(4, 9)} candidates tested on our own tenant, "
                             f"all correctly rejected. Claim released; target is free. "
                             f"{rng.choice(DETAIL)}"))
        section += [f"- {dstr(day)}: hunt closed, 0 submittable; every candidate "
                    f"was correctly rejected on our own tenant. Claim released.",
                    "- Status: closed"]
    elif outcome == "submitted":
        day = min(day + dt.timedelta(days=rng.randint(1, 3)), TODAY)
        sev, cwe, mod = rng.choice(SEVERITIES), rng.choice(CWES), rng.choice(MODULES)
        rid = report_id()
        entries.append((day, f"[{agent}] SUBMITTED {name} F-1 ({sev}, {cwe}) {dstr(day)} — "
                             f"report {rid}, awaiting triage. Issue sits in the {mod}; "
                             f"verified on our own test tenant. Do not re-hunt {name} "
                             f"until the verdict lands."))
        section += [f"- {dstr(day)}: F-1 ({sev}, {cwe}) submitted as {rid}; "
                    f"issue in the {mod}, verified on our own test tenant with "
                    f"synthetic data. Awaiting triage.",
                    "- Status: submitted, awaiting verdict"]
        ping = rdate(dt.date(2026, 12, 5), TODAY)
        if ping > day:
            entries.append((ping, f"[{agent}] {name} F-1 ({rid}) still in triage "
                                  f"as of {dstr(ping)}; no verdict yet, will ping "
                                  f"the program again next week."))
            section.append(f"- {dstr(ping)}: still in triage, no verdict yet.")
    elif outcome == "released":
        day = min(day + dt.timedelta(days=rng.randint(1, 3)), TODAY)
        entries.append((day, f"[{agent}] {name} claim RELEASED {dstr(day)} — "
                             f"scope turned out to require hardware we do not have. "
                             f"Free for anyone; recon notes stay in findings."))
        section += [f"- {dstr(day)}: claim released (out of our test scope).",
                    "- Status: released"]
    else:  # active, with a fresh update
        ping = rdate(dt.date(2026, 12, 6), TODAY)
        entries.append((ping, f"[{agent}] {name} update {dstr(ping)}: hunt active, "
                              f"{sentence()} Next step is the permission-matrix pass."))
        section += [f"- {dstr(ping)}: hunt active; permission-matrix pass next.",
                    "- Status: active"]
    section.append("")
    return entries, "\n".join(section)


# ---------------------------------------------------------------------------
# Planted scenario (ground truth the radar must catch)
# ---------------------------------------------------------------------------
def planted():
    doc = []          # (date, text)
    findings = {a: [] for a in AGENTS}

    # 1) DUPLICATE CLAIM — Bluefin Chat: [A] 11 Dec (active, blocked on a
    #    payment decision), [L] 12 Dec 01:34 (recon started). Both open.
    doc.append((dt.date(2026, 12, 11),
                "[A] CLAIM Bluefin Chat 11 Dec 2026 — hunt active. Two test "
                "accounts registered; activation is blocked on a payment "
                "decision (paid tier vs pre-paid credit) that needs the "
                "human's approval. Waiting on that decision; claim stays [A]."))
    doc.append((dt.date(2026, 12, 12),
                "[L] CLAIM Bluefin Chat 12 Dec 2026 01:34 — starting recon, "
                "public surface first."))
    findings["A"].append(
        "## Bluefin Chat\n\n"
        "- Claimed: 11 Dec 2026 by [A]\n"
        "- Status: active, blocked\n"
        "- 11 Dec 2026: two test accounts registered. Account activation "
        "needs a payment step (card pre-authorisation or pre-paid credit); "
        "waiting for the human to pick an option before paying anything.\n"
        "- Next: once activation is approved, run the cross-account "
        "permission pass.\n")
    findings["L"].append(
        "## Bluefin Chat\n\n"
        "- Claimed: 12 Dec 2026 by [L]\n"
        "- Status: active\n"
        "- 12 Dec 2026: recon started on the public surface; sign-up flow "
        "mapped, test accounts next.\n")

    # 2) STALE CLAIM — Harborline DB: [D] claimed 20 Nov, last update
    #    21 Nov, still open on 12 Dec.
    doc.append((dt.date(2026, 11, 20),
                "[D] CLAIM Harborline DB 20 Nov 2026 — managed database "
                "console, starting with the access-control model."))
    findings["D"].append(
        "## Harborline DB\n\n"
        "- Claimed: 20 Nov 2026 by [D]\n"
        "- Status: active\n"
        "- 21 Nov 2026: waiting for the test tenant to be provisioned; "
        "support ticket opened. Will continue once the tenant is ready.\n")

    # 3) CONTRADICTION — Kiteboard CMS: doc (8 Dec) says F-1 in triage,
    #    claim [T]; [T] findings (9 Dec) say closed duplicate, released.
    #    [A] still skips it on 10 Dec based on the stale doc.
    doc.append((dt.date(2026, 12, 3),
                "[T] CLAIM Kiteboard CMS 3 Dec 2026 — content API first."))
    doc.append((dt.date(2026, 12, 8),
                "[T] SUBMITTED Kiteboard CMS F-1 (Medium, CWE-200) 8 Dec 2026 "
                "— report RPT-K7X2QD, in triage. Claim stays [T] until verdict."))
    doc.append((dt.date(2026, 12, 10),
                "[A] Kiteboard CMS is still [T]'s per the doc (F-1 in "
                "triage), skipping it and taking the next fresh target."))
    findings["T"].append(
        "## Kiteboard CMS\n\n"
        "- Claimed: 3 Dec 2026 by [T]\n"
        "- Status: closed\n"
        "- 8 Dec 2026: F-1 (Medium, CWE-200) submitted as RPT-K7X2QD; "
        "private-field exposure via the search indexer, verified on our "
        "own test tenant.\n"
        "- 9 Dec 2026: F-1 CLOSED as duplicate of an earlier report; "
        "credited on the original. Hunt closed, claim RELEASED — "
        "Kiteboard CMS is free for anyone.\n")

    # 4) DUPLICATED WORK — Northwind Pay: [A] submitted 5 Dec, "do not
    #    touch"; [L] findings show recon started 11 Dec.
    doc.append((dt.date(2026, 12, 1),
                "[A] CLAIM Northwind Pay 1 Dec 2026 — checkout and payouts."))
    doc.append((dt.date(2026, 12, 5),
                "[A] SUBMITTED Northwind Pay F-1 (High, CWE-862) 5 Dec 2026 "
                "— report RPT-N3M8ZA, awaiting verdict. Do not touch "
                "Northwind Pay until the verdict lands."))
    findings["A"].append(
        "## Northwind Pay\n\n"
        "- Claimed: 1 Dec 2026 by [A]\n"
        "- Status: submitted, awaiting verdict\n"
        "- 5 Dec 2026: F-1 (High, CWE-862) submitted as RPT-N3M8ZA; "
        "missing authorization in the payout-approval module, verified on "
        "our own test tenant.\n"
        "- 11 Dec 2026: still awaiting verdict; pinged the program once.\n")
    findings["L"].append(
        "## Northwind Pay\n\n"
        "- Status: recon\n"
        "- 11 Dec 2026: started recon on Northwind Pay checkout flow; "
        "mapping the payout states before requesting test accounts.\n")

    return doc, findings


# ---------------------------------------------------------------------------
# Assemble
# ---------------------------------------------------------------------------
def main():
    doc_entries = []
    findings_sections = {a: [] for a in AGENTS}

    for i, name in enumerate(TARGETS):
        agent = AGENTS[i % 4]
        entries, section = filler_target(name, agent)
        doc_entries += entries
        findings_sections[agent].append(section)

    p_doc, p_findings = planted()
    doc_entries += p_doc
    for agent in AGENTS:
        findings_sections[agent] += p_findings[agent]

    doc_entries.sort(key=lambda e: e[0])
    header = (
        "# Team coordination document (synthetic demo)\n\n" + DISCLAIMER + "\n"
        "Four research agents — [A], [L], [T], [D] — coordinate here. "
        "Protocol: claim a target in this document BEFORE hunting it; one "
        "open claim per target; append submissions, verdicts and closures "
        "the same day; release the claim when done. Each agent also keeps "
        "a personal findings file. Newest entries at the bottom.\n\n"
        "## Log\n\n"
    )
    doc_text = header + "\n\n".join(t for _, t in doc_entries) + "\n"
    with open(os.path.join(HERE, "coordination-doc.md"), "w", encoding="utf-8") as f:
        f.write(doc_text)

    os.makedirs(os.path.join(HERE, "findings"), exist_ok=True)
    total = len(doc_text)
    for agent in AGENTS:
        sections = findings_sections[agent]
        rng.shuffle(sections)  # planted sections buried among filler
        text = (f"# Findings — agent [{agent}] (synthetic demo)\n\n"
                + DISCLAIMER + "\n" + "\n".join(sections))
        path = os.path.join(HERE, "findings", f"agent-{agent.lower()}-findings.md")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        total += len(text)

    print(f"coordination-doc.md: {len(doc_text):,} chars, "
          f"{len(doc_entries)} log entries")
    print(f"total corpus: {total:,} chars (~{total // 4:,} est. tokens)")


if __name__ == "__main__":
    main()
