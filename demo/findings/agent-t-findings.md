# Findings — agent [T] (synthetic demo)

> SYNTHETIC DEMO DATA — every target, finding, date and report ID in this file is invented for demonstration. No real systems, vulnerabilities, credentials or personal data.

## Aspen CRM

- Claimed: 03 Dec 2026 by [T]
- Status: in progress

- 07 Dec 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Reproduced twice from a clean account to rule out caching artefacts.
- 07 Dec 2026: notification preferences checked for information leakage to removed members. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 10 Dec 2026: file-upload path reviewed for type checks and storage isolation between tenants. Notes and request logs are in the agent findings file.
- 10 Dec 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 06 Dec 2026: hunt active; permission-matrix pass next.
- Status: active

## Mica Pay

- Claimed: 06 Nov 2026 by [T]
- Status: in progress

- 07 Nov 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Reproduced twice from a clean account to rule out caching artefacts.
- 07 Nov 2026: search indexer probed with private-field queries from a low-privilege account. Severity would depend on tenant configuration; keeping it as a lead for now.
- 10 Nov 2026: webhook dispatcher reviewed for signature verification and replay handling. Reproduced twice from a clean account to rule out caching artefacts.
- 10 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Reproduced twice from a clean account to rule out caching artefacts.
- 12 Nov 2026: notification preferences checked for information leakage to removed members. Negative controls behaved correctly, which narrows the remaining surface.
- 12 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Negative controls behaved correctly, which narrows the remaining surface.
- 14 Nov 2026: F-1 (Medium, CWE-200) submitted as RPT-BGF4KC; issue in the session handling, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict
- 12 Dec 2026: still in triage, no verdict yet.

## Birch CRM

- Claimed: 12 Nov 2026 by [T]
- Status: in progress

- 14 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Compared against the equivalent flow in two other products we already closed.
- 14 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. Compared against the equivalent flow in two other products we already closed.
- 16 Nov 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Negative controls behaved correctly, which narrows the remaining surface.
- 16 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. Severity would depend on tenant configuration; keeping it as a lead for now.
- 17 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Notes and request logs are in the agent findings file.
- 17 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Compared against the equivalent flow in two other products we already closed.
- 18 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. Compared against the equivalent flow in two other products we already closed.
- 18 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. Notes and request logs are in the agent findings file.
- 20 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Jasper Link

- Claimed: 06 Dec 2026 by [T]
- Status: in progress

- 07 Dec 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). All checks ran against our own test tenant with synthetic data.
- 07 Dec 2026: file-upload path reviewed for type checks and storage isolation between tenants. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 09 Dec 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Compared against the equivalent flow in two other products we already closed.
- 09 Dec 2026: export pipeline checked for cross-tenant leakage in generated archives. Negative controls behaved correctly, which narrows the remaining surface.
- 12 Dec 2026: file-upload path reviewed for type checks and storage isolation between tenants. Notes and request logs are in the agent findings file.
- 12 Dec 2026: admin console permission gates sampled across roles; two gaps need a second look. No production data was touched; test accounts only.
- 12 Dec 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Tern Desk

- Claimed: 27 Nov 2026 by [T]
- Status: in progress

- 28 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. Compared against the equivalent flow in two other products we already closed.
- 28 Nov 2026: notification preferences checked for information leakage to removed members. Compared against the equivalent flow in two other products we already closed.
- 02 Dec 2026: notification preferences checked for information leakage to removed members. Negative controls behaved correctly, which narrows the remaining surface.
- 02 Dec 2026: audit log visibility compared between owner and member roles. Severity would depend on tenant configuration; keeping it as a lead for now.
- 03 Dec 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Notes and request logs are in the agent findings file.
- 03 Dec 2026: audit log visibility compared between owner and member roles. Negative controls behaved correctly, which narrows the remaining surface.
- 06 Dec 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Ebony Forms

- Claimed: 26 Nov 2026 by [T]
- Status: in progress

- 29 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). All checks ran against our own test tenant with synthetic data.
- 29 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Notes and request logs are in the agent findings file.
- 03 Dec 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. Notes and request logs are in the agent findings file.
- 03 Dec 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. Negative controls behaved correctly, which narrows the remaining surface.
- 05 Dec 2026: search indexer probed with private-field queries from a low-privilege account. Severity would depend on tenant configuration; keeping it as a lead for now.
- 05 Dec 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 07 Dec 2026: notification preferences checked for information leakage to removed members. All checks ran against our own test tenant with synthetic data.
- 07 Dec 2026: file-upload path reviewed for type checks and storage isolation between tenants. Severity would depend on tenant configuration; keeping it as a lead for now.
- 10 Dec 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Clover Desk

- Claimed: 29 Nov 2026 by [T]
- Status: in progress

- 02 Dec 2026: webhook dispatcher reviewed for signature verification and replay handling. Severity would depend on tenant configuration; keeping it as a lead for now.
- 02 Dec 2026: webhook dispatcher reviewed for signature verification and replay handling. Reproduced twice from a clean account to rule out caching artefacts.
- 03 Dec 2026: admin console permission gates sampled across roles; two gaps need a second look. All checks ran against our own test tenant with synthetic data.
- 03 Dec 2026: notification preferences checked for information leakage to removed members. Severity would depend on tenant configuration; keeping it as a lead for now.
- 04 Dec 2026: file-upload path reviewed for type checks and storage isolation between tenants. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 04 Dec 2026: invite and password-reset flows walked through with a second account; tokens look single-use. Notes and request logs are in the agent findings file.
- 07 Dec 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Kiteboard CMS

- Claimed: 3 Dec 2026 by [T]
- Status: closed
- 8 Dec 2026: F-1 (Medium, CWE-200) submitted as RPT-K7X2QD; private-field exposure via the search indexer, verified on our own test tenant.
- 9 Dec 2026: F-1 CLOSED as duplicate of an earlier report; credited on the original. Hunt closed, claim RELEASED — Kiteboard CMS is free for anyone.

## Fern Chat

- Claimed: 04 Nov 2026 by [T]
- Status: in progress

- 07 Nov 2026: invite and password-reset flows walked through with a second account; tokens look single-use. Negative controls behaved correctly, which narrows the remaining surface.
- 07 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. No production data was touched; test accounts only.
- 10 Nov 2026: notification preferences checked for information leakage to removed members. No production data was touched; test accounts only.
- 10 Nov 2026: notification preferences checked for information leakage to removed members. Reproduced twice from a clean account to rule out caching artefacts.
- 12 Nov 2026: F-1 (Medium, CWE-79) submitted as RPT-GWWP2V; issue in the notification service, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict
- 09 Dec 2026: still in triage, no verdict yet.

## Ember Forms

- Claimed: 07 Nov 2026 by [T]
- Status: in progress

- 10 Nov 2026: audit log visibility compared between owner and member roles. No production data was touched; test accounts only.
- 10 Nov 2026: search indexer probed with private-field queries from a low-privilege account. No production data was touched; test accounts only.
- 13 Nov 2026: notification preferences checked for information leakage to removed members. All checks ran against our own test tenant with synthetic data.
- 13 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. All checks ran against our own test tenant with synthetic data.
- 16 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. Compared against the equivalent flow in two other products we already closed.
- 16 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. Severity would depend on tenant configuration; keeping it as a lead for now.
- 17 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Severity would depend on tenant configuration; keeping it as a lead for now.
- 17 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. Reproduced twice from a clean account to rule out caching artefacts.
- 19 Nov 2026: F-1 (High, CWE-352) submitted as RPT-6AHYB3; issue in the document-sharing module, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict
- 12 Dec 2026: still in triage, no verdict yet.

## Slate Maps

- Claimed: 17 Nov 2026 by [T]
- Status: in progress

- 18 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Severity would depend on tenant configuration; keeping it as a lead for now.
- 18 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. Notes and request logs are in the agent findings file.
- 20 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. Reproduced twice from a clean account to rule out caching artefacts.
- 20 Nov 2026: notification preferences checked for information leakage to removed members. Negative controls behaved correctly, which narrows the remaining surface.
- 21 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). No production data was touched; test accounts only.
- 21 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Reproduced twice from a clean account to rule out caching artefacts.
- 23 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Notes and request logs are in the agent findings file.
- 23 Nov 2026: search indexer probed with private-field queries from a low-privilege account. Severity would depend on tenant configuration; keeping it as a lead for now.
- 24 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Indigo Drive

- Claimed: 14 Nov 2026 by [T]
- Status: in progress

- 17 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. Compared against the equivalent flow in two other products we already closed.
- 17 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. All checks ran against our own test tenant with synthetic data.
- 19 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. No production data was touched; test accounts only.
- 19 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 10 Dec 2026: hunt active; permission-matrix pass next.
- Status: active

## Damson Cloud

- Claimed: 03 Nov 2026 by [T]
- Status: in progress

- 06 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Negative controls behaved correctly, which narrows the remaining surface.
- 06 Nov 2026: webhook dispatcher reviewed for signature verification and replay handling. No production data was touched; test accounts only.
- 10 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. No production data was touched; test accounts only.
- 10 Nov 2026: audit log visibility compared between owner and member roles. Notes and request logs are in the agent findings file.
- 12 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Nettle Link

- Claimed: 20 Nov 2026 by [T]
- Status: in progress

- 22 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. No production data was touched; test accounts only.
- 22 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. Negative controls behaved correctly, which narrows the remaining surface.
- 26 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. All checks ran against our own test tenant with synthetic data.
- 26 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 30 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. Severity would depend on tenant configuration; keeping it as a lead for now.
- 30 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. Compared against the equivalent flow in two other products we already closed.
- 03 Dec 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Ulex Hub

- Claimed: 10 Nov 2026 by [T]
- Status: in progress

- 11 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. Negative controls behaved correctly, which narrows the remaining surface.
- 11 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. No production data was touched; test accounts only.
- 14 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 14 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 16 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Notes and request logs are in the agent findings file.
- 16 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Notes and request logs are in the agent findings file.
- 20 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Severity would depend on tenant configuration; keeping it as a lead for now.
- 20 Nov 2026: invite and password-reset flows walked through with a second account; tokens look single-use. Reproduced twice from a clean account to rule out caching artefacts.
- 23 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Rowan Vault

- Claimed: 09 Nov 2026 by [T]
- Status: in progress

- 10 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 10 Nov 2026: invite and password-reset flows walked through with a second account; tokens look single-use. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 11 Nov 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. All checks ran against our own test tenant with synthetic data.
- 11 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Compared against the equivalent flow in two other products we already closed.
- 15 Nov 2026: audit log visibility compared between owner and member roles. Compared against the equivalent flow in two other products we already closed.
- 15 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). All checks ran against our own test tenant with synthetic data.
- 11 Dec 2026: hunt active; permission-matrix pass next.
- Status: active

## Linden Chat

- Claimed: 01 Dec 2026 by [T]
- Status: in progress

- 04 Dec 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). All checks ran against our own test tenant with synthetic data.
- 04 Dec 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Notes and request logs are in the agent findings file.
- 07 Dec 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. Notes and request logs are in the agent findings file.
- 07 Dec 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Notes and request logs are in the agent findings file.
- 10 Dec 2026: search indexer probed with private-field queries from a low-privilege account. Notes and request logs are in the agent findings file.
- 10 Dec 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Negative controls behaved correctly, which narrows the remaining surface.
- 08 Dec 2026: hunt active; permission-matrix pass next.
- Status: active

## Vetch Drive

- Claimed: 02 Dec 2026 by [T]
- Status: in progress

- 06 Dec 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. No production data was touched; test accounts only.
- 06 Dec 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. No production data was touched; test accounts only.
- 10 Dec 2026: export pipeline checked for cross-tenant leakage in generated archives. Compared against the equivalent flow in two other products we already closed.
- 10 Dec 2026: file-upload path reviewed for type checks and storage isolation between tenants. Severity would depend on tenant configuration; keeping it as a lead for now.
- 11 Dec 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Yuca Link

- Claimed: 01 Dec 2026 by [T]
- Status: in progress

- 02 Dec 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. No production data was touched; test accounts only.
- 02 Dec 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 03 Dec 2026: search indexer probed with private-field queries from a low-privilege account. Notes and request logs are in the agent findings file.
- 03 Dec 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Notes and request logs are in the agent findings file.
- 04 Dec 2026: search indexer probed with private-field queries from a low-privilege account. No production data was touched; test accounts only.
- 04 Dec 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. No production data was touched; test accounts only.
- 11 Dec 2026: hunt active; permission-matrix pass next.
- Status: active

## Sorrel Shop

- Claimed: 15 Nov 2026 by [T]
- Status: in progress

- 19 Nov 2026: search indexer probed with private-field queries from a low-privilege account. All checks ran against our own test tenant with synthetic data.
- 19 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. No production data was touched; test accounts only.
- 20 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. Negative controls behaved correctly, which narrows the remaining surface.
- 20 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 22 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Rowan Mail

- Claimed: 25 Nov 2026 by [T]
- Status: in progress

- 29 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. No production data was touched; test accounts only.
- 29 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. Severity would depend on tenant configuration; keeping it as a lead for now.
- 01 Dec 2026: admin console permission gates sampled across roles; two gaps need a second look. No production data was touched; test accounts only.
- 01 Dec 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 03 Dec 2026: search indexer probed with private-field queries from a low-privilege account. All checks ran against our own test tenant with synthetic data.
- 03 Dec 2026: notification preferences checked for information leakage to removed members. All checks ran against our own test tenant with synthetic data.
- 11 Dec 2026: hunt active; permission-matrix pass next.
- Status: active

## Jute Shop

- Claimed: 23 Nov 2026 by [T]
- Status: in progress

- 25 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. Compared against the equivalent flow in two other products we already closed.
- 25 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Reproduced twice from a clean account to rule out caching artefacts.
- 26 Nov 2026: audit log visibility compared between owner and member roles. Severity would depend on tenant configuration; keeping it as a lead for now.
- 26 Nov 2026: two candidate issues under review; verifying each on our own tenant before claiming anything. Notes and request logs are in the agent findings file.
- 28 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 28 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Reproduced twice from a clean account to rule out caching artefacts.
- 02 Dec 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Compared against the equivalent flow in two other products we already closed.
- 02 Dec 2026: notification preferences checked for information leakage to removed members. Notes and request logs are in the agent findings file.
- 04 Dec 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Ember CRM

- Claimed: 12 Nov 2026 by [T]
- Status: in progress

- 14 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Compared against the equivalent flow in two other products we already closed.
- 14 Nov 2026: invite and password-reset flows walked through with a second account; tokens look single-use. Compared against the equivalent flow in two other products we already closed.
- 16 Nov 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Severity would depend on tenant configuration; keeping it as a lead for now.
- 16 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. Negative controls behaved correctly, which narrows the remaining surface.
- 19 Nov 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Severity would depend on tenant configuration; keeping it as a lead for now.
- 19 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. Reproduced twice from a clean account to rule out caching artefacts.
- 22 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. No production data was touched; test accounts only.
- 22 Nov 2026: search indexer probed with private-field queries from a low-privilege account. Compared against the equivalent flow in two other products we already closed.
- 25 Nov 2026: F-1 (High, CWE-79) submitted as RPT-EU3H6D; issue in the admin console, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict
- 12 Dec 2026: still in triage, no verdict yet.

## Ebony Hub

- Claimed: 25 Nov 2026 by [T]
- Status: in progress

- 29 Nov 2026: invite and password-reset flows walked through with a second account; tokens look single-use. Negative controls behaved correctly, which narrows the remaining surface.
- 29 Nov 2026: notification preferences checked for information leakage to removed members. All checks ran against our own test tenant with synthetic data.
- 30 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. No production data was touched; test accounts only.
- 30 Nov 2026: search indexer probed with private-field queries from a low-privilege account. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 02 Dec 2026: file-upload path reviewed for type checks and storage isolation between tenants. Notes and request logs are in the agent findings file.
- 02 Dec 2026: notification preferences checked for information leakage to removed members. No production data was touched; test accounts only.
- 03 Dec 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Severity would depend on tenant configuration; keeping it as a lead for now.
- 03 Dec 2026: search indexer probed with private-field queries from a low-privilege account. Reproduced twice from a clean account to rule out caching artefacts.
- 04 Dec 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Nimbus Drive

- Claimed: 07 Nov 2026 by [T]
- Status: in progress

- 10 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Severity would depend on tenant configuration; keeping it as a lead for now.
- 10 Nov 2026: invite and password-reset flows walked through with a second account; tokens look single-use. Negative controls behaved correctly, which narrows the remaining surface.
- 12 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. No production data was touched; test accounts only.
- 12 Nov 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Compared against the equivalent flow in two other products we already closed.
- 15 Nov 2026: webhook dispatcher reviewed for signature verification and replay handling. Reproduced twice from a clean account to rule out caching artefacts.
- 15 Nov 2026: invite and password-reset flows walked through with a second account; tokens look single-use. Notes and request logs are in the agent findings file.
- 18 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. Reproduced twice from a clean account to rule out caching artefacts.
- 18 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. No production data was touched; test accounts only.
- 21 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Linden Drive

- Claimed: 17 Nov 2026 by [T]
- Status: in progress

- 21 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. Severity would depend on tenant configuration; keeping it as a lead for now.
- 21 Nov 2026: notification preferences checked for information leakage to removed members. Negative controls behaved correctly, which narrows the remaining surface.
- 24 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. Negative controls behaved correctly, which narrows the remaining surface.
- 24 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. Negative controls behaved correctly, which narrows the remaining surface.
- 27 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. Notes and request logs are in the agent findings file.
- 27 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Notes and request logs are in the agent findings file.
- 30 Nov 2026: search indexer probed with private-field queries from a low-privilege account. Compared against the equivalent flow in two other products we already closed.
- 30 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Notes and request logs are in the agent findings file.
- 02 Dec 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Larch Vault

- Claimed: 07 Nov 2026 by [T]
- Status: in progress

- 09 Nov 2026: notification preferences checked for information leakage to removed members. Severity would depend on tenant configuration; keeping it as a lead for now.
- 09 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. All checks ran against our own test tenant with synthetic data.
- 11 Nov 2026: webhook dispatcher reviewed for signature verification and replay handling. Compared against the equivalent flow in two other products we already closed.
- 11 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. All checks ran against our own test tenant with synthetic data.
- 14 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Heather Drive

- Claimed: 05 Nov 2026 by [T]
- Status: in progress

- 06 Nov 2026: notification preferences checked for information leakage to removed members. Notes and request logs are in the agent findings file.
- 06 Nov 2026: invite and password-reset flows walked through with a second account; tokens look single-use. Reproduced twice from a clean account to rule out caching artefacts.
- 09 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. Notes and request logs are in the agent findings file.
- 09 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. Compared against the equivalent flow in two other products we already closed.
- 11 Nov 2026: export pipeline checked for cross-tenant leakage in generated archives. Compared against the equivalent flow in two other products we already closed.
- 11 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. Reproduced twice from a clean account to rule out caching artefacts.
- 12 Dec 2026: hunt active; permission-matrix pass next.
- Status: active

## Jute Link

- Claimed: 18 Nov 2026 by [T]
- Status: in progress

- 19 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. Negative controls behaved correctly, which narrows the remaining surface.
- 19 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Reproduced twice from a clean account to rule out caching artefacts.
- 22 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Compared against the equivalent flow in two other products we already closed.
- 22 Nov 2026: search indexer probed with private-field queries from a low-privilege account. Reproduced twice from a clean account to rule out caching artefacts.
- 25 Nov 2026: F-1 (High, CWE-79) submitted as RPT-6GZQW2; issue in the file-preview service, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict
- 08 Dec 2026: still in triage, no verdict yet.

## Elder Hub

- Claimed: 18 Nov 2026 by [T]
- Status: in progress

- 19 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. Negative controls behaved correctly, which narrows the remaining surface.
- 19 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. Notes and request logs are in the agent findings file.
- 22 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. No production data was touched; test accounts only.
- 22 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. Reproduced twice from a clean account to rule out caching artefacts.
- 25 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. Negative controls behaved correctly, which narrows the remaining surface.
- 25 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. Notes and request logs are in the agent findings file.
- 27 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Ridge CRM

- Claimed: 26 Nov 2026 by [T]
- Status: in progress

- 30 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. All checks ran against our own test tenant with synthetic data.
- 30 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 02 Dec 2026: notification preferences checked for information leakage to removed members. Negative controls behaved correctly, which narrows the remaining surface.
- 02 Dec 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. All checks ran against our own test tenant with synthetic data.
- 04 Dec 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Reproduced twice from a clean account to rule out caching artefacts.
- 04 Dec 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. No production data was touched; test accounts only.
- 08 Dec 2026: export pipeline checked for cross-tenant leakage in generated archives. Notes and request logs are in the agent findings file.
- 08 Dec 2026: file-upload path reviewed for type checks and storage isolation between tenants. No production data was touched; test accounts only.
- 08 Dec 2026: hunt active; permission-matrix pass next.
- Status: active

## Juniper Mail

- Claimed: 11 Nov 2026 by [T]
- Status: in progress

- 12 Nov 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Compared against the equivalent flow in two other products we already closed.
- 12 Nov 2026: audit log visibility compared between owner and member roles. No production data was touched; test accounts only.
- 13 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 13 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. No production data was touched; test accounts only.
- 16 Nov 2026: webhook dispatcher reviewed for signature verification and replay handling. Severity would depend on tenant configuration; keeping it as a lead for now.
- 16 Nov 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. All checks ran against our own test tenant with synthetic data.
- 19 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Kumquat Notes

- Claimed: 08 Nov 2026 by [T]
- Status: in progress

- 12 Nov 2026: notification preferences checked for information leakage to removed members. Compared against the equivalent flow in two other products we already closed.
- 12 Nov 2026: search indexer probed with private-field queries from a low-privilege account. Negative controls behaved correctly, which narrows the remaining surface.
- 14 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Compared against the equivalent flow in two other products we already closed.
- 14 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. Compared against the equivalent flow in two other products we already closed.
- 16 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Notes and request logs are in the agent findings file.
- 16 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Notes and request logs are in the agent findings file.
- 19 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. Notes and request logs are in the agent findings file.
- 19 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Reproduced twice from a clean account to rule out caching artefacts.
- 20 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Elder Drive

- Claimed: 02 Dec 2026 by [T]
- Status: in progress

- 03 Dec 2026: webhook dispatcher reviewed for signature verification and replay handling. No production data was touched; test accounts only.
- 03 Dec 2026: invite and password-reset flows walked through with a second account; tokens look single-use. Severity would depend on tenant configuration; keeping it as a lead for now.
- 05 Dec 2026: search indexer probed with private-field queries from a low-privilege account. No production data was touched; test accounts only.
- 05 Dec 2026: admin console permission gates sampled across roles; two gaps need a second look. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 08 Dec 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. Severity would depend on tenant configuration; keeping it as a lead for now.
- 08 Dec 2026: file-upload path reviewed for type checks and storage isolation between tenants. Notes and request logs are in the agent findings file.
- 11 Dec 2026: webhook dispatcher reviewed for signature verification and replay handling. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 11 Dec 2026: invite and password-reset flows walked through with a second account; tokens look single-use. Compared against the equivalent flow in two other products we already closed.
- 12 Dec 2026: F-1 (High, CWE-918) submitted as RPT-6S2U68; issue in the notification service, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict

## Ironwood Board

- Claimed: 16 Nov 2026 by [T]
- Status: in progress

- 17 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. All checks ran against our own test tenant with synthetic data.
- 17 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Severity would depend on tenant configuration; keeping it as a lead for now.
- 18 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 18 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. All checks ran against our own test tenant with synthetic data.
- 20 Nov 2026: hunt closed, 0 submittable; every candidate was correctly rejected on our own tenant. Claim released.
- Status: closed

## Amber Link

- Claimed: 30 Nov 2026 by [T]
- Status: in progress

- 02 Dec 2026: audit log visibility compared between owner and member roles. Negative controls behaved correctly, which narrows the remaining surface.
- 02 Dec 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Severity would depend on tenant configuration; keeping it as a lead for now.
- 05 Dec 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. Reproduced twice from a clean account to rule out caching artefacts.
- 05 Dec 2026: file-upload path reviewed for type checks and storage isolation between tenants. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 07 Dec 2026: F-1 (Critical, CWE-863) submitted as RPT-M2PWW3; issue in the audit-log viewer, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict

## Tamarind Board

- Claimed: 10 Nov 2026 by [T]
- Status: in progress

- 14 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Notes and request logs are in the agent findings file.
- 14 Nov 2026: notification preferences checked for information leakage to removed members. Severity would depend on tenant configuration; keeping it as a lead for now.
- 15 Nov 2026: invite and password-reset flows walked through with a second account; tokens look single-use. Severity would depend on tenant configuration; keeping it as a lead for now.
- 15 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). All checks ran against our own test tenant with synthetic data.
- 16 Nov 2026: claim released (out of our test scope).
- Status: released

## Quartz CRM

- Claimed: 07 Nov 2026 by [T]
- Status: in progress

- 10 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 10 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Negative controls behaved correctly, which narrows the remaining surface.
- 11 Nov 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). Compared against the equivalent flow in two other products we already closed.
- 11 Nov 2026: invite and password-reset flows walked through with a second account; tokens look single-use. Compared against the equivalent flow in two other products we already closed.
- 15 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. Negative controls behaved correctly, which narrows the remaining surface.
- 15 Nov 2026: notification preferences checked for information leakage to removed members. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 17 Nov 2026: F-1 (High, CWE-601) submitted as RPT-9MCD68; issue in the billing module, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict
- 07 Dec 2026: still in triage, no verdict yet.

## Vale CRM

- Claimed: 13 Nov 2026 by [T]
- Status: in progress

- 15 Nov 2026: admin console permission gates sampled across roles; two gaps need a second look. Negative controls behaved correctly, which narrows the remaining surface.
- 15 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. Compared against the equivalent flow in two other products we already closed.
- 16 Nov 2026: session handling reviewed (expiry, rotation, concurrent logins); nothing submittable yet. Severity would depend on tenant configuration; keeping it as a lead for now.
- 16 Nov 2026: audit log visibility compared between owner and member roles. Reproduced twice from a clean account to rule out caching artefacts.
- 18 Nov 2026: test tenants provisioned for two roles; baseline requests recorded for comparison. Notes and request logs are in the agent findings file.
- 18 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Negative controls behaved correctly, which narrows the remaining surface.
- 21 Nov 2026: API surface enumerated from the public docs; permission checks queued per endpoint group. Severity would depend on tenant configuration; keeping it as a lead for now.
- 21 Nov 2026: invite and password-reset flows walked through with a second account; tokens look single-use. Negative controls behaved correctly, which narrows the remaining surface.
- 11 Dec 2026: hunt active; permission-matrix pass next.
- Status: active

## Yarrow CMS

- Claimed: 16 Nov 2026 by [T]
- Status: in progress

- 17 Nov 2026: auth flows mapped end to end; role matrix drafted, cross-account checks next. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 17 Nov 2026: notification preferences checked for information leakage to removed members. Compared against the equivalent flow in two other products we already closed.
- 20 Nov 2026: rate-limit behaviour checked on the login and invite flows; limits look sane. Notes and request logs are in the agent findings file.
- 20 Nov 2026: file-upload path reviewed for type checks and storage isolation between tenants. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 24 Nov 2026: billing role boundaries checked: member vs admin vs billing-only seats. Severity would depend on tenant configuration; keeping it as a lead for now.
- 24 Nov 2026: notification preferences checked for information leakage to removed members. Severity would depend on tenant configuration; keeping it as a lead for now.
- 07 Dec 2026: hunt active; permission-matrix pass next.
- Status: active

## Linden CRM

- Claimed: 30 Nov 2026 by [T]
- Status: in progress

- 02 Dec 2026: invite and password-reset flows walked through with a second account; tokens look single-use. No production data was touched; test accounts only.
- 02 Dec 2026: audit log visibility compared between owner and member roles. All checks ran against our own test tenant with synthetic data.
- 05 Dec 2026: admin console permission gates sampled across roles; two gaps need a second look. The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 05 Dec 2026: document-sharing defaults reviewed (link sharing, guest access, expiry). The vendor's public docs describe this behaviour as intended, so it is not a finding.
- 07 Dec 2026: F-1 (Medium, CWE-862) submitted as RPT-XCMG5G; issue in the team-invite flow, verified on our own test tenant with synthetic data. Awaiting triage.
- Status: submitted, awaiting verdict
- 08 Dec 2026: still in triage, no verdict yet.
