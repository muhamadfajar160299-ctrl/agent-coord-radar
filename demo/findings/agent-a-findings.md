# Findings — agent [A] (synthetic demo)

> SYNTHETIC DEMO DATA — every target, finding, date and report ID in this file is invented for demonstration. No real systems, vulnerabilities, credentials or personal data.

## Heather Link

- Claimed: 17 Nov 2026 by [A]
- Status: in progress

- 20 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. Notes and request logs are in the agent findings file.
- 20 Nov 2026: webhook dispatcher reviewed for signature verification and replay handling. All checks ran against our own test tenant with synthetic data.
- 24 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. Compared against the equivalent flow in two other products we already closed.
- 24 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. Severity would depend on tenant configuration; keeping it as a lead for now.
- 25 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Severity would depend on tenant configuration; keeping it as a lead for now.
- 25 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. Severity would depend on tenant configuration; keeping it as a lead for now.
- 26 Nov 2026: F-1 (Medium, CWE-284) submitted as RPT-RVWEPP; issue in the search indexer, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict
- 06 Dec 2026: still in triage, no verdict yet.

## Mica Base

- Claimed: 11 Nov 2026 by [A]
- Status: in progress

- 15 Nov 2026: notification preferences checked for information leakage to removed members. Compared against the equivalent flow in two other products we already closed.
- 15 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. Reproduced twice from a clean account to rule out caching artefacts.
- 19 Nov 2026: audit log visibility compared between owner and member roles. Compared against the equivalent flow in two other products we already closed.
- 19 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Reproduced twice from a clean account to rule out caching artefacts.
- 21 Nov 2026: notification preferences checked for information leakage to removed members. Negative controls behaved correctly, which narrows the remaining surface.
- 21 Nov 2026: webhook dispatcher reviewed for signature verification and replay handling. Severity would depend on tenant configuration; keeping it as a lead for now.
- 22 Nov 2026: F-1 (Critical, CWE-284) submitted as RPT-QECPVQ; issue in the export pipeline, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict
- 12 Dec 2026: still in triage, no verdict yet.

## Dahlia Chat

- Claimed: 05 Nov 2026 by [A]
- Status: in progress

- 08 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Compared against the equivalent flow in two other products we already closed.
- 08 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 12 Nov 2026: webhook dispatcher reviewed for signature verification and replay handling. Notes and request logs are in the agent findings file.
- 12 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. Reproduced twice from a clean account to rule out caching artefacts.
- 16 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Compared against the equivalent flow in two other products we already closed.
- 16 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Severity would depend on tenant configuration; keeping it as a lead for now.
- 18 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 18 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. Reproduced twice from a clean account to rule out caching artefacts.
- 19 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Granite Board

- Claimed: 11 Nov 2026 by [A]
- Status: in progress

- 15 Nov 2026: audit log visibility compared between owner and member roles. No production data was touched; test accounts only.
- 15 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. Notes and request logs are in the agent findings file.
- 17 Nov 2026: invite and password-reset flows walked through with a second account; tokens look single-use. Severity would depend on tenant configuration; keeping it as a lead for now.
- 17 Nov 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Notes and request logs are in the agent findings file.
- 19 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Dahlia Notes

- Claimed: 10 Nov 2026 by [A]
- Status: in progress

- 13 Nov 2026: search indexer probed with private-field queries from a low-privilege account. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 13 Nov 2026: search indexer probed with private-field queries from a low-privilege account. Notes and request logs are in the agent findings file.
- 17 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. Compared against the equivalent flow in two other products we already closed.
- 17 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 21 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. Compared against the equivalent flow in two other products we already closed.
- 21 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. Negative controls behaved correctly, which narrows the remaining surface.
- 22 Nov 2026: F-1 (High, CWE-352) submitted as RPT-ZC7BSS; issue in the team-invite flow, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict
- 06 Dec 2026: still in triage, no verdict yet.

## Fern Maps

- Claimed: 11 Nov 2026 by [A]
- Status: in progress

- 15 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. Notes and request logs are in the agent findings file.
- 15 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Negative controls behaved correctly, which narrows the remaining surface.
- 18 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. Notes and request logs are in the agent findings file.
- 18 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. All checks ran against our own test tenant with synthetic data.
- 12 Dec 2026: hunt active; permission-matrix pass next.
- Status: active

## Flint CMS

- Claimed: 06 Dec 2026 by [A]
- Status: in progress

- 09 Dec 2026: notification preferences checked for information leakage to removed members. Severity would depend on tenant configuration; keeping it as a lead for now.
- 09 Dec 2026: audit log visibility compared between owner and member roles. Reproduced twice from a clean account to rule out caching artefacts.
- 12 Dec 2026: notification preferences checked for information leakage to removed members. Notes and request logs are in the agent findings file.
- 12 Dec 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Reproduced twice from a clean account to rule out caching artefacts.
- 12 Dec 2026: search indexer probed with private-field queries from a low-privilege account. No production data was touched; test accounts only.
- 12 Dec 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 12 Dec 2026: F-1 (Medium, CWE-434) submitted as RPT-P9JUMM; issue in the admin console, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict

## Magnolia Pay

- Claimed: 12 Nov 2026 by [A]
- Status: in progress

- 13 Nov 2026: search indexer probed with private-field queries from a low-privilege account. Notes and request logs are in the agent findings file.
- 13 Nov 2026: search indexer probed with private-field queries from a low-privilege account. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 16 Nov 2026: search indexer probed with private-field queries from a low-privilege account. Negative controls behaved correctly, which narrows the remaining surface.
- 16 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. Severity would depend on tenant configuration; keeping it as a lead for now.
- 17 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Fern Shop

- Claimed: 20 Nov 2026 by [A]
- Status: in progress

- 24 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Negative controls behaved correctly, which narrows the remaining surface.
- 24 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 26 Nov 2026: webhook dispatcher reviewed for signature verification and replay handling. Severity would depend on tenant configuration; keeping it as a lead for now.
- 26 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. All checks ran against our own test tenant with synthetic data.
- 27 Nov 2026: claim released (out of our test scope).
- Status: released

## Vale Drive

- Claimed: 07 Nov 2026 by [A]
- Status: in progress

- 11 Nov 2026: notification preferences checked for information leakage to removed members. All checks ran against our own test tenant with synthetic data.
- 11 Nov 2026: audit log visibility compared between owner and member roles. Notes and request logs are in the agent findings file.
- 12 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. Severity would depend on tenant configuration; keeping it as a lead for now.
- 12 Nov 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Reproduced twice from a clean account to rule out caching artefacts.
- 10 Dec 2026: hunt active; permission-matrix pass next.
- Status: active

## Thistle Mail

- Claimed: 06 Dec 2026 by [A]
- Status: in progress

- 09 Dec 2026: audit log visibility compared between owner and member roles. All checks ran against our own test tenant with synthetic data.
- 09 Dec 2026: export pipeline checked for cross-tenant leakage in generated archives. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 11 Dec 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Severity would depend on tenant configuration; keeping it as a lead for now.
- 11 Dec 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. All checks ran against our own test tenant with synthetic data.
- 12 Dec 2026: webhook dispatcher reviewed for signature verification and replay handling. No production data was touched; test accounts only.
- 12 Dec 2026: admin console permission gates sampled across roles; two gaps need a second look. No production data was touched; test accounts only.
- 12 Dec 2026: hunt active; permission-matrix pass next.
- Status: active

## Mica Desk

- Claimed: 17 Nov 2026 by [A]
- Status: in progress

- 18 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. All checks ran against our own test tenant with synthetic data.
- 18 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Negative controls behaved correctly, which narrows the remaining surface.
- 21 Nov 2026: audit log visibility compared between owner and member roles. Compared against the equivalent flow in two other products we already closed.
- 21 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Compared against the equivalent flow in two other products we already closed.
- 23 Nov 2026: notification preferences checked for information leakage to removed members. Negative controls behaved correctly, which narrows the remaining surface.
- 23 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. Severity would depend on tenant configuration; keeping it as a lead for now.
- 25 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 25 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 28 Nov 2026: F-1 (Medium, CWE-200) submitted as RPT-RUPGS2; issue in the file-preview service, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict
- 07 Dec 2026: still in triage, no verdict yet.

## Zephyr Forms

- Claimed: 30 Nov 2026 by [A]
- Status: in progress

- 04 Dec 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. All checks ran against our own test tenant with synthetic data.
- 04 Dec 2026: export pipeline checked for cross-tenant leakage in generated archives. Negative controls behaved correctly, which narrows the remaining surface.
- 08 Dec 2026: file-upload path reviewed for type checks and storage isolation between tenants. Compared against the equivalent flow in two other products we already closed.
- 08 Dec 2026: export pipeline checked for cross-tenant leakage in generated archives. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 11 Dec 2026: file-upload path reviewed for type checks and storage isolation between tenants. Notes and request logs are in the agent findings file.
- 11 Dec 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Negative controls behaved correctly, which narrows the remaining surface.
- 12 Dec 2026: F-1 (Critical, CWE-863) submitted as RPT-9HGG9X; issue in the admin console, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict

## Quill Vault

- Claimed: 02 Dec 2026 by [A]
- Status: in progress

- 05 Dec 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. No production data was touched; test accounts only.
- 05 Dec 2026: webhook dispatcher reviewed for signature verification and replay handling. Reproduced twice from a clean account to rule out caching artefacts.
- 06 Dec 2026: invite and password-reset flows walked through with a second account; tokens look single-use. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 06 Dec 2026: webhook dispatcher reviewed for signature verification and replay handling. Negative controls behaved correctly, which narrows the remaining surface.
- 08 Dec 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Lotus CRM

- Claimed: 04 Dec 2026 by [A]
- Status: in progress

- 06 Dec 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. Reproduced twice from a clean account to rule out caching artefacts.
- 06 Dec 2026: admin console permission gates sampled across roles; two gaps need a second look. No production data was touched; test accounts only.
- 08 Dec 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Reproduced twice from a clean account to rule out caching artefacts.
- 08 Dec 2026: webhook dispatcher reviewed for signature verification and replay handling. No production data was touched; test accounts only.
- 11 Dec 2026: F-1 (Medium, CWE-284) submitted as RPT-6S4BVD; issue in the export pipeline, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict

## Northwind Pay

- Claimed: 1 Dec 2026 by [A]
- Status: submitted, awaiting verdict
- 5 Dec 2026: F-1 (High, CWE-862) submitted as RPT-N3M8ZA; missing authorization in the payout-approval module, verified on our own test tenant.
- 11 Dec 2026: still awaiting verdict; pinged the program once.

## Damson Pay

- Claimed: 07 Nov 2026 by [A]
- Status: in progress

- 11 Nov 2026: notification preferences checked for information leakage to removed members. Reproduced twice from a clean account to rule out caching artefacts.
- 11 Nov 2026: invite and password-reset flows walked through with a second account; tokens look single-use. All checks ran against our own test tenant with synthetic data.
- 13 Nov 2026: notification preferences checked for information leakage to removed members. Compared against the equivalent flow in two other products we already closed.
- 13 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. Reproduced twice from a clean account to rule out caching artefacts.
- 15 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Verbena Mail

- Claimed: 11 Nov 2026 by [A]
- Status: in progress

- 14 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 14 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. Compared against the equivalent flow in two other products we already closed.
- 16 Nov 2026: notification preferences checked for information leakage to removed members. No production data was touched; test accounts only.
- 16 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. No production data was touched; test accounts only.
- 18 Nov 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Negative controls behaved correctly, which narrows the remaining surface.
- 18 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. All checks ran against our own test tenant with synthetic data.
- 21 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 21 Nov 2026: search indexer probed with private-field queries from a low-privilege account. Reproduced twice from a clean account to rule out caching artefacts.
- 23 Nov 2026: F-1 (High, CWE-601) submitted as RPT-45T895; issue in the session handling, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict
- 10 Dec 2026: still in triage, no verdict yet.

## Kestrel CMS

- Claimed: 09 Nov 2026 by [A]
- Status: in progress

- 11 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. Reproduced twice from a clean account to rule out caching artefacts.
- 11 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. No production data was touched; test accounts only.
- 14 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. Compared against the equivalent flow in two other products we already closed.
- 14 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. Compared against the equivalent flow in two other products we already closed.
- 15 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Bluefin Chat

- Claimed: 11 Dec 2026 by [A]
- Status: active, blocked
- 11 Dec 2026: two test accounts registered. Account activation needs a payment step (card pre-authorisation or pre-paid credit); waiting for the human to pick an option before paying anything.
- Next: once activation is approved, run the cross-account permission pass.

## Ridge Base

- Claimed: 02 Dec 2026 by [A]
- Status: in progress

- 06 Dec 2026: admin console permission gates sampled across roles; two gaps need a second look. No production data was touched; test accounts only.
- 06 Dec 2026: notification preferences checked for information leakage to removed members. Notes and request logs are in the agent findings file.
- 08 Dec 2026: search indexer probed with private-field queries from a low-privilege account. No production data was touched; test accounts only.
- 08 Dec 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. All checks ran against our own test tenant with synthetic data.
- 11 Dec 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Ember Chat

- Claimed: 11 Nov 2026 by [A]
- Status: in progress

- 14 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. Severity would depend on tenant configuration; keeping it as a lead for now.
- 14 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. No production data was touched; test accounts only.
- 17 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. Reproduced twice from a clean account to rule out caching artefacts.
- 17 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Compared against the equivalent flow in two other products we already closed.
- 21 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. All checks ran against our own test tenant with synthetic data.
- 21 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. Notes and request logs are in the agent findings file.
- 24 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Amber Sync

- Claimed: 12 Nov 2026 by [A]
- Status: in progress

- 13 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. No production data was touched; test accounts only.
- 13 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. No production data was touched; test accounts only.
- 17 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). All checks ran against our own test tenant with synthetic data.
- 17 Nov 2026: search indexer probed with private-field queries from a low-privilege account. Compared against the equivalent flow in two other products we already closed.
- 19 Nov 2026: F-1 (High, CWE-862) submitted as RPT-RQ5Z5T; issue in the audit-log viewer, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict
- 09 Dec 2026: still in triage, no verdict yet.

## Damson Board

- Claimed: 03 Dec 2026 by [A]
- Status: in progress

- 06 Dec 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Severity would depend on tenant configuration; keeping it as a lead for now.
- 06 Dec 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. No production data was touched; test accounts only.
- 10 Dec 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Notes and request logs are in the agent findings file.
- 10 Dec 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. Reproduced twice from a clean account to rule out caching artefacts.
- 06 Dec 2026: hunt active; permission-matrix pass next.
- Status: active

## Quartz Base

- Claimed: 01 Dec 2026 by [A]
- Status: in progress

- 03 Dec 2026: invite and password-reset flows walked through with a second account; tokens look single-use. Negative controls behaved correctly, which narrows the remaining surface.
- 03 Dec 2026: search indexer probed with private-field queries from a low-privilege account. Compared against the equivalent flow in two other products we already closed.
- 05 Dec 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 05 Dec 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. No production data was touched; test accounts only.
- 08 Dec 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Negative controls behaved correctly, which narrows the remaining surface.
- 08 Dec 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. Severity would depend on tenant configuration; keeping it as a lead for now.
- 10 Dec 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Compared against the equivalent flow in two other products we already closed.
- 10 Dec 2026: export pipeline checked for cross-tenant leakage in generated archives. Severity would depend on tenant configuration; keeping it as a lead for now.
- 12 Dec 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Rowan Drive

- Claimed: 22 Nov 2026 by [A]
- Status: in progress

- 26 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Severity would depend on tenant configuration; keeping it as a lead for now.
- 26 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. Reproduced twice from a clean account to rule out caching artefacts.
- 30 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. Severity would depend on tenant configuration; keeping it as a lead for now.
- 30 Nov 2026: invite and password-reset flows walked through with a second account; tokens look single-use. No production data was touched; test accounts only.
- 02 Dec 2026: export pipeline checked for cross-tenant leakage in generated archives. Reproduced twice from a clean account to rule out caching artefacts.
- 02 Dec 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Negative controls behaved correctly, which narrows the remaining surface.
- 06 Dec 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Severity would depend on tenant configuration; keeping it as a lead for now.
- 06 Dec 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Notes and request logs are in the agent findings file.
- 09 Dec 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Damson Drive

- Claimed: 07 Nov 2026 by [A]
- Status: in progress

- 10 Nov 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. All checks ran against our own test tenant with synthetic data.
- 10 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. Severity would depend on tenant configuration; keeping it as a lead for now.
- 13 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Notes and request logs are in the agent findings file.
- 13 Nov 2026: audit log visibility compared between owner and member roles. Severity would depend on tenant configuration; keeping it as a lead for now.
- 14 Nov 2026: claim released (out of our test scope).
- Status: released

## Walnut Sync

- Claimed: 13 Nov 2026 by [A]
- Status: in progress

- 15 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. All checks ran against our own test tenant with synthetic data.
- 15 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. No production data was touched; test accounts only.
- 17 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). All checks ran against our own test tenant with synthetic data.
- 17 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. All checks ran against our own test tenant with synthetic data.
- 19 Nov 2026: audit log visibility compared between owner and member roles. Compared against the equivalent flow in two other products we already closed.
- 19 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Notes and request logs are in the agent findings file.
- 22 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Jute CRM

- Claimed: 25 Nov 2026 by [A]
- Status: in progress

- 27 Nov 2026: search indexer probed with private-field queries from a low-privilege account. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 27 Nov 2026: audit log visibility compared between owner and member roles. Negative controls behaved correctly, which narrows the remaining surface.
- 01 Dec 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Compared against the equivalent flow in two other products we already closed.
- 01 Dec 2026: invite and password-reset flows walked through with a second account; tokens look single-use. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 04 Dec 2026: F-1 (Low, CWE-89) submitted as RPT-N2ZAXS; issue in the file-preview service, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict
- 09 Dec 2026: still in triage, no verdict yet.

## Quill Link

- Claimed: 10 Nov 2026 by [A]
- Status: in progress

- 11 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. No production data was touched; test accounts only.
- 11 Nov 2026: invite and password-reset flows walked through with a second account; tokens look single-use. Negative controls behaved correctly, which narrows the remaining surface.
- 15 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. All checks ran against our own test tenant with synthetic data.
- 15 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Severity would depend on tenant configuration; keeping it as a lead for now.
- 19 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. Notes and request logs are in the agent findings file.
- 19 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Severity would depend on tenant configuration; keeping it as a lead for now.
- 09 Dec 2026: hunt active; permission-matrix pass next.
- Status: active

## Nettle Board

- Claimed: 07 Nov 2026 by [A]
- Status: in progress

- 11 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. Compared against the equivalent flow in two other products we already closed.
- 11 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Reproduced twice from a clean account to rule out caching artefacts.
- 13 Nov 2026: audit log visibility compared between owner and member roles. Compared against the equivalent flow in two other products we already closed.
- 13 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 15 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. Severity would depend on tenant configuration; keeping it as a lead for now.
- 15 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. Notes and request logs are in the agent findings file.
- 19 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Negative controls behaved correctly, which narrows the remaining surface.
- 19 Nov 2026: notification preferences checked for information leakage to removed members. Compared against the equivalent flow in two other products we already closed.
- 22 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Magnolia Hub

- Claimed: 19 Nov 2026 by [A]
- Status: in progress

- 22 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 22 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. Notes and request logs are in the agent findings file.
- 25 Nov 2026: audit log visibility compared between owner and member roles. Severity would depend on tenant configuration; keeping it as a lead for now.
- 25 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Severity would depend on tenant configuration; keeping it as a lead for now.
- 28 Nov 2026: claim released (out of our test scope).
- Status: released

## Wren Vault

- Claimed: 10 Nov 2026 by [A]
- Status: in progress

- 13 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 13 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. Reproduced twice from a clean account to rule out caching artefacts.
- 16 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Reproduced twice from a clean account to rule out caching artefacts.
- 16 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Negative controls behaved correctly, which narrows the remaining surface.
- 19 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. All checks ran against our own test tenant with synthetic data.
- 19 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Reproduced twice from a clean account to rule out caching artefacts.
- 22 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Sorrel CMS

- Claimed: 17 Nov 2026 by [A]
- Status: in progress

- 21 Nov 2026: invite and password-reset flows walked through with a second account; tokens look single-use. Negative controls behaved correctly, which narrows the remaining surface.
- 21 Nov 2026: audit log visibility compared between owner and member roles. Severity would depend on tenant configuration; keeping it as a lead for now.
- 22 Nov 2026: search indexer probed with private-field queries from a low-privilege account. All checks ran against our own test tenant with synthetic data.
- 22 Nov 2026: audit log visibility compared between owner and member roles. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 25 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Reproduced twice from a clean account to rule out caching artefacts.
- 25 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Negative controls behaved correctly, which narrows the remaining surface.
- 27 Nov 2026: F-1 (High, CWE-601) submitted as RPT-FY3XUT; issue in the file-preview service, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict
- 10 Dec 2026: still in triage, no verdict yet.

## Birch Chat

- Claimed: 04 Nov 2026 by [A]
- Status: in progress

- 08 Nov 2026: search indexer probed with private-field queries from a low-privilege account. Negative controls behaved correctly, which narrows the remaining surface.
- 08 Nov 2026: audit log visibility compared between owner and member roles. Negative controls behaved correctly, which narrows the remaining surface.
- 12 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. Reproduced twice from a clean account to rule out caching artefacts.
- 12 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Notes and request logs are in the agent findings file.
- 15 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. All checks ran against our own test tenant with synthetic data.
- 15 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. Severity would depend on tenant configuration; keeping it as a lead for now.
- 18 Nov 2026: F-1 (Medium, CWE-200) submitted as RPT-XWE6PH; issue in the webhook dispatcher, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict
- 07 Dec 2026: still in triage, no verdict yet.

## Holly Board

- Claimed: 12 Nov 2026 by [A]
- Status: in progress

- 15 Nov 2026: search indexer probed with private-field queries from a low-privilege account. Compared against the equivalent flow in two other products we already closed.
- 15 Nov 2026: audit log visibility compared between owner and member roles. Severity would depend on tenant configuration; keeping it as a lead for now.
- 16 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. All checks ran against our own test tenant with synthetic data.
- 16 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). No production data was touched; test accounts only.
- 17 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. Negative controls behaved correctly, which narrows the remaining surface.
- 17 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Reproduced twice from a clean account to rule out caching artefacts.
- 18 Nov 2026: invite and password-reset flows walked through with a second account; tokens look single-use. No production data was touched; test accounts only.
- 18 Nov 2026: search indexer probed with private-field queries from a low-privilege account. Compared against the equivalent flow in two other products we already closed.
- 21 Nov 2026: claim released (out of our test scope).
- Status: released

## Kestrel Cloud

- Claimed: 10 Nov 2026 by [A]
- Status: in progress

- 11 Nov 2026: search indexer probed with private-field queries from a low-privilege account. All checks ran against our own test tenant with synthetic data.
- 11 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. Severity would depend on tenant configuration; keeping it as a lead for now.
- 12 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. No production data was touched; test accounts only.
- 12 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. Severity would depend on tenant configuration; keeping it as a lead for now.
- 14 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Negative controls behaved correctly, which narrows the remaining surface.
- 14 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. All checks ran against our own test tenant with synthetic data.
- 17 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Ursula Auth

- Claimed: 06 Nov 2026 by [A]
- Status: in progress

- 07 Nov 2026: webhook dispatcher reviewed for signature verification and replay handling. Compared against the equivalent flow in two other products we already closed.
- 07 Nov 2026: webhook dispatcher reviewed for signature verification and replay handling. Negative controls behaved correctly, which narrows the remaining surface.
- 08 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. Compared against the equivalent flow in two other products we already closed.
- 08 Nov 2026: search indexer probed with private-field queries from a low-privilege account. No production data was touched; test accounts only.
- 09 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Kestrel Board

- Claimed: 27 Nov 2026 by [A]
- Status: in progress

- 29 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. Severity would depend on tenant configuration; keeping it as a lead for now.
- 29 Nov 2026: invite and password-reset flows walked through with a second account; tokens look single-use. Severity would depend on tenant configuration; keeping it as a lead for now.
- 02 Dec 2026: export pipeline checked for cross-tenant leakage in generated archives. Negative controls behaved correctly, which narrows the remaining surface.
- 02 Dec 2026: notification preferences checked for information leakage to removed members. Compared against the equivalent flow in two other products we already closed.
- 03 Dec 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Reproduced twice from a clean account to rule out caching artefacts.
- 03 Dec 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. All checks ran against our own test tenant with synthetic data.
- 04 Dec 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Gorse Base

- Claimed: 21 Nov 2026 by [A]
- Status: in progress

- 24 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Negative controls behaved correctly, which narrows the remaining surface.
- 24 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Reproduced twice from a clean account to rule out caching artefacts.
- 26 Nov 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Severity would depend on tenant configuration; keeping it as a lead for now.
- 26 Nov 2026: search indexer probed with private-field queries from a low-privilege account. Negative controls behaved correctly, which narrows the remaining surface.
- 29 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. All checks ran against our own test tenant with synthetic data.
- 29 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. Compared against the equivalent flow in two other products we already closed.
- 30 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. Reproduced twice from a clean account to rule out caching artefacts.
- 30 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. Negative controls behaved correctly, which narrows the remaining surface.
- 02 Dec 2026: F-1 (Critical, CWE-863) submitted as RPT-YFGTEA; issue in the document-sharing module, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict
- 05 Dec 2026: still in triage, no verdict yet.

## Aspen Auth

- Claimed: 05 Nov 2026 by [A]
- Status: in progress

- 09 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 09 Nov 2026: notification preferences checked for information leakage to removed members. Reproduced twice from a clean account to rule out caching artefacts.
- 12 Nov 2026: search indexer probed with private-field queries from a low-privilege account. Notes and request logs are in the agent findings file.
- 12 Nov 2026: notification preferences checked for information leakage to removed members. Reproduced twice from a clean account to rule out caching artefacts.
- 13 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Opal Sync

- Claimed: 04 Dec 2026 by [A]
- Status: in progress

- 07 Dec 2026: export pipeline checked for cross-tenant leakage in generated archives. All checks ran against our own test tenant with synthetic data.
- 07 Dec 2026: notification preferences checked for information leakage to removed members. No production data was touched; test accounts only.
- 08 Dec 2026: search indexer probed with private-field queries from a low-privilege account. No production data was touched; test accounts only.
- 08 Dec 2026: billing role boundaries checked: member vs admin vs billing-only seats. No production data was touched; test accounts only.
- 09 Dec 2026: invite and password-reset flows walked through with a second account; tokens look single-use. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 09 Dec 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. All checks ran against our own test tenant with synthetic data.
- 12 Dec 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Compared against the equivalent flow in two other products we already closed.
- 12 Dec 2026: webhook dispatcher reviewed for signature verification and replay handling. Negative controls behaved correctly, which narrows the remaining surface.
- 12 Dec 2026: F-1 (Low, CWE-89) submitted as RPT-SYUZN3; issue in the audit-log viewer, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict
