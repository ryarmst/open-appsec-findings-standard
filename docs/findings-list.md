# First 100 findings

This is the proposed list for the first version: the 23 findings already in draft and 77 new ones. It settles **titles, types, and parents** before any more text is written. Nothing here is final, and a new finding gets its ID when it is merged.

## How to read it

- An arrow marks a child of the finding above it.
- **ASVS 5.0** names a section, to show coverage. The exact requirement is chosen when the finding is written.
- **Boundary** says what belongs in the finding when the title leaves room for doubt.
- **Status** is the ID of a drafted finding, or the batch in which a new one would be written.

## Summary

| Type | Findings | Drafted |
| --- | --- | --- |
| Authorization | 7 | 6 |
| Authentication | 17 | 0 |
| Session management | 8 | 1 |
| Injection | 12 | 1 |
| Request forgery | 4 | 0 |
| Browser protections | 17 | 11 |
| Data exposure | 7 | 0 |
| Cryptography | 6 | 0 |
| Configuration | 8 | 2 |
| Components | 2 | 0 |
| File handling | 3 | 0 |
| Resource limits | 2 | 0 |
| Business logic | 5 | 2 |
| Logging | 2 | 0 |
| **Total** | **100** | **23** |

These cover all 20 WASMS finding codes, and every behavior that had no finding yet.

## The list

### Authorization

| Finding | Kind | ASVS 5.0 | Boundary | Status |
| --- | --- | --- | --- | --- |
| Improper Authorization | Vulnerability | 8.2 | Systemic failures across several levels | OAFS-0009 |
| → Broken Function Level Authorization | Vulnerability | 8.2 | Using a function that the role should not have | OAFS-0010 |
| → Broken Object Level Authorization | Vulnerability | 8.2 | Reaching records of another user | OAFS-0011 |
| → Broken Object Property Level Authorization | Vulnerability | 8.2 | Reading and changing properties together | OAFS-0001 |
| → → Improper Authorization to Read Object Properties | Vulnerability | 8.2, 15.3 | | OAFS-0002 |
| → → Improper Authorization to Modify Object Properties | Vulnerability | 8.2, 15.3 | Includes mass assignment | OAFS-0003 |
| → Broken Tenant Isolation | Vulnerability | 8.4 | Reaching data of another customer organization, whatever the role | Batch 3 |

### Authentication

| Finding | Kind | ASVS 5.0 | Boundary | Status |
| --- | --- | --- | --- | --- |
| Missing Authentication for Sensitive Function | Vulnerability | 8.2 | No sign-in needed at all; a wrong role is an authorization finding | Batch 3 |
| Account Enumeration | Weakness | 6.3 | Sign-in, registration, and recovery | Batch 1 |
| Login Missing Protection Against Password Guessing | Missing defense | 6.3 | Brute force, password spraying, and credential stuffing | Batch 3 |
| Weak Password Policy | Weakness | 6.2 | Length, known breached passwords, and harmful composition rules | Batch 3 |
| Default Credentials Accepted | Vulnerability | 6.3 | Shipped or shared accounts | Batch 3 |
| Multi-Factor Authentication Not Required | Missing defense | 6.3 | No second factor where the risk calls for one | Batch 3 |
| Multi-Factor Authentication Bypass | Vulnerability | 6.3 | A second factor exists but can be skipped | Batch 3 |
| One-Time Code Can Be Guessed or Reused | Vulnerability | 6.5, 6.6 | The code itself is weak | Batch 3 |
| Insecure Account Recovery | Vulnerability | 6.4 | Weak recovery design, such as secret questions | Batch 3 |
| → Password Reset Token Not Adequately Protected | Vulnerability | 6.4 | Reusable, long-lived, or not tied to one account; predictable tokens belong under cryptography | Batch 3 |
| → Password Reset Link Uses Untrusted Host | Vulnerability | 6.4 | The link is built from a request header the attacker controls | Batch 3 |
| Sensitive Account Change Without Reauthentication | Missing defense | 7.5 | Password, email address, or second factor | Batch 3 |
| Improper Token Validation | Vulnerability | 9.1, 9.2 | Self-contained tokens such as JSON Web Tokens (JWT) | Batch 3 |
| → Token Signature Not Properly Verified | Vulnerability | 9.1 | Missing check, chosen algorithm, or weak or untrusted key | Batch 3 |
| → Token Claims Not Properly Validated | Vulnerability | 9.2 | Expiry, audience, issuer, and token type | Batch 3 |
| OAuth Redirect URI Validation Bypass | Vulnerability | 10.4 | Codes or tokens sent to an attacker | Batch 3 |
| OAuth Client Missing Request Forgery Protection | Missing defense | 10.2 | No `state`, PKCE, or equivalent | Batch 3 |

### Session management

| Finding | Kind | ASVS 5.0 | Boundary | Status |
| --- | --- | --- | --- | --- |
| Session Cookie Missing Security Attributes | Missing defense | 3.3 | Several attributes missing | Batch 3 |
| → Session Cookie Missing HttpOnly Attribute | Missing defense | 3.3 | | OAFS-0006 |
| → Session Cookie Missing Secure Attribute | Missing defense | 3.3 | | Batch 3 |
| → Session Cookie Missing SameSite Attribute | Missing defense | 3.3 | Includes `None` without a need | Batch 3 |
| Session Fixation | Vulnerability | 7.2 | The session ID stays the same after sign-in | Batch 3 |
| Session Not Ended on Logout | Weakness | 7.4 | The session still works on the server | Batch 1 |
| Sessions Not Ended After Credential Change | Weakness | 7.4 | Password change, recovery, or disabled account | Batch 3 |
| Session Lifetime Too Long | Weakness | 7.3 | Idle and absolute limits | Batch 3 |

### Injection

| Finding | Kind | ASVS 5.0 | Boundary | Status |
| --- | --- | --- | --- | --- |
| SQL Injection | Vulnerability | 1.2 | | OAFS-0004 |
| NoSQL Injection | Vulnerability | 1.2 | | Batch 4 |
| Operating System Command Injection | Vulnerability | 1.2 | Includes injected arguments | Batch 4 |
| Server-Side Template Injection | Vulnerability | 1.3 | | Batch 4 |
| XML External Entity Injection | Vulnerability | 1.5 | Local files, internal requests, and entity expansion | Batch 1 |
| Unsafe Deserialization | Vulnerability | 1.5 | | Batch 4 |
| Cross-Site Scripting | Vulnerability | 1.2, 1.3 | Systemic, or several kinds together | Batch 2 |
| → Reflected Cross-Site Scripting | Vulnerability | 1.2 | | Batch 2 |
| → Stored Cross-Site Scripting | Vulnerability | 1.2, 1.3 | | Batch 2 |
| → DOM-Based Cross-Site Scripting | Vulnerability | 1.2, 3.2 | The flaw is in browser code | Batch 2 |
| HTTP Response Header Injection | Vulnerability | 4.2 | Injected line breaks | Batch 4 |
| Spreadsheet Formula Injection | Vulnerability | 1.2 | Exported CSV and spreadsheet files | Batch 4 |

### Request forgery

| Finding | Kind | ASVS 5.0 | Boundary | Status |
| --- | --- | --- | --- | --- |
| Cross-Site Request Forgery | Vulnerability | 3.5 | Any missing or weak check | Batch 1 |
| Cross-Site WebSocket Hijacking | Vulnerability | 4.4 | The connection accepts any origin and uses the session cookie | Batch 2 |
| Server-Side Request Forgery | Vulnerability | 1.3, 13.2 | With or without a visible response | Batch 2 |
| Open Redirect | Vulnerability | 3.7 | | Batch 1 |

### Browser protections

| Finding | Kind | ASVS 5.0 | Boundary | Status |
| --- | --- | --- | --- | --- |
| Missing Security Headers | Missing defense | 3.4 | Several headers missing on web pages | Batch 2 |
| → Web Page Missing Content Security Policy | Missing defense | 3.4 | | OAFS-0007 |
| → Web Page Can Be Framed by Other Websites | Missing defense | 3.4 | Clickjacking | Batch 2 |
| → Missing HTTP Strict Transport Security | Missing defense | 3.4 | Includes a short duration | Batch 2 |
| → Missing X-Content-Type-Options Header | Missing defense | 3.4 | | Batch 2 |
| Content Security Policy Allows Unsafe Scripts | Weakness | 3.4 | A policy exists but does not stop script injection | Batch 2 |
| API Response Missing Browser Rendering Protection | Missing defense | 3.2 | | OAFS-0008 |
| Cross-Window Messages Not Validated | Vulnerability | 3.5 | `postMessage` sender or recipient not checked | Batch 2 |
| CORS Misconfiguration | Vulnerability | 3.4 | | OAFS-0014 |
| → CORS Policy Reflects Any Origin | Vulnerability | 3.4 | | OAFS-0015 |
| → CORS Policy Allows Wildcard Origin | Exposure | 3.4 | | OAFS-0016 |
| → CORS Policy Trusts Any Subdomain | Weakness | 3.4 | | OAFS-0017 |
| → CORS Policy Trusts Null Origin | Vulnerability | 3.4 | | OAFS-0018 |
| → CORS Origin Allow-List Bypass | Vulnerability | 3.4 | | OAFS-0019 |
| → CORS Policy Trusts Unencrypted Origins | Weakness | 3.4 | | OAFS-0020 |
| → CORS Policy Allows Unnecessary Credentials | Exposure | None | | OAFS-0021 |
| → CORS Policy Allows Unnecessary Methods or Headers | Exposure | None | | OAFS-0022 |

### Data exposure

| Finding | Kind | ASVS 5.0 | Boundary | Status |
| --- | --- | --- | --- | --- |
| Internal Details in Error Messages | Exposure | 16.5 | Stack traces, queries, and file paths | Batch 1 |
| Software Version Disclosed | Advisory | 13.4 | Headers, pages, and files | Batch 5 |
| Sensitive Response Can Be Cached | Weakness | 14.3 | Shared and browser caches | Batch 1 |
| Sensitive Information in URL | Weakness | 14.2 | Includes session tokens | Batch 5 |
| Sensitive Data in Browser Storage | Exposure | 14.3 | Includes tokens that scripts can read | Batch 5 |
| Secret Exposed in Client-Side Code | Vulnerability | 13.3 | Keys and passwords sent to every visitor | Batch 5 |
| Internal Files Publicly Accessible | Vulnerability | 13.4 | Source control folders, backups, and configuration files | Batch 5 |

### Cryptography

| Finding | Kind | ASVS 5.0 | Boundary | Status |
| --- | --- | --- | --- | --- |
| Application Available Without Encryption | Vulnerability | 12.2 | Plain HTTP | Batch 5 |
| Weak TLS Configuration | Weakness | 12.1 | Old versions and weak cipher suites | Batch 5 |
| Untrusted TLS Certificate | Weakness | 12.2 | Expired, self-signed, or wrong name | Batch 5 |
| Weak Password Storage | Weakness | 11.4 | Fast or unsalted hashes, or recoverable passwords | Batch 5 |
| Weak Encryption Algorithm or Mode | Weakness | 11.3 | Stored or exchanged data, not TLS | Batch 5 |
| Predictable Security Token | Vulnerability | 11.5, 7.2 | Session IDs, reset tokens, and other secret values | Batch 5 |

### Configuration

| Finding | Kind | ASVS 5.0 | Boundary | Status |
| --- | --- | --- | --- | --- |
| Overprivileged Database Account | Exposure | 13.2 | | OAFS-0005 |
| CORS Response Missing Vary Header | Weakness | None | No ASVS requirement | OAFS-0023 |
| GraphQL Introspection Enabled | Exposure | 4.3 | | Batch 1 |
| Administrative Interface Exposed to Untrusted Networks | Exposure | 8.4 | Reachable, even if sign-in is required | Batch 5 |
| Debug Features Enabled in Production | Exposure | 13.4 | Debug pages, consoles, and test functions | Batch 5 |
| Directory Listing Enabled | Exposure | 13.4 | | Batch 5 |
| Secret Stored in Source Code | Weakness | 13.3 | Not public; public secrets are data exposure | Batch 5 |
| Web Cache Poisoning | Vulnerability | None | No direct ASVS requirement | Batch 5 |

### Components

| Finding | Kind | ASVS 5.0 | Boundary | Status |
| --- | --- | --- | --- | --- |
| Component with Known Vulnerability | Vulnerability | 15.2 | | Batch 4 |
| End-of-Life Component | Weakness | 15.2 | No known exploitable issue needed | Batch 4 |

### File handling

| Finding | Kind | ASVS 5.0 | Boundary | Status |
| --- | --- | --- | --- | --- |
| Unrestricted File Upload | Vulnerability | 5.2, 5.3 | Dangerous types or content, or files that run on the server | Batch 4 |
| Path Traversal | Vulnerability | 5.3 | Reading or writing files outside the intended folder | Batch 4 |
| Unsafe Archive Extraction | Vulnerability | 5.2, 5.3 | Files written outside the folder, or extreme expansion | Batch 4 |

### Resource limits

| Finding | Kind | ASVS 5.0 | Boundary | Status |
| --- | --- | --- | --- | --- |
| Missing Rate Limiting | Missing defense | 2.4 | Costly or easily abused requests, not password guessing | Batch 5 |
| Request Can Consume Excessive Resources | Vulnerability | 15.2 | One request, such as an unlimited page size | Batch 5 |

### Business logic

| Finding | Kind | ASVS 5.0 | Boundary | Status |
| --- | --- | --- | --- | --- |
| Workflow Step Bypass | Vulnerability | 2.3 | | OAFS-0012 |
| Race Condition in Business Operation | Vulnerability | 2.3, 15.4 | | OAFS-0013 |
| Business Limits Not Enforced | Vulnerability | 2.3 | Quantities, amounts, and how often something is allowed | Batch 5 |
| Client-Supplied Value Trusted for Business Decision | Vulnerability | 2.2 | Prices, discounts, or status sent by the browser | Batch 5 |
| Business Function Missing Protection Against Automation | Missing defense | 2.4 | Bulk purchases, scraping, and mass sign-ups | Batch 5 |

### Logging

| Finding | Kind | ASVS 5.0 | Boundary | Status |
| --- | --- | --- | --- | --- |
| Security Events Not Logged | Missing defense | 16.3 | | Batch 5 |
| Sensitive Data in Logs | Exposure | 16.2 | | Batch 5 |

## Batches

| Batch | Findings | Contents | Why in this order |
| --- | --- | --- | --- |
| 1 | 8 | One finding for each behavior that has none | Their behaviors already exist |
| 2 | 12 | Cross-site scripting, headers, and forged requests | Common, and they share concepts with the drafted findings |
| 3 | 23 | Authentication, sessions, and tenants | The largest gap |
| 4 | 11 | Other injection, files, and components | |
| 5 | 23 | Everything else | |

## Decisions to confirm

1. **Parent for session cookies.** Session Cookie Missing Security Attributes would become the parent of OAFS-0006 and two new findings. A tester could then report one finding when several attributes are missing.
2. **Parent for headers.** Missing Security Headers would become the parent of OAFS-0007 and three new findings, for the same reason.
3. **Tenant isolation.** Broken Tenant Isolation is separate from Broken Object Level Authorization because its fix and its usual risk differ.
4. **Token validation.** Signature and claim checks are separate findings under one parent.
5. **Size of the CORS group.** CORS takes 10 of the 100 places. That is more than any other single technology.

## Variants that are not separate findings

Under the [split rule](design-plan.md#when-to-split-a-finding), these differ in too little to stand alone:

| Variant | Where it belongs |
| --- | --- |
| Blind or time-based SQL injection | SQL Injection |
| HTML injection without script, and client-side template injection | Cross-Site Scripting, with a modifier |
| Server-side request forgery without a visible response | Server-Side Request Forgery, with a modifier |
| Known breached passwords accepted | Weak Password Policy |
| Session token in a URL | Sensitive Information in URL |
| Token signed with a weak key, or with no algorithm | Token Signature Not Properly Verified |
| Missing upload size limit | Request Can Consume Excessive Resources |

## Candidates for later

These 34 were considered and left out to keep the first version near 100. Any of them can replace an entry above.

| Type | Findings |
| --- | --- |
| Authorization | Permission Changes Not Applied Immediately |
| Authentication | User Not Notified of Sensitive Account Changes; OAuth Client Granted Unnecessary Scopes; Deprecated OAuth Flow Enabled; Federated Login Linked to Wrong Account |
| Session management | Session Cookie Scope Too Broad; Users Cannot View or End Active Sessions |
| Injection | Code Injection; LDAP Injection; Email Header Injection; Prototype Pollution |
| Request forgery | State Change Allowed Through GET Request |
| Browser protections | Missing Referrer Policy; External Script Missing Integrity Check; Data Exposed Through JSONP |
| Data exposure | Sensitive Data Shared with Third Parties |
| Cryptography | TLS Certificate Not Verified by Application; Unencrypted Connection Between Internal Services; Sensitive Data Stored Without Encryption |
| Configuration | HTTP Request Smuggling; Web Cache Deception; Subdomain Takeover; Publicly Accessible Cloud Storage; Outdated API Version Still Available; API Documentation Publicly Accessible; Unnecessary HTTP Methods Enabled; Outdated Security Contact Details |
| Components | Dependency Confusion |
| File handling | Uploaded Files Not Scanned for Malware |
| Resource limits | GraphQL Query Without Limits; Regular Expression Denial of Service |
| Business logic | High-Value Action Lacks Second Approval |
| Logging | Log Injection; Security Events Do Not Trigger Alerts |

## Not covered

- **ASVS sections about documentation**, such as 2.1 and 6.1. They describe what a team should write down, which is rarely a finding in a test.
- **Areas that need their own planning:** memory safety (1.4), OAuth servers and OpenID providers (most of chapter 10), cryptographic design (11.2, 11.6, and 11.7), and WebRTC (chapter 17).
- **Other kinds of application**, such as mobile applications and features built on language models.
