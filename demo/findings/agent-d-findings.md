# Findings — agent [D] (synthetic demo)

> SYNTHETIC DEMO DATA — every target, finding, date and report ID in this file is invented for demonstration. No real systems, vulnerabilities, credentials or personal data.

## Ember Sync

- Claimed: 08 Nov 2026 by [D]
- Status: in progress

- 12 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. Reproduced twice from a clean account to rule out caching artefacts.
- 12 Nov 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Compared against the equivalent flow in two other products we already closed.
- 14 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. Compared against the equivalent flow in two other products we already closed.
- 14 Nov 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Severity would depend on tenant configuration; keeping it as a lead for now.
- 15 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Compared against the equivalent flow in two other products we already closed.
- 15 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. Compared against the equivalent flow in two other products we already closed.
- 17 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 17 Nov 2026: notification preferences checked for information leakage to removed members. Notes and request logs are in the agent findings file.
- 20 Nov 2026: F-1 (Critical, CWE-862) submitted as RPT-HAFW8C; issue in the export pipeline, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict
- 08 Dec 2026: still in triage, no verdict yet.

## Aspen Chat

- Claimed: 14 Nov 2026 by [D]
- Status: in progress

- 15 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 15 Nov 2026: audit log visibility compared between owner and member roles. Negative controls behaved correctly, which narrows the remaining surface.
- 18 Nov 2026: audit log visibility compared between owner and member roles. Notes and request logs are in the agent findings file.
- 18 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. Severity would depend on tenant configuration; keeping it as a lead for now.
- 20 Nov 2026: F-1 (Critical, CWE-284) submitted as RPT-BCVX9X; issue in the document-sharing module, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict
- 11 Dec 2026: still in triage, no verdict yet.

## Zinc Forms

- Claimed: 03 Nov 2026 by [D]
- Status: in progress

- 07 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. Reproduced twice from a clean account to rule out caching artefacts.
- 07 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 10 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. Reproduced twice from a clean account to rule out caching artefacts.
- 10 Nov 2026: audit log visibility compared between owner and member roles. Notes and request logs are in the agent findings file.
- 13 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. No production data was touched; test accounts only.
- 13 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. All checks ran against our own test tenant with synthetic data.
- 14 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. No production data was touched; test accounts only.
- 14 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. No production data was touched; test accounts only.
- 15 Nov 2026: claim released (out of our test scope).
- Status: released

## Verbena Forms

- Claimed: 04 Nov 2026 by [D]
- Status: in progress

- 05 Nov 2026: invite and password-reset flows walked through with a second account; tokens look single-use. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 05 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. Notes and request logs are in the agent findings file.
- 08 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. Reproduced twice from a clean account to rule out caching artefacts.
- 08 Nov 2026: search indexer probed with private-field queries from a low-privilege account. All checks ran against our own test tenant with synthetic data.
- 09 Nov 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Notes and request logs are in the agent findings file.
- 09 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. Negative controls behaved correctly, which narrows the remaining surface.
- 10 Nov 2026: audit log visibility compared between owner and member roles. Reproduced twice from a clean account to rule out caching artefacts.
- 10 Nov 2026: audit log visibility compared between owner and member roles. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 13 Nov 2026: F-1 (Medium, CWE-434) submitted as RPT-QQM67Q; issue in the session handling, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict
- 05 Dec 2026: still in triage, no verdict yet.

## Xylem Vault

- Claimed: 03 Nov 2026 by [D]
- Status: in progress

- 04 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Reproduced twice from a clean account to rule out caching artefacts.
- 04 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Negative controls behaved correctly, which narrows the remaining surface.
- 08 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. Severity would depend on tenant configuration; keeping it as a lead for now.
- 08 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Negative controls behaved correctly, which narrows the remaining surface.
- 09 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. Reproduced twice from a clean account to rule out caching artefacts.
- 09 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. Compared against the equivalent flow in two other products we already closed.
- 13 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Negative controls behaved correctly, which narrows the remaining surface.
- 13 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. Severity would depend on tenant configuration; keeping it as a lead for now.
- 16 Nov 2026: F-1 (High, CWE-352) submitted as RPT-MQ5MN8; issue in the billing module, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict
- 06 Dec 2026: still in triage, no verdict yet.

## Ridge Forms

- Claimed: 16 Nov 2026 by [D]
- Status: in progress

- 18 Nov 2026: notification preferences checked for information leakage to removed members. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 18 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. Reproduced twice from a clean account to rule out caching artefacts.
- 22 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. No production data was touched; test accounts only.
- 22 Nov 2026: notification preferences checked for information leakage to removed members. Compared against the equivalent flow in two other products we already closed.
- 25 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. Severity would depend on tenant configuration; keeping it as a lead for now.
- 25 Nov 2026: webhook dispatcher reviewed for signature verification and replay handling. All checks ran against our own test tenant with synthetic data.
- 28 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Reproduced twice from a clean account to rule out caching artefacts.
- 28 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Reproduced twice from a clean account to rule out caching artefacts.
- 30 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Yew Forms

- Claimed: 26 Nov 2026 by [D]
- Status: in progress

- 27 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. All checks ran against our own test tenant with synthetic data.
- 27 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. Negative controls behaved correctly, which narrows the remaining surface.
- 01 Dec 2026: admin console permission gates sampled across roles; two gaps need a second look. Notes and request logs are in the agent findings file.
- 01 Dec 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 11 Dec 2026: hunt active; permission-matrix pass next.
- Status: active

## Gorse Board

- Claimed: 21 Nov 2026 by [D]
- Status: in progress

- 25 Nov 2026: audit log visibility compared between owner and member roles. Severity would depend on tenant configuration; keeping it as a lead for now.
- 25 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. No production data was touched; test accounts only.
- 26 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Severity would depend on tenant configuration; keeping it as a lead for now.
- 26 Nov 2026: webhook dispatcher reviewed for signature verification and replay handling. Negative controls behaved correctly, which narrows the remaining surface.
- 08 Dec 2026: hunt active; permission-matrix pass next.
- Status: active

## Aspen Mail

- Claimed: 12 Nov 2026 by [D]
- Status: in progress

- 14 Nov 2026: search indexer probed with private-field queries from a low-privilege account. All checks ran against our own test tenant with synthetic data.
- 14 Nov 2026: notification preferences checked for information leakage to removed members. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 17 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. Compared against the equivalent flow in two other products we already closed.
- 17 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 19 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. No production data was touched; test accounts only.
- 19 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. No production data was touched; test accounts only.
- 20 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Reproduced twice from a clean account to rule out caching artefacts.
- 20 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. All checks ran against our own test tenant with synthetic data.
- 22 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Sable Desk

- Claimed: 22 Nov 2026 by [D]
- Status: in progress

- 26 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 26 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Notes and request logs are in the agent findings file.
- 28 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Compared against the equivalent flow in two other products we already closed.
- 28 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. Severity would depend on tenant configuration; keeping it as a lead for now.
- 01 Dec 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. Negative controls behaved correctly, which narrows the remaining surface.
- 01 Dec 2026: notification preferences checked for information leakage to removed members. Negative controls behaved correctly, which narrows the remaining surface.
- 02 Dec 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Granite Base

- Claimed: 25 Nov 2026 by [D]
- Status: in progress

- 26 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Negative controls behaved correctly, which narrows the remaining surface.
- 26 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Compared against the equivalent flow in two other products we already closed.
- 28 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). No production data was touched; test accounts only.
- 28 Nov 2026: invite and password-reset flows walked through with a second account; tokens look single-use. No production data was touched; test accounts only.
- 01 Dec 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Damson Shop

- Claimed: 03 Dec 2026 by [D]
- Status: in progress

- 07 Dec 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). No production data was touched; test accounts only.
- 07 Dec 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. Negative controls behaved correctly, which narrows the remaining surface.
- 10 Dec 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Notes and request logs are in the agent findings file.
- 10 Dec 2026: audit log visibility compared between owner and member roles. No production data was touched; test accounts only.
- 12 Dec 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 12 Dec 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Compared against the equivalent flow in two other products we already closed.
- 12 Dec 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Briar Auth

- Claimed: 06 Nov 2026 by [D]
- Status: in progress

- 08 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. No production data was touched; test accounts only.
- 08 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. No production data was touched; test accounts only.
- 12 Nov 2026: search indexer probed with private-field queries from a low-privilege account. Notes and request logs are in the agent findings file.
- 12 Nov 2026: notification preferences checked for information leakage to removed members. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 14 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. All checks ran against our own test tenant with synthetic data.
- 14 Nov 2026: notification preferences checked for information leakage to removed members. Negative controls behaved correctly, which narrows the remaining surface.
- 15 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Elder Maps

- Claimed: 14 Nov 2026 by [D]
- Status: in progress

- 15 Nov 2026: webhook dispatcher reviewed for signature verification and replay handling. Severity would depend on tenant configuration; keeping it as a lead for now.
- 15 Nov 2026: notification preferences checked for information leakage to removed members. Negative controls behaved correctly, which narrows the remaining surface.
- 17 Nov 2026: audit log visibility compared between owner and member roles. Negative controls behaved correctly, which narrows the remaining surface.
- 17 Nov 2026: audit log visibility compared between owner and member roles. No production data was touched; test accounts only.
- 21 Nov 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. No production data was touched; test accounts only.
- 21 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. Reproduced twice from a clean account to rule out caching artefacts.
- 22 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Zinnia Pay

- Claimed: 16 Nov 2026 by [D]
- Status: in progress

- 20 Nov 2026: webhook dispatcher reviewed for signature verification and replay handling. Notes and request logs are in the agent findings file.
- 20 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. Notes and request logs are in the agent findings file.
- 22 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. Compared against the equivalent flow in two other products we already closed.
- 22 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. All checks ran against our own test tenant with synthetic data.
- 08 Dec 2026: hunt active; permission-matrix pass next.
- Status: active

## Cobalt Forms

- Claimed: 17 Nov 2026 by [D]
- Status: in progress

- 19 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. No production data was touched; test accounts only.
- 19 Nov 2026: notification preferences checked for information leakage to removed members. Compared against the equivalent flow in two other products we already closed.
- 22 Nov 2026: webhook dispatcher reviewed for signature verification and replay handling. Reproduced twice from a clean account to rule out caching artefacts.
- 22 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. Notes and request logs are in the agent findings file.
- 26 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. All checks ran against our own test tenant with synthetic data.
- 26 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. Severity would depend on tenant configuration; keeping it as a lead for now.
- 27 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Tern Drive

- Claimed: 09 Nov 2026 by [D]
- Status: in progress

- 11 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. No production data was touched; test accounts only.
- 11 Nov 2026: webhook dispatcher reviewed for signature verification and replay handling. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 12 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Compared against the equivalent flow in two other products we already closed.
- 12 Nov 2026: audit log visibility compared between owner and member roles. All checks ran against our own test tenant with synthetic data.
- 13 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. Notes and request logs are in the agent findings file.
- 13 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. Severity would depend on tenant configuration; keeping it as a lead for now.
- 15 Nov 2026: claim released (out of our test scope).
- Status: released

## Dahlia Shop

- Claimed: 07 Nov 2026 by [D]
- Status: in progress

- 10 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Notes and request logs are in the agent findings file.
- 10 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. Compared against the equivalent flow in two other products we already closed.
- 12 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Severity would depend on tenant configuration; keeping it as a lead for now.
- 12 Nov 2026: notification preferences checked for information leakage to removed members. Severity would depend on tenant configuration; keeping it as a lead for now.
- 15 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. Negative controls behaved correctly, which narrows the remaining surface.
- 15 Nov 2026: notification preferences checked for information leakage to removed members. All checks ran against our own test tenant with synthetic data.
- 16 Nov 2026: claim released (out of our test scope).
- Status: released

## Poplar Notes

- Claimed: 22 Nov 2026 by [D]
- Status: in progress

- 24 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Reproduced twice from a clean account to rule out caching artefacts.
- 24 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. Compared against the equivalent flow in two other products we already closed.
- 27 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. All checks ran against our own test tenant with synthetic data.
- 27 Nov 2026: invite and password-reset flows walked through with a second account; tokens look single-use. Negative controls behaved correctly, which narrows the remaining surface.
- 28 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. Reproduced twice from a clean account to rule out caching artefacts.
- 28 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. All checks ran against our own test tenant with synthetic data.
- 01 Dec 2026: file-upload path reviewed for type checks and storage isolation between tenants. Reproduced twice from a clean account to rule out caching artefacts.
- 01 Dec 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. No production data was touched; test accounts only.
- 04 Dec 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Kelp Pay

- Claimed: 08 Nov 2026 by [D]
- Status: in progress

- 10 Nov 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Notes and request logs are in the agent findings file.
- 10 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 13 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 13 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. Negative controls behaved correctly, which narrows the remaining surface.
- 16 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. Compared against the equivalent flow in two other products we already closed.
- 16 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. Notes and request logs are in the agent findings file.
- 17 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. Negative controls behaved correctly, which narrows the remaining surface.
- 17 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Severity would depend on tenant configuration; keeping it as a lead for now.
- 18 Nov 2026: F-1 (High, CWE-352) submitted as RPT-BTSHYF; issue in the webhook dispatcher, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict
- 09 Dec 2026: still in triage, no verdict yet.

## Ember Cloud

- Claimed: 19 Nov 2026 by [D]
- Status: in progress

- 20 Nov 2026: notification preferences checked for information leakage to removed members. No production data was touched; test accounts only.
- 20 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. Compared against the equivalent flow in two other products we already closed.
- 24 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Compared against the equivalent flow in two other products we already closed.
- 24 Nov 2026: webhook dispatcher reviewed for signature verification and replay handling. Reproduced twice from a clean account to rule out caching artefacts.
- 27 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Amber Chat

- Claimed: 28 Nov 2026 by [D]
- Status: in progress

- 01 Dec 2026: file-upload path reviewed for type checks and storage isolation between tenants. Compared against the equivalent flow in two other products we already closed.
- 01 Dec 2026: billing role boundaries checked: member vs admin vs billing-only seats. No production data was touched; test accounts only.
- 05 Dec 2026: webhook dispatcher reviewed for signature verification and replay handling. Notes and request logs are in the agent findings file.
- 05 Dec 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Compared against the equivalent flow in two other products we already closed.
- 07 Dec 2026: webhook dispatcher reviewed for signature verification and replay handling. Reproduced twice from a clean account to rule out caching artefacts.
- 07 Dec 2026: audit log visibility compared between owner and member roles. Reproduced twice from a clean account to rule out caching artefacts.
- 10 Dec 2026: hunt active; permission-matrix pass next.
- Status: active

## Zephyr Shop

- Claimed: 11 Nov 2026 by [D]
- Status: in progress

- 14 Nov 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Compared against the equivalent flow in two other products we already closed.
- 14 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Negative controls behaved correctly, which narrows the remaining surface.
- 15 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. No production data was touched; test accounts only.
- 15 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. All checks ran against our own test tenant with synthetic data.
- 19 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Compared against the equivalent flow in two other products we already closed.
- 19 Nov 2026: notification preferences checked for information leakage to removed members. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 21 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. Negative controls behaved correctly, which narrows the remaining surface.
- 21 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Compared against the equivalent flow in two other products we already closed.
- 23 Nov 2026: F-1 (High, CWE-284) submitted as RPT-AR2BTA; issue in the notification service, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict
- 09 Dec 2026: still in triage, no verdict yet.

## Willow Cloud

- Claimed: 06 Dec 2026 by [D]
- Status: in progress

- 09 Dec 2026: export pipeline checked for cross-tenant leakage in generated archives. Compared against the equivalent flow in two other products we already closed.
- 09 Dec 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). All checks ran against our own test tenant with synthetic data.
- 12 Dec 2026: invite and password-reset flows walked through with a second account; tokens look single-use. Negative controls behaved correctly, which narrows the remaining surface.
- 12 Dec 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 12 Dec 2026: search indexer probed with private-field queries from a low-privilege account. No production data was touched; test accounts only.
- 12 Dec 2026: billing role boundaries checked: member vs admin vs billing-only seats. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 10 Dec 2026: hunt active; permission-matrix pass next.
- Status: active

## Ember Pay

- Claimed: 16 Nov 2026 by [D]
- Status: in progress

- 20 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. Reproduced twice from a clean account to rule out caching artefacts.
- 20 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Negative controls behaved correctly, which narrows the remaining surface.
- 24 Nov 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Compared against the equivalent flow in two other products we already closed.
- 24 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. Compared against the equivalent flow in two other products we already closed.
- 25 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. Compared against the equivalent flow in two other products we already closed.
- 25 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. Compared against the equivalent flow in two other products we already closed.
- 28 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Umber Maps

- Claimed: 13 Nov 2026 by [D]
- Status: in progress

- 17 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. No production data was touched; test accounts only.
- 17 Nov 2026: notification preferences checked for information leakage to removed members. Notes and request logs are in the agent findings file.
- 19 Nov 2026: notification preferences checked for information leakage to removed members. Negative controls behaved correctly, which narrows the remaining surface.
- 19 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. Reproduced twice from a clean account to rule out caching artefacts.
- 22 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. No production data was touched; test accounts only.
- 22 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Negative controls behaved correctly, which narrows the remaining surface.
- 25 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Tern Sync

- Claimed: 10 Nov 2026 by [D]
- Status: in progress

- 11 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. Notes and request logs are in the agent findings file.
- 11 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. Compared against the equivalent flow in two other products we already closed.
- 15 Nov 2026: search indexer probed with private-field queries from a low-privilege account. Notes and request logs are in the agent findings file.
- 15 Nov 2026: search indexer probed with private-field queries from a low-privilege account. No production data was touched; test accounts only.
- 17 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. Notes and request logs are in the agent findings file.
- 17 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 18 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. No production data was touched; test accounts only.
- 18 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. All checks ran against our own test tenant with synthetic data.
- 10 Dec 2026: hunt active; permission-matrix pass next.
- Status: active

## Kelp Cloud

- Claimed: 11 Nov 2026 by [D]
- Status: in progress

- 12 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Severity would depend on tenant configuration; keeping it as a lead for now.
- 12 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 15 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. Severity would depend on tenant configuration; keeping it as a lead for now.
- 15 Nov 2026: webhook dispatcher reviewed for signature verification and replay handling. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 18 Nov 2026: search indexer probed with private-field queries from a low-privilege account. Negative controls behaved correctly, which narrows the remaining surface.
- 18 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Notes and request logs are in the agent findings file.
- 21 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. Reproduced twice from a clean account to rule out caching artefacts.
- 21 Nov 2026: search indexer probed with private-field queries from a low-privilege account. Severity would depend on tenant configuration; keeping it as a lead for now.
- 10 Dec 2026: hunt active; permission-matrix pass next.
- Status: active

## Harborline DB

- Claimed: 20 Nov 2026 by [D]
- Status: active
- 21 Nov 2026: waiting for the test tenant to be provisioned; support ticket opened. Will continue once the tenant is ready.

## Nettle Mail

- Claimed: 15 Nov 2026 by [D]
- Status: in progress

- 18 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. All checks ran against our own test tenant with synthetic data.
- 18 Nov 2026: invite and password-reset flows walked through with a second account; tokens look single-use. Compared against the equivalent flow in two other products we already closed.
- 22 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. Negative controls behaved correctly, which narrows the remaining surface.
- 22 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. No production data was touched; test accounts only.
- 23 Nov 2026: F-1 (Medium, CWE-918) submitted as RPT-QQJTDZ; issue in the audit-log viewer, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict
- 10 Dec 2026: still in triage, no verdict yet.

## Mica Link

- Claimed: 12 Nov 2026 by [D]
- Status: in progress

- 15 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 15 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. Compared against the equivalent flow in two other products we already closed.
- 16 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Severity would depend on tenant configuration; keeping it as a lead for now.
- 16 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. Compared against the equivalent flow in two other products we already closed.
- 19 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. Notes and request logs are in the agent findings file.
- 19 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. Negative controls behaved correctly, which narrows the remaining surface.
- 22 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Amber Hub

- Claimed: 10 Nov 2026 by [D]
- Status: in progress

- 13 Nov 2026: webhook dispatcher reviewed for signature verification and replay handling. No production data was touched; test accounts only.
- 13 Nov 2026: search indexer probed with private-field queries from a low-privilege account. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 15 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Negative controls behaved correctly, which narrows the remaining surface.
- 15 Nov 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Reproduced twice from a clean account to rule out caching artefacts.
- 06 Dec 2026: hunt active; permission-matrix pass next.
- Status: active

## Mica Hub

- Claimed: 29 Nov 2026 by [D]
- Status: in progress

- 02 Dec 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. Compared against the equivalent flow in two other products we already closed.
- 02 Dec 2026: export pipeline checked for cross-tenant leakage in generated archives. All checks ran against our own test tenant with synthetic data.
- 06 Dec 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Notes and request logs are in the agent findings file.
- 06 Dec 2026: webhook dispatcher reviewed for signature verification and replay handling. Reproduced twice from a clean account to rule out caching artefacts.
- 09 Dec 2026: F-1 (Critical, CWE-79) submitted as RPT-XXHUAK; issue in the export pipeline, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict
- 10 Dec 2026: still in triage, no verdict yet.

## Onyx Maps

- Claimed: 13 Nov 2026 by [D]
- Status: in progress

- 16 Nov 2026: audit log visibility compared between owner and member roles. Compared against the equivalent flow in two other products we already closed.
- 16 Nov 2026: invite and password-reset flows walked through with a second account; tokens look single-use. Negative controls behaved correctly, which narrows the remaining surface.
- 20 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. Notes and request logs are in the agent findings file.
- 20 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. Severity would depend on tenant configuration; keeping it as a lead for now.
- 23 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. No production data was touched; test accounts only.
- 23 Nov 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Reproduced twice from a clean account to rule out caching artefacts.
- 26 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. No production data was touched; test accounts only.
- 26 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 10 Dec 2026: hunt active; permission-matrix pass next.
- Status: active

## Wren Shop

- Claimed: 10 Nov 2026 by [D]
- Status: in progress

- 13 Nov 2026: notification preferences checked for information leakage to removed members. No production data was touched; test accounts only.
- 13 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 16 Nov 2026: audit log visibility compared between owner and member roles. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 16 Nov 2026: notification preferences checked for information leakage to removed members. Reproduced twice from a clean account to rule out caching artefacts.
- 17 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. No production data was touched; test accounts only.
- 17 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. Negative controls behaved correctly, which narrows the remaining surface.
- 10 Dec 2026: hunt active; permission-matrix pass next.
- Status: active

## Garnet Base

- Claimed: 07 Nov 2026 by [D]
- Status: in progress

- 08 Nov 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Negative controls behaved correctly, which narrows the remaining surface.
- 08 Nov 2026: audit log visibility compared between owner and member roles. Severity would depend on tenant configuration; keeping it as a lead for now.
- 10 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 10 Nov 2026: notification preferences checked for information leakage to removed members. Compared against the equivalent flow in two other products we already closed.
- 11 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Severity would depend on tenant configuration; keeping it as a lead for now.
- 11 Nov 2026: search indexer probed with private-field queries from a low-privilege account. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 07 Dec 2026: hunt active; permission-matrix pass next.
- Status: active

## Rowan Desk

- Claimed: 24 Nov 2026 by [D]
- Status: in progress

- 27 Nov 2026: invite and password-reset flows walked through with a second account; tokens look single-use. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 27 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Compared against the equivalent flow in two other products we already closed.
- 28 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. Severity would depend on tenant configuration; keeping it as a lead for now.
- 28 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. Negative controls behaved correctly, which narrows the remaining surface.
- 01 Dec 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Nettle Cloud

- Claimed: 29 Nov 2026 by [D]
- Status: in progress

- 01 Dec 2026: notification preferences checked for information leakage to removed members. Notes and request logs are in the agent findings file.
- 01 Dec 2026: export pipeline checked for cross-tenant leakage in generated archives. Negative controls behaved correctly, which narrows the remaining surface.
- 05 Dec 2026: audit log visibility compared between owner and member roles. Reproduced twice from a clean account to rule out caching artefacts.
- 05 Dec 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 08 Dec 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. All checks ran against our own test tenant with synthetic data.
- 08 Dec 2026: billing role boundaries checked: member vs admin vs billing-only seats. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 09 Dec 2026: file-upload path reviewed for type checks and storage isolation between tenants. Severity would depend on tenant configuration; keeping it as a lead for now.
- 09 Dec 2026: billing role boundaries checked: member vs admin vs billing-only seats. All checks ran against our own test tenant with synthetic data.
- 12 Dec 2026: F-1 (Medium, CWE-863) submitted as RPT-RK4EW3; issue in the file-preview service, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict

## Wren Hub

- Claimed: 04 Nov 2026 by [D]
- Status: in progress

- 06 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 06 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. No production data was touched; test accounts only.
- 08 Nov 2026: search indexer probed with private-field queries from a low-privilege account. Notes and request logs are in the agent findings file.
- 08 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Notes and request logs are in the agent findings file.
- 12 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Negative controls behaved correctly, which narrows the remaining surface.
- 12 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. Compared against the equivalent flow in two other products we already closed.
- 15 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Holly Forms

- Claimed: 15 Nov 2026 by [D]
- Status: in progress

- 19 Nov 2026: notification preferences checked for information leakage to removed members. Reproduced twice from a clean account to rule out caching artefacts.
- 19 Nov 2026: notification preferences checked for information leakage to removed members. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 21 Nov 2026: audit log visibility compared between owner and member roles. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 21 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. No production data was touched; test accounts only.
- 09 Dec 2026: hunt active; permission-matrix pass next.
- Status: active

## Holly Hub

- Claimed: 10 Nov 2026 by [D]
- Status: in progress

- 14 Nov 2026: audit log visibility compared between owner and member roles. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 14 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 16 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Reproduced twice from a clean account to rule out caching artefacts.
- 16 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Negative controls behaved correctly, which narrows the remaining surface.
- 20 Nov 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Negative controls behaved correctly, which narrows the remaining surface.
- 20 Nov 2026: audit log visibility compared between owner and member roles. Compared against the equivalent flow in two other products we already closed.
- 22 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 22 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. Severity would depend on tenant configuration; keeping it as a lead for now.
- 08 Dec 2026: hunt active; permission-matrix pass next.
- Status: active
