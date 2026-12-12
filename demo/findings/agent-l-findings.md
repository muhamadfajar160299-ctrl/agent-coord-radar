# Findings — agent [L] (synthetic demo)

> SYNTHETIC DEMO DATA — every target, finding, date and report ID in this file is invented for demonstration. No real systems, vulnerabilities, credentials or personal data.

## Zephyr Link

- Claimed: 16 Nov 2026 by [L]
- Status: in progress

- 19 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 19 Nov 2026: audit log visibility compared between owner and member roles. No production data was touched; test accounts only.
- 22 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. No production data was touched; test accounts only.
- 22 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. No production data was touched; test accounts only.
- 25 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. Reproduced twice from a clean account to rule out caching artefacts.
- 25 Nov 2026: notification preferences checked for information leakage to removed members. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 12 Dec 2026: hunt active; permission-matrix pass next.
- Status: active

## Jute Drive

- Claimed: 07 Nov 2026 by [L]
- Status: in progress

- 09 Nov 2026: invite and password-reset flows walked through with a second account; tokens look single-use. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 09 Nov 2026: audit log visibility compared between owner and member roles. Severity would depend on tenant configuration; keeping it as a lead for now.
- 11 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. Reproduced twice from a clean account to rule out caching artefacts.
- 11 Nov 2026: search indexer probed with private-field queries from a low-privilege account. Negative controls behaved correctly, which narrows the remaining surface.
- 15 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Severity would depend on tenant configuration; keeping it as a lead for now.
- 15 Nov 2026: notification preferences checked for information leakage to removed members. Severity would depend on tenant configuration; keeping it as a lead for now.
- 17 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. Severity would depend on tenant configuration; keeping it as a lead for now.
- 17 Nov 2026: invite and password-reset flows walked through with a second account; tokens look single-use. Negative controls behaved correctly, which narrows the remaining surface.
- 12 Dec 2026: hunt active; permission-matrix pass next.
- Status: active

## Larch Sync

- Claimed: 27 Nov 2026 by [L]
- Status: in progress

- 30 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. Notes and request logs are in the agent findings file.
- 30 Nov 2026: webhook dispatcher reviewed for signature verification and replay handling. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 02 Dec 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. All checks ran against our own test tenant with synthetic data.
- 02 Dec 2026: search indexer probed with private-field queries from a low-privilege account. All checks ran against our own test tenant with synthetic data.
- 11 Dec 2026: hunt active; permission-matrix pass next.
- Status: active

## Quartz Pay

- Claimed: 30 Nov 2026 by [L]
- Status: in progress

- 02 Dec 2026: export pipeline checked for cross-tenant leakage in generated archives. Reproduced twice from a clean account to rule out caching artefacts.
- 02 Dec 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. No production data was touched; test accounts only.
- 06 Dec 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. Negative controls behaved correctly, which narrows the remaining surface.
- 06 Dec 2026: audit log visibility compared between owner and member roles. Reproduced twice from a clean account to rule out caching artefacts.
- 08 Dec 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. No production data was touched; test accounts only.
- 08 Dec 2026: billing role boundaries checked: member vs admin vs billing-only seats. Compared against the equivalent flow in two other products we already closed.
- 10 Dec 2026: invite and password-reset flows walked through with a second account; tokens look single-use. Severity would depend on tenant configuration; keeping it as a lead for now.
- 10 Dec 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. No production data was touched; test accounts only.
- 11 Dec 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Walnut Base

- Claimed: 06 Nov 2026 by [L]
- Status: in progress

- 08 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. Compared against the equivalent flow in two other products we already closed.
- 08 Nov 2026: webhook dispatcher reviewed for signature verification and replay handling. Compared against the equivalent flow in two other products we already closed.
- 12 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. Compared against the equivalent flow in two other products we already closed.
- 12 Nov 2026: notification preferences checked for information leakage to removed members. Notes and request logs are in the agent findings file.
- 15 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. All checks ran against our own test tenant with synthetic data.
- 15 Nov 2026: webhook dispatcher reviewed for signature verification and replay handling. Negative controls behaved correctly, which narrows the remaining surface.
- 19 Nov 2026: search indexer probed with private-field queries from a low-privilege account. Negative controls behaved correctly, which narrows the remaining surface.
- 19 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. No production data was touched; test accounts only.
- 21 Nov 2026: F-1 (Medium, CWE-200) submitted as RPT-YQPZBE; issue in the webhook dispatcher, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict
- 12 Dec 2026: still in triage, no verdict yet.

## Umber Shop

- Claimed: 21 Nov 2026 by [L]
- Status: in progress

- 24 Nov 2026: invite and password-reset flows walked through with a second account; tokens look single-use. Severity would depend on tenant configuration; keeping it as a lead for now.
- 24 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). No production data was touched; test accounts only.
- 25 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Reproduced twice from a clean account to rule out caching artefacts.
- 25 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 26 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Kestrel Link

- Claimed: 05 Dec 2026 by [L]
- Status: in progress

- 06 Dec 2026: export pipeline checked for cross-tenant leakage in generated archives. Severity would depend on tenant configuration; keeping it as a lead for now.
- 06 Dec 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). No production data was touched; test accounts only.
- 08 Dec 2026: export pipeline checked for cross-tenant leakage in generated archives. Negative controls behaved correctly, which narrows the remaining surface.
- 08 Dec 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. No production data was touched; test accounts only.
- 09 Dec 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Notes and request logs are in the agent findings file.
- 09 Dec 2026: audit log visibility compared between owner and member roles. Reproduced twice from a clean account to rule out caching artefacts.
- 11 Dec 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Heather Cloud

- Claimed: 10 Nov 2026 by [L]
- Status: in progress

- 12 Nov 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Compared against the equivalent flow in two other products we already closed.
- 12 Nov 2026: search indexer probed with private-field queries from a low-privilege account. No production data was touched; test accounts only.
- 13 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. Notes and request logs are in the agent findings file.
- 13 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. No production data was touched; test accounts only.
- 16 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Reproduced twice from a clean account to rule out caching artefacts.
- 16 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Negative controls behaved correctly, which narrows the remaining surface.
- 11 Dec 2026: hunt active; permission-matrix pass next.
- Status: active

## Nimbus Cloud

- Claimed: 27 Nov 2026 by [L]
- Status: in progress

- 30 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Reproduced twice from a clean account to rule out caching artefacts.
- 30 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. No production data was touched; test accounts only.
- 03 Dec 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. Reproduced twice from a clean account to rule out caching artefacts.
- 03 Dec 2026: admin console permission gates sampled across roles; two gaps need a second look. Notes and request logs are in the agent findings file.
- 04 Dec 2026: export pipeline checked for cross-tenant leakage in generated archives. No production data was touched; test accounts only.
- 04 Dec 2026: audit log visibility compared between owner and member roles. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 08 Dec 2026: webhook dispatcher reviewed for signature verification and replay handling. All checks ran against our own test tenant with synthetic data.
- 08 Dec 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). All checks ran against our own test tenant with synthetic data.
- 10 Dec 2026: F-1 (Low, CWE-79) submitted as RPT-BDQHGH; issue in the file-preview service, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict

## Alder Mail

- Claimed: 20 Nov 2026 by [L]
- Status: in progress

- 21 Nov 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Reproduced twice from a clean account to rule out caching artefacts.
- 21 Nov 2026: webhook dispatcher reviewed for signature verification and replay handling. Compared against the equivalent flow in two other products we already closed.
- 22 Nov 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. All checks ran against our own test tenant with synthetic data.
- 22 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Negative controls behaved correctly, which narrows the remaining surface.
- 23 Nov 2026: search indexer probed with private-field queries from a low-privilege account. Compared against the equivalent flow in two other products we already closed.
- 23 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. Reproduced twice from a clean account to rule out caching artefacts.
- 24 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. No production data was touched; test accounts only.
- 24 Nov 2026: audit log visibility compared between owner and member roles. Reproduced twice from a clean account to rule out caching artefacts.
- 26 Nov 2026: F-1 (Medium, CWE-862) submitted as RPT-AP6XFW; issue in the admin console, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict
- 06 Dec 2026: still in triage, no verdict yet.

## Nimbus Desk

- Claimed: 22 Nov 2026 by [L]
- Status: in progress

- 24 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Severity would depend on tenant configuration; keeping it as a lead for now.
- 24 Nov 2026: search indexer probed with private-field queries from a low-privilege account. All checks ran against our own test tenant with synthetic data.
- 26 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. Severity would depend on tenant configuration; keeping it as a lead for now.
- 26 Nov 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Severity would depend on tenant configuration; keeping it as a lead for now.
- 27 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). All checks ran against our own test tenant with synthetic data.
- 27 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Negative controls behaved correctly, which narrows the remaining surface.
- 28 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. No production data was touched; test accounts only.
- 28 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Compared against the equivalent flow in two other products we already closed.
- 30 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Poplar Sync

- Claimed: 27 Nov 2026 by [L]
- Status: in progress

- 01 Dec 2026: admin console permission gates sampled across roles; two gaps need a second look. Severity would depend on tenant configuration; keeping it as a lead for now.
- 01 Dec 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Reproduced twice from a clean account to rule out caching artefacts.
- 05 Dec 2026: export pipeline checked for cross-tenant leakage in generated archives. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 05 Dec 2026: export pipeline checked for cross-tenant leakage in generated archives. Notes and request logs are in the agent findings file.
- 07 Dec 2026: webhook dispatcher reviewed for signature verification and replay handling. Severity would depend on tenant configuration; keeping it as a lead for now.
- 07 Dec 2026: search indexer probed with private-field queries from a low-privilege account. Compared against the equivalent flow in two other products we already closed.
- 09 Dec 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Zinnia Sync

- Claimed: 09 Nov 2026 by [L]
- Status: in progress

- 11 Nov 2026: search indexer probed with private-field queries from a low-privilege account. All checks ran against our own test tenant with synthetic data.
- 11 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. Notes and request logs are in the agent findings file.
- 14 Nov 2026: audit log visibility compared between owner and member roles. No production data was touched; test accounts only.
- 14 Nov 2026: search indexer probed with private-field queries from a low-privilege account. Compared against the equivalent flow in two other products we already closed.
- 12 Dec 2026: hunt active; permission-matrix pass next.
- Status: active

## Nettle Auth

- Claimed: 12 Nov 2026 by [L]
- Status: in progress

- 14 Nov 2026: search indexer probed with private-field queries from a low-privilege account. Notes and request logs are in the agent findings file.
- 14 Nov 2026: invite and password-reset flows walked through with a second account; tokens look single-use. Notes and request logs are in the agent findings file.
- 16 Nov 2026: audit log visibility compared between owner and member roles. All checks ran against our own test tenant with synthetic data.
- 16 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). All checks ran against our own test tenant with synthetic data.
- 18 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. Negative controls behaved correctly, which narrows the remaining surface.
- 18 Nov 2026: audit log visibility compared between owner and member roles. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 22 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 22 Nov 2026: notification preferences checked for information leakage to removed members. Reproduced twice from a clean account to rule out caching artefacts.
- 23 Nov 2026: F-1 (Low, CWE-352) submitted as RPT-RJCH7V; issue in the session handling, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict
- 06 Dec 2026: still in triage, no verdict yet.

## Quartz Drive

- Claimed: 21 Nov 2026 by [L]
- Status: in progress

- 22 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Severity would depend on tenant configuration; keeping it as a lead for now.
- 22 Nov 2026: notification preferences checked for information leakage to removed members. Severity would depend on tenant configuration; keeping it as a lead for now.
- 24 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. All checks ran against our own test tenant with synthetic data.
- 24 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Notes and request logs are in the agent findings file.
- 27 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Kestrel Hub

- Claimed: 20 Nov 2026 by [L]
- Status: in progress

- 23 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. All checks ran against our own test tenant with synthetic data.
- 23 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Notes and request logs are in the agent findings file.
- 24 Nov 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Negative controls behaved correctly, which narrows the remaining surface.
- 24 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Reproduced twice from a clean account to rule out caching artefacts.
- 27 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 27 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. All checks ran against our own test tenant with synthetic data.
- 30 Nov 2026: notification preferences checked for information leakage to removed members. Notes and request logs are in the agent findings file.
- 30 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 01 Dec 2026: F-1 (Medium, CWE-352) submitted as RPT-ZJNCWJ; issue in the session handling, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict
- 12 Dec 2026: still in triage, no verdict yet.

## Linden Base

- Claimed: 07 Nov 2026 by [L]
- Status: in progress

- 11 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. No production data was touched; test accounts only.
- 11 Nov 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Reproduced twice from a clean account to rule out caching artefacts.
- 15 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. All checks ran against our own test tenant with synthetic data.
- 15 Nov 2026: notification preferences checked for information leakage to removed members. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 16 Nov 2026: F-1 (High, CWE-284) submitted as RPT-DER47P; issue in the notification service, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict
- 10 Dec 2026: still in triage, no verdict yet.

## Fern Base

- Claimed: 07 Nov 2026 by [L]
- Status: in progress

- 08 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Negative controls behaved correctly, which narrows the remaining surface.
- 08 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 11 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Notes and request logs are in the agent findings file.
- 11 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. Reproduced twice from a clean account to rule out caching artefacts.
- 12 Nov 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Notes and request logs are in the agent findings file.
- 12 Nov 2026: notification preferences checked for information leakage to removed members. No production data was touched; test accounts only.
- 13 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. Severity would depend on tenant configuration; keeping it as a lead for now.
- 13 Nov 2026: search indexer probed with private-field queries from a low-privilege account. No production data was touched; test accounts only.
- 14 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Damson Mail

- Claimed: 14 Nov 2026 by [L]
- Status: in progress

- 16 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. Notes and request logs are in the agent findings file.
- 16 Nov 2026: webhook dispatcher reviewed for signature verification and replay handling. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 17 Nov 2026: notification preferences checked for information leakage to removed members. Reproduced twice from a clean account to rule out caching artefacts.
- 17 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 19 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Yew Link

- Claimed: 02 Dec 2026 by [L]
- Status: in progress

- 06 Dec 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 06 Dec 2026: billing role boundaries checked: member vs admin vs billing-only seats. Reproduced twice from a clean account to rule out caching artefacts.
- 08 Dec 2026: file-upload path reviewed for type checks and storage isolation between tenants. Reproduced twice from a clean account to rule out caching artefacts.
- 08 Dec 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Severity would depend on tenant configuration; keeping it as a lead for now.
- 11 Dec 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Reproduced twice from a clean account to rule out caching artefacts.
- 11 Dec 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. Severity would depend on tenant configuration; keeping it as a lead for now.
- 12 Dec 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Bluefin Chat

- Claimed: 12 Dec 2026 by [L]
- Status: active
- 12 Dec 2026: recon started on the public surface; sign-up flow mapped, test accounts next.

## Juniper Drive

- Claimed: 12 Nov 2026 by [L]
- Status: in progress

- 16 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Compared against the equivalent flow in two other products we already closed.
- 16 Nov 2026: notification preferences checked for information leakage to removed members. No production data was touched; test accounts only.
- 20 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Reproduced twice from a clean account to rule out caching artefacts.
- 20 Nov 2026: notification preferences checked for information leakage to removed members. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 22 Nov 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Notes and request logs are in the agent findings file.
- 22 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Negative controls behaved correctly, which narrows the remaining surface.
- 24 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. All checks ran against our own test tenant with synthetic data.
- 24 Nov 2026: audit log visibility compared between owner and member roles. Severity would depend on tenant configuration; keeping it as a lead for now.
- 27 Nov 2026: claim released (out of our test scope).
- Status: released

## Umber Auth

- Claimed: 19 Nov 2026 by [L]
- Status: in progress

- 21 Nov 2026: search indexer probed with private-field queries from a low-privilege account. All checks ran against our own test tenant with synthetic data.
- 21 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Compared against the equivalent flow in two other products we already closed.
- 22 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. Notes and request logs are in the agent findings file.
- 22 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. No production data was touched; test accounts only.
- 26 Nov 2026: webhook dispatcher reviewed for signature verification and replay handling. Compared against the equivalent flow in two other products we already closed.
- 26 Nov 2026: audit log visibility compared between owner and member roles. Notes and request logs are in the agent findings file.
- 28 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Ironwood Drive

- Claimed: 22 Nov 2026 by [L]
- Status: in progress

- 23 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. All checks ran against our own test tenant with synthetic data.
- 23 Nov 2026: search indexer probed with private-field queries from a low-privilege account. All checks ran against our own test tenant with synthetic data.
- 27 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. No production data was touched; test accounts only.
- 27 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. Compared against the equivalent flow in two other products we already closed.
- 28 Nov 2026: F-1 (Medium, CWE-352) submitted as RPT-R7E46H; issue in the session handling, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict
- 07 Dec 2026: still in triage, no verdict yet.

## Iris Maps

- Claimed: 03 Dec 2026 by [L]
- Status: in progress

- 07 Dec 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Reproduced twice from a clean account to rule out caching artefacts.
- 07 Dec 2026: invite and password-reset flows walked through with a second account; tokens look single-use. Negative controls behaved correctly, which narrows the remaining surface.
- 08 Dec 2026: notification preferences checked for information leakage to removed members. No production data was touched; test accounts only.
- 08 Dec 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. No production data was touched; test accounts only.
- 10 Dec 2026: F-1 (Medium, CWE-352) submitted as RPT-BNPRW9; issue in the admin console, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict

## Fern Notes

- Claimed: 06 Dec 2026 by [L]
- Status: in progress

- 09 Dec 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. Notes and request logs are in the agent findings file.
- 09 Dec 2026: export pipeline checked for cross-tenant leakage in generated archives. Severity would depend on tenant configuration; keeping it as a lead for now.
- 12 Dec 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Compared against the equivalent flow in two other products we already closed.
- 12 Dec 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Notes and request logs are in the agent findings file.
- 12 Dec 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Compared against the equivalent flow in two other products we already closed.
- 12 Dec 2026: admin console permission gates sampled across roles; two gaps need a second look. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 12 Dec 2026: F-1 (Low, CWE-352) submitted as RPT-Q3BB2D; issue in the search indexer, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict

## Yuca CRM

- Claimed: 30 Nov 2026 by [L]
- Status: in progress

- 02 Dec 2026: billing role boundaries checked: member vs admin vs billing-only seats. Reproduced twice from a clean account to rule out caching artefacts.
- 02 Dec 2026: webhook dispatcher reviewed for signature verification and replay handling. Negative controls behaved correctly, which narrows the remaining surface.
- 04 Dec 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 04 Dec 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. Negative controls behaved correctly, which narrows the remaining surface.
- 06 Dec 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. Negative controls behaved correctly, which narrows the remaining surface.
- 06 Dec 2026: invite and password-reset flows walked through with a second account; tokens look single-use. Compared against the equivalent flow in two other products we already closed.
- 08 Dec 2026: F-1 (Medium, CWE-284) submitted as RPT-J4VQPB; issue in the audit-log viewer, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict
- 10 Dec 2026: still in triage, no verdict yet.

## Northwind Pay

- Status: recon
- 11 Dec 2026: started recon on Northwind Pay checkout flow; mapping the payout states before requesting test accounts.

## Basalt Notes

- Claimed: 03 Dec 2026 by [L]
- Status: in progress

- 04 Dec 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Severity would depend on tenant configuration; keeping it as a lead for now.
- 04 Dec 2026: admin console permission gates sampled across roles; two gaps need a second look. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 08 Dec 2026: audit log visibility compared between owner and member roles. All checks ran against our own test tenant with synthetic data.
- 08 Dec 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Notes and request logs are in the agent findings file.
- 11 Dec 2026: audit log visibility compared between owner and member roles. Compared against the equivalent flow in two other products we already closed.
- 11 Dec 2026: notification preferences checked for information leakage to removed members. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 12 Dec 2026: webhook dispatcher reviewed for signature verification and replay handling. Negative controls behaved correctly, which narrows the remaining surface.
- 12 Dec 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Notes and request logs are in the agent findings file.
- 12 Dec 2026: claim released (out of our test scope).
- Status: released

## Fern CRM

- Claimed: 23 Nov 2026 by [L]
- Status: in progress

- 26 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Reproduced twice from a clean account to rule out caching artefacts.
- 26 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. Notes and request logs are in the agent findings file.
- 30 Nov 2026: notification preferences checked for information leakage to removed members. Compared against the equivalent flow in two other products we already closed.
- 30 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. All checks ran against our own test tenant with synthetic data.
- 03 Dec 2026: audit log visibility compared between owner and member roles. Negative controls behaved correctly, which narrows the remaining surface.
- 03 Dec 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. No production data was touched; test accounts only.
- 05 Dec 2026: claim released (out of our test scope).
- Status: released

## Opal Hub

- Claimed: 15 Nov 2026 by [L]
- Status: in progress

- 16 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. Severity would depend on tenant configuration; keeping it as a lead for now.
- 16 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Reproduced twice from a clean account to rule out caching artefacts.
- 19 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Compared against the equivalent flow in two other products we already closed.
- 19 Nov 2026: notification preferences checked for information leakage to removed members. Negative controls behaved correctly, which narrows the remaining surface.
- 21 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. Severity would depend on tenant configuration; keeping it as a lead for now.
- 21 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Notes and request logs are in the agent findings file.
- 24 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. No production data was touched; test accounts only.
- 24 Nov 2026: search indexer probed with private-field queries from a low-privilege account. All checks ran against our own test tenant with synthetic data.
- 25 Nov 2026: F-1 (High, CWE-284) submitted as RPT-2JDSJU; issue in the billing module, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict
- 10 Dec 2026: still in triage, no verdict yet.

## Clover Pay

- Claimed: 04 Dec 2026 by [L]
- Status: in progress

- 06 Dec 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Compared against the equivalent flow in two other products we already closed.
- 06 Dec 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 08 Dec 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 08 Dec 2026: export pipeline checked for cross-tenant leakage in generated archives. Severity would depend on tenant configuration; keeping it as a lead for now.
- 10 Dec 2026: invite and password-reset flows walked through with a second account; tokens look single-use. Negative controls behaved correctly, which narrows the remaining surface.
- 10 Dec 2026: admin console permission gates sampled across roles; two gaps need a second look. Notes and request logs are in the agent findings file.
- 12 Dec 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Yarrow Mail

- Claimed: 30 Nov 2026 by [L]
- Status: in progress

- 04 Dec 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). No production data was touched; test accounts only.
- 04 Dec 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 05 Dec 2026: export pipeline checked for cross-tenant leakage in generated archives. All checks ran against our own test tenant with synthetic data.
- 05 Dec 2026: search indexer probed with private-field queries from a low-privilege account. Negative controls behaved correctly, which narrows the remaining surface.
- 07 Dec 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Sorrel Base

- Claimed: 04 Nov 2026 by [L]
- Status: in progress

- 07 Nov 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Reproduced twice from a clean account to rule out caching artefacts.
- 07 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. Severity would depend on tenant configuration; keeping it as a lead for now.
- 10 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. Negative controls behaved correctly, which narrows the remaining surface.
- 10 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. Reproduced twice from a clean account to rule out caching artefacts.
- 11 Nov 2026: webhook dispatcher reviewed for signature verification and replay handling. No production data was touched; test accounts only.
- 11 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Negative controls behaved correctly, which narrows the remaining surface.
- 13 Nov 2026: claim released (out of our test scope).
- Status: released

## Kumquat Base

- Claimed: 27 Nov 2026 by [L]
- Status: in progress

- 29 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. All checks ran against our own test tenant with synthetic data.
- 29 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 01 Dec 2026: admin console permission gates sampled across roles; two gaps need a second look. Compared against the equivalent flow in two other products we already closed.
- 01 Dec 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Severity would depend on tenant configuration; keeping it as a lead for now.
- 07 Dec 2026: hunt active; permission-matrix pass next.
- Status: active

## Zinnia Link

- Claimed: 26 Nov 2026 by [L]
- Status: in progress

- 27 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. No production data was touched; test accounts only.
- 27 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Negative controls behaved correctly, which narrows the remaining surface.
- 29 Nov 2026: invite and password-reset flows walked through with a second account; tokens look single-use. Negative controls behaved correctly, which narrows the remaining surface.
- 29 Nov 2026: search indexer probed with private-field queries from a low-privilege account. All checks ran against our own test tenant with synthetic data.
- 30 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Rowan Auth

- Claimed: 02 Dec 2026 by [L]
- Status: in progress

- 05 Dec 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Negative controls behaved correctly, which narrows the remaining surface.
- 05 Dec 2026: search indexer probed with private-field queries from a low-privilege account. All checks ran against our own test tenant with synthetic data.
- 09 Dec 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. Negative controls behaved correctly, which narrows the remaining surface.
- 09 Dec 2026: webhook dispatcher reviewed for signature verification and replay handling. Reproduced twice from a clean account to rule out caching artefacts.
- 12 Dec 2026: admin console permission gates sampled across roles; two gaps need a second look. Compared against the equivalent flow in two other products we already closed.
- 12 Dec 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Severity would depend on tenant configuration; keeping it as a lead for now.
- 12 Dec 2026: webhook dispatcher reviewed for signature verification and replay handling. Compared against the equivalent flow in two other products we already closed.
- 12 Dec 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 12 Dec 2026: F-1 (Medium, CWE-863) submitted as RPT-4GW9U9; issue in the file-preview service, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict

## Ursula Forms

- Claimed: 05 Dec 2026 by [L]
- Status: in progress

- 08 Dec 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. Notes and request logs are in the agent findings file.
- 08 Dec 2026: search indexer probed with private-field queries from a low-privilege account. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 09 Dec 2026: notification preferences checked for information leakage to removed members. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 09 Dec 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Compared against the equivalent flow in two other products we already closed.
- 11 Dec 2026: billing role boundaries checked: member vs admin vs billing-only seats. No production data was touched; test accounts only.
- 11 Dec 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. Notes and request logs are in the agent findings file.
- 12 Dec 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 12 Dec 2026: file-upload path reviewed for type checks and storage isolation between tenants. Notes and request logs are in the agent findings file.
- 12 Dec 2026: F-1 (Medium, CWE-79) submitted as RPT-RD34KA; issue in the session handling, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict

## Xylem Shop

- Claimed: 07 Nov 2026 by [L]
- Status: in progress

- 08 Nov 2026: notification preferences checked for information leakage to removed members. Notes and request logs are in the agent findings file.
- 08 Nov 2026: webhook dispatcher reviewed for signature verification and replay handling. Negative controls behaved correctly, which narrows the remaining surface.
- 11 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. Notes and request logs are in the agent findings file.
- 11 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. No production data was touched; test accounts only.
- 12 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Compared against the equivalent flow in two other products we already closed.
- 12 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. All checks ran against our own test tenant with synthetic data.
- 15 Nov 2026: notification preferences checked for information leakage to removed members. Severity would depend on tenant configuration; keeping it as a lead for now.
- 15 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 10 Dec 2026: hunt active; permission-matrix pass next.
- Status: active

## Heather Vault

- Claimed: 11 Nov 2026 by [L]
- Status: in progress

- 15 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 15 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. Negative controls behaved correctly, which narrows the remaining surface.
- 16 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. Negative controls behaved correctly, which narrows the remaining surface.
- 16 Nov 2026: audit log visibility compared between owner and member roles. No production data was touched; test accounts only.
- 20 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Compared against the equivalent flow in two other products we already closed.
- 20 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. All checks ran against our own test tenant with synthetic data.
- 24 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Reproduced twice from a clean account to rule out caching artefacts.
- 24 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Reproduced twice from a clean account to rule out caching artefacts.
- 26 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Tamarind Desk

- Claimed: 30 Nov 2026 by [L]
- Status: in progress

- 03 Dec 2026: audit log visibility compared between owner and member roles. No production data was touched; test accounts only.
- 03 Dec 2026: admin console permission gates sampled across roles; two gaps need a second look. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 05 Dec 2026: export pipeline checked for cross-tenant leakage in generated archives. Notes and request logs are in the agent findings file.
- 05 Dec 2026: billing role boundaries checked: member vs admin vs billing-only seats. All checks ran against our own test tenant with synthetic data.
- 08 Dec 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Notes and request logs are in the agent findings file.
- 08 Dec 2026: notification preferences checked for information leakage to removed members. Severity would depend on tenant configuration; keeping it as a lead for now.
- 09 Dec 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Zinnia Drive

- Claimed: 08 Nov 2026 by [L]
- Status: in progress

- 11 Nov 2026: search indexer probed with private-field queries from a low-privilege account. Compared against the equivalent flow in two other products we already closed.
- 11 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. Severity would depend on tenant configuration; keeping it as a lead for now.
- 14 Nov 2026: search indexer probed with private-field queries from a low-privilege account. Severity would depend on tenant configuration; keeping it as a lead for now.
- 14 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Notes and request logs are in the agent findings file.
- 17 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed
