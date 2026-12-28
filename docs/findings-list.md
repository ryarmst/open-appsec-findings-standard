# Initial findings list

This is the proposed list of findings: 23 in draft and 135 new, 158 in all. Agree it before any new finding is written.

**To review it, comment on a finding's line in the pull request.** Each finding is one line. A finding indented under another is its child. A line gives the title, the ID or "new", the kind, the ASVS 5.0 section it relates to, and **one root cause**.

The list follows the [key principles](principles.md). Two decide most cases here:

- Every finding has one specific root cause.
- A parent exists only for cases that its children do not cover. Its line names such a case.

IDs are assigned when a finding is merged. The ASVS section shows coverage only; the exact requirement is chosen when the finding is written.

## Authorization

- **Improper Authorization** (OAFS-0009, vulnerability, ASVS 8.2): An access rule is missing or wrong in a way that no child describes, such as a rule that depends on time or location. **Proposed change:** stop using it for "several levels at once". Report each child instead.
  - **Broken Function Level Authorization** (OAFS-0010, vulnerability, ASVS 8.2): A function does not check whether the user may use it.
  - **Broken Object Level Authorization** (OAFS-0011, vulnerability, ASVS 8.2): A record is returned or changed without checking whether the user may reach it. This includes records of another tenant, with a modifier for the higher impact.
  - **Broken Object Property Level Authorization** (OAFS-0001, vulnerability, ASVS 8.2): The two children cover every case. **Proposed change:** remove it, move both children up one level. BOPLA stays searchable through the children.
    - **Improper Authorization to Read Object Properties** (OAFS-0002, vulnerability, ASVS 8.2, 15.3): A response includes properties that the user may not see.
    - **Improper Authorization to Modify Object Properties** (OAFS-0003, vulnerability, ASVS 8.2, 15.3): A request can change properties that the user may not change.
  - **Tenant Selected by Untrusted Input** (new, vulnerability, ASVS 8.4): The application trusts a tenant identifier from the request instead of the one tied to the session.
  - **Permission Changes Not Applied Immediately** (new, weakness, ASVS 8.3): Access decisions use an old copy of the user's permissions.

## Isolation

This is a proposed new type. These findings are about layers that limit harm when an access check fails, so they are reported even if every access check works.

- **Insufficient Tenant Isolation** (new, missing defense, ASVS 8.4): Only the application's own access checks keep tenants apart, in a part of the system that no child describes, such as a message queue or search index.
  - **Tenant Data Not Separated in Database** (new, missing defense, ASVS 8.4): Records of all tenants share tables, with no separate database, schema, or row-level rule behind the application's checks.
  - **Database Account Shared Across Tenants** (new, missing defense, ASVS 8.4, 13.2): The application uses one database account that can reach the data of every tenant.
  - **File Storage Shared Across Tenants** (new, missing defense, ASVS 8.4): Files of all tenants are reachable with the same storage location and credentials.
  - **Encryption Key Shared Across Tenants** (new, missing defense, ASVS 8.4): One key protects the data of every tenant, so a leaked key exposes all of them.
  - **Cached Data Not Separated by Tenant** (new, vulnerability, ASVS 8.4): The cache key does not include the tenant, so one tenant can receive data cached for another.
  - **Tenant Can Exhaust Shared Resources** (new, missing defense, ASVS 8.4): No limit applies to each tenant, so one can make the service unavailable to the others.
- **Unrelated Applications Share an Origin** (new, weakness, ASVS 3.5): Separate applications use the same hostname, so a flaw in one gives access to the others in the browser.
- **Server Can Reach Unneeded Network Destinations** (new, missing defense, ASVS 13.2): Outgoing connections are not limited to the systems the application needs.
- **Application Service Has Unnecessary Privileges** (new, exposure, ASVS 13.2): The application process runs with more operating system or cloud privileges than it needs.

## Authentication

- **Missing Authentication for Sensitive Function** (new, vulnerability, ASVS 8.2): A function that needs a signed-in user can be used without one.
- **Backend Service Accepts Unauthenticated Requests** (new, missing defense, ASVS 13.2, 12.3): An internal service trusts any caller that can reach it on the network.
- **Account Enumeration** (new, weakness, ASVS 6.3): Responses differ between accounts that exist and accounts that do not.
- **Login Missing Protection Against Password Guessing** (new, missing defense, ASVS 6.3): Nothing slows or stops repeated sign-in attempts.
- **Weak Passwords Accepted** (new, weakness, ASVS 6.2): Short, common, or known breached passwords can be set.
- **Password Rules Discourage Strong Passwords** (new, advisory, ASVS 6.2): Rules such as a low maximum length or blocked pasting work against strong passwords and password managers.
- **Default Credentials Accepted** (new, vulnerability, ASVS 6.3): An account still has the password it was shipped with.
- **Multi-Factor Authentication Not Required** (new, missing defense, ASVS 6.3): A password alone gives access where the risk calls for a second factor.
- **Multi-Factor Authentication Can Be Skipped** (new, vulnerability, ASVS 6.3): The server does not check that the second factor was completed.
- **One-Time Code Can Be Guessed** (new, vulnerability, ASVS 6.5, 6.6): The code is too short, or the number of attempts is not limited.
- **One-Time Code Can Be Reused** (new, weakness, ASVS 6.5): A code stays valid after it has been used.
- **Account Recovery Does Not Adequately Verify the User** (new, vulnerability, ASVS 6.4): Recovery relies on weak evidence, such as secret questions, or skips the second factor.
- **Password Reset Token Valid Too Long** (new, weakness, ASVS 6.4): A reset token still works after use or long after it was issued.
- **Password Reset Link Uses Untrusted Host** (new, vulnerability, ASVS 6.4): The link is built from a request header that the attacker controls.
- **Sensitive Account Change Without Reauthentication** (new, missing defense, ASVS 7.5): A session alone is enough to change the password, email address, or second factor.
- **User Not Notified of Sensitive Account Change** (new, missing defense, ASVS 6.3): The user is not told when sign-in details change, so a takeover goes unnoticed.
- **Token Signature Not Verified** (new, vulnerability, ASVS 9.1): A self-contained token, such as a JSON Web Token (JWT), is accepted without a valid signature.
- **Token Verified with Untrusted Key** (new, vulnerability, ASVS 9.1): The application verifies a token with a key that the token itself supplies or points to.
- **Token Signed with Guessable Key** (new, vulnerability, ASVS 11.2): The signing secret is short or well known, so an attacker can find it and create tokens.
- **Token Accepted After Expiry** (new, vulnerability, ASVS 9.2): The validity period of a token is not checked.
- **Token Accepted for Wrong Audience or Purpose** (new, vulnerability, ASVS 9.2): A token issued for another service or another use is accepted.
- **OAuth Redirect URI Validation Bypass** (new, vulnerability, ASVS 10.4): The check on where codes or tokens are sent can be bypassed.
- **OAuth Client Missing Request Forgery Protection** (new, missing defense, ASVS 10.2): The client does not check that a sign-in response belongs to a request it started.
- **OAuth Client Granted Unnecessary Scopes** (new, exposure, ASVS 10.2, 10.4): A client receives more access than its purpose needs.
- **Deprecated OAuth Flow Enabled** (new, weakness, ASVS 10.4): The server still offers a flow that exposes tokens or passwords by design.
- **Federated Login Linked to Wrong Account** (new, vulnerability, ASVS 6.8): Accounts are matched on a value that another identity provider can also claim.

## Session management

- **Session Cookie Missing HttpOnly Attribute** (OAFS-0006, missing defense, ASVS 3.3): Scripts on the page can read the session cookie.
- **Session Cookie Missing Secure Attribute** (new, missing defense, ASVS 3.3): The browser may send the session cookie over an unencrypted connection.
- **Session Cookie Missing SameSite Attribute** (new, missing defense, ASVS 3.3): The application does not state whether other websites may cause the cookie to be sent.
- **Session Cookie Scope Too Broad** (new, exposure, ASVS 3.3): The cookie is sent to other hosts that do not need it.
- **Session Fixation** (new, vulnerability, ASVS 7.2): The session token stays the same after sign-in.
- **Session Not Ended on Logout** (new, weakness, ASVS 7.4): The server still accepts the session after the user signs out.
- **Sessions Not Ended After Account Change** (new, weakness, ASVS 7.4): Other sessions continue after a password change or after the account is disabled.
- **Session Lifetime Too Long** (new, weakness, ASVS 7.3): Sessions have no suitable limit for inactivity or total length.
- **Users Cannot View or End Active Sessions** (new, missing defense, ASVS 7.5): A user who suspects misuse has no way to see or stop other sessions.

## Injection

- **SQL Injection** (OAFS-0004, vulnerability, ASVS 1.2): Untrusted input becomes part of a SQL query.
- **NoSQL Injection** (new, vulnerability, ASVS 1.2): Untrusted input changes the structure or operators of a NoSQL query.
- **LDAP Injection** (new, vulnerability, ASVS 1.2): Untrusted input becomes part of a directory query.
- **Operating System Command Injection** (new, vulnerability, ASVS 1.2): Untrusted input becomes part of a system command or its arguments.
- **Code Injection** (new, vulnerability, ASVS 1.3): Untrusted input is run as program code.
- **Server-Side Template Injection** (new, vulnerability, ASVS 1.3): Untrusted input becomes part of a template instead of its data.
- **XML External Entity Injection** (new, vulnerability, ASVS 1.5): The XML parser resolves entities that the sender defines.
- **Unsafe Deserialization** (new, vulnerability, ASVS 1.5): Untrusted data decides which objects the application creates.
- **Reflected Cross-Site Scripting** (new, vulnerability, ASVS 1.2): Input from the request is placed in the page without encoding for its context.
- **Stored Cross-Site Scripting** (new, vulnerability, ASVS 1.2, 1.3): Saved input is placed in a page without encoding or sanitizing.
- **DOM-Based Cross-Site Scripting** (new, vulnerability, ASVS 1.2, 3.2): Browser code passes untrusted input to a function that can run it.
- **HTTP Response Header Injection** (new, vulnerability, ASVS 4.2): Untrusted input can add line breaks, and so new headers, to a response.
- **Email Header Injection** (new, vulnerability, ASVS 1.3): Untrusted input can add recipients or headers to an email.
- **Spreadsheet Formula Injection** (new, vulnerability, ASVS 1.2): Exported cells can start a formula that the spreadsheet program runs.
- **Prototype Pollution** (new, vulnerability, ASVS 15.3): Untrusted property names can change the defaults of every JavaScript object.

## Request forgery

- **Cross-Site Request Forgery** (new, vulnerability, ASVS 3.5): The application does not check that a request came from its own pages.
- **State Change Allowed Through GET Request** (new, weakness, ASVS 3.5): A request type meant only for reading changes data, which avoids protections such as SameSite=Lax.
- **Cross-Site WebSocket Hijacking** (new, vulnerability, ASVS 4.4): A WebSocket connection is accepted from any origin with the user's session cookie.
- **Server-Side Request Forgery** (new, vulnerability, ASVS 1.3): Untrusted input decides where the server sends a request.
- **Open Redirect** (new, vulnerability, ASVS 3.7): Untrusted input decides which website the user is sent to.

## Browser protections

- **Web Page Missing Content Security Policy** (OAFS-0007, missing defense, ASVS 3.4): No second layer limits which scripts can run if one is injected.
- **Content Security Policy Allows Unsafe Scripts** (new, weakness, ASVS 3.4): A policy exists, but an injected script would still run.
- **API Response Missing Browser Rendering Protection** (OAFS-0008, missing defense, ASVS 3.2): A response meant for programs could run as a page if a browser opens it.
- **Response Missing Content Type Sniffing Protection** (new, missing defense, ASVS 3.4): The browser may guess a different content type and treat data as script.
- **Web Page Can Be Framed by Other Websites** (new, missing defense, ASVS 3.4): Another website can place the page under its own content and mislead the user into clicking (clickjacking).
- **Missing HTTP Strict Transport Security** (new, missing defense, ASVS 3.4): The browser is not told to use only encrypted connections.
- **Page Address Shared with Other Websites** (new, weakness, ASVS 3.4): The referrer policy lets other websites see full page addresses.
- **External Script Loaded Without Integrity Check** (new, missing defense, ASVS 3.6): A changed script on another host would run without being noticed.
- **Cross-Window Message Sender Not Checked** (new, vulnerability, ASVS 3.5): The page acts on messages from any website.
- **Cross-Window Message Sent to Any Website** (new, vulnerability, ASVS 3.5): The page sends data without naming which website may receive it.
- **Private Data Available Through JSONP** (new, vulnerability, ASVS 3.5): User data is returned as a script, which any website can load.
- **CORS Misconfiguration** (OAFS-0014, vulnerability, ASVS 3.4): The policy is wrong in a way that no child describes, such as still trusting a former supplier. **Proposed change:** stop using it for "several faults at once". Report each child instead.
  - **CORS Policy Reflects Any Origin** (OAFS-0015, vulnerability, ASVS 3.4): The response trusts whatever origin sent the request.
  - **CORS Policy Allows Wildcard Origin** (OAFS-0016, exposure, ASVS 3.4): Every website may read responses that were not meant for everyone.
  - **CORS Policy Trusts Any Subdomain** (OAFS-0017, weakness, ASVS 3.4): Every subdomain is trusted, including forgotten or less secure ones.
  - **CORS Policy Trusts Null Origin** (OAFS-0018, vulnerability, ASVS 3.4): The origin `null` is trusted, and any website can produce it.
  - **CORS Origin Allow-List Bypass** (OAFS-0019, vulnerability, ASVS 3.4): The check on trusted origins can be bypassed, for example by adding to the start of a trusted name.
  - **CORS Policy Trusts Unencrypted Origins** (OAFS-0020, weakness, ASVS 3.4): A trusted origin uses plain HTTP, so an attacker on the network can impersonate it.
  - **CORS Policy Allows Unnecessary Credentials** (OAFS-0021, exposure, no ASVS section): Trusted origins may use the user's session without needing it.
  - **CORS Policy Allows Unnecessary Methods or Headers** (OAFS-0022, exposure, no ASVS section): Trusted origins may use methods or headers that they do not need.

## Data exposure

- **Internal Details in Error Messages** (new, exposure, ASVS 16.5): Errors show technical detail, such as stack traces, to the user.
- **Software Version Disclosed** (new, advisory, ASVS 13.4): Responses name the exact version of a component.
- **Sensitive Response Can Be Cached** (new, weakness, ASVS 14.3): The response does not tell caches not to store it.
- **Sensitive Information in URL** (new, weakness, ASVS 14.2): Addresses contain secrets, and addresses are logged and shared.
- **Sensitive Data in Browser Storage** (new, exposure, ASVS 14.3): Sensitive data is kept where any script on the page can read it.
- **Sensitive Data Remains in Browser After Logout** (new, weakness, ASVS 14.3): Data is not cleared when the session ends.
- **Sensitive Data Shown Without Masking** (new, exposure, ASVS 14.2): Full values are shown where a part would be enough.
- **Sensitive Data Shared with Third Parties** (new, exposure, ASVS 14.2): Data is sent to an outside service that does not need it, such as analytics.
- **User File Metadata Not Removed** (new, weakness, ASVS 14.2): Files shared with others still contain details such as the place a photo was taken.
- **Secret Exposed in Client-Side Code** (new, vulnerability, ASVS 13.3): A key or password is sent to every visitor.
- **Internal Files Publicly Accessible** (new, vulnerability, ASVS 13.4): Files such as backups or source control folders are deployed with the application.

## Cryptography

- **Application Available Without Encryption** (new, vulnerability, ASVS 12.2): The application can be used over plain HTTP.
- **Outdated TLS Version Supported** (new, weakness, ASVS 12.1): The server still accepts protocol versions with known weaknesses.
- **Weak TLS Cipher Suite Supported** (new, weakness, ASVS 12.1): The server still accepts weak encryption settings.
- **Untrusted TLS Certificate** (new, weakness, ASVS 12.2): Browsers cannot verify the certificate, for example because it has expired.
- **TLS Certificate Not Verified by Application** (new, vulnerability, ASVS 12.3): The application accepts any certificate when it connects to another service.
- **Unencrypted Connection Between Internal Services** (new, weakness, ASVS 12.3): Traffic inside the network can be read or changed.
- **Weak Password Storage** (new, weakness, ASVS 11.4): Stored passwords can be recovered, or guessed quickly, if the database leaks.
- **Sensitive Data Stored Without Encryption** (new, missing defense, ASVS 14.2): Stored data can be read by anyone who obtains the files.
- **Weak Encryption Algorithm or Mode** (new, weakness, ASVS 11.3): Data is encrypted in a way that can be broken or changed unnoticed.
- **Predictable Security Token** (new, vulnerability, ASVS 11.5, 7.2): A secret value, such as a session or reset token, can be worked out.

## Configuration

- **Overprivileged Database Account** (OAFS-0005, exposure, ASVS 13.2): The account that the application uses can do more than its purpose needs.
- **CORS Response Missing Vary Header** (OAFS-0023, weakness, no ASVS section): Caches are not told that the response depends on the origin.
- **GraphQL Introspection Enabled** (new, exposure, ASVS 4.3): Anyone can read the complete description of the API.
- **API Documentation Publicly Accessible** (new, advisory, ASVS 13.4): Documentation meant for internal use can be read by anyone.
- **Outdated API Version Still Available** (new, exposure, ASVS 15.2): An old version stays reachable without the protections of the current one.
- **Unnecessary HTTP Methods Enabled** (new, advisory, ASVS 4.1, 13.4): The server answers methods that the application does not use.
- **Administrative Interface Exposed to Untrusted Networks** (new, exposure, ASVS 8.4): Only the sign-in page protects a powerful function that few people need to reach.
- **Debug Features Enabled in Production** (new, exposure, ASVS 13.4): Tools meant for development are available in the live system.
- **Directory Listing Enabled** (new, exposure, ASVS 13.4): The web server shows the names of all files in a folder.
- **Secret Stored in Source Code** (new, weakness, ASVS 13.3): Everyone with access to the code also has the secret.
- **Client Address Taken from Untrusted Header** (new, weakness, ASVS 4.1, 15.3): The application believes a header about the user's address that the user can set.
- **Web Cache Poisoning** (new, vulnerability, no ASVS section): The cache stores a response that depends on input it ignores.
- **Web Cache Deception** (new, vulnerability, ASVS 14.2): The cache is led to store a private page as if it were a public file.
- **HTTP Request Smuggling** (new, vulnerability, ASVS 4.2): Two servers disagree about where a request ends.
- **Subdomain Takeover** (new, vulnerability, no ASVS section): A DNS record points to an outside service that someone else can claim.
- **Publicly Accessible Cloud Storage** (new, vulnerability, no ASVS section): Storage permissions let anyone read or change files.
- **Outdated Security Contact Details** (new, advisory, no ASVS section): People who find a flaw cannot reach the right team.

## Components

- **Component with Known Vulnerability** (new, vulnerability, ASVS 15.2): A published fix has not been applied.
- **End-of-Life Component** (new, weakness, ASVS 15.2): The component no longer receives security fixes.
- **Dependency Confusion** (new, vulnerability, ASVS 15.2): The build can fetch a public package in place of an internal one.

## File handling

- **Upload Accepts Dangerous File Types** (new, vulnerability, ASVS 5.2): The type and content of a file are not limited to what the function needs.
- **Uploaded File Can Run on Server** (new, vulnerability, ASVS 5.3): Uploaded files are stored where the server treats them as code.
- **Uploaded Files Not Scanned for Malware** (new, missing defense, ASVS 5.4): Harmful files can be passed on to other users.
- **Path Traversal** (new, vulnerability, ASVS 5.3): Untrusted input decides which file is opened, in any way that the child does not describe.
  - **Archive Extraction Writes Outside Intended Folder** (new, vulnerability, ASVS 5.3): File names inside an archive are trusted when it is unpacked.

## Resource limits

- **Missing Rate Limiting** (new, missing defense, ASVS 2.4): The number of requests is not limited.
- **Request Can Consume Excessive Resources** (new, vulnerability, ASVS 15.2): The work caused by one request is not limited, in a way that no child describes, such as an unlimited page size.
  - **Upload Size Not Limited** (new, vulnerability, ASVS 5.2): Large files are accepted until storage or memory runs out.
  - **Archive Extraction Without Size Limit** (new, vulnerability, ASVS 5.2): A small archive can expand to an extreme size.
  - **GraphQL Query Without Limits** (new, vulnerability, ASVS 4.3): The depth and cost of a query are not limited.
  - **Regular Expression Denial of Service** (new, vulnerability, ASVS 1.3): Certain input makes a pattern take extremely long to evaluate.

## Business logic

- **Workflow Step Bypass** (OAFS-0012, vulnerability, ASVS 2.3): The server does not check that earlier steps were completed.
- **Race Condition in Business Operation** (OAFS-0013, vulnerability, ASVS 2.3, 15.4): Two requests at the same moment both pass a check that only one should.
- **Business Limits Not Enforced** (new, vulnerability, ASVS 2.3): A documented limit on amount, quantity, or frequency is not checked.
- **Client-Supplied Value Trusted for Business Decision** (new, vulnerability, ASVS 2.2): The server believes a value, such as a price, that it should work out itself.
- **Business Function Missing Protection Against Automation** (new, missing defense, ASVS 2.4): Nothing separates scripts from people where that matters, such as limited sales.
- **High-Value Action Lacks Second Approval** (new, missing defense, ASVS 2.3): One person can complete an action that should need two.
- **Failed Operation Leaves Inconsistent State** (new, weakness, ASVS 2.3): Completed steps are not undone when a later step fails.
- **Security Check Fails Open** (new, vulnerability, ASVS 16.5): An error during a check lets the action continue.

## Logging

- **Security Events Not Logged** (new, missing defense, ASVS 16.3): Important actions leave no record.
- **Security Events Do Not Trigger Alerts** (new, missing defense, ASVS 16.4): Records exist, but nobody is told of an attack.
- **Logs Not Protected from Change** (new, missing defense, ASVS 16.4): Someone who controls the application can remove the traces.
- **Log Injection** (new, vulnerability, ASVS 16.4): Untrusted input can create false log entries.
- **Sensitive Data in Logs** (new, exposure, ASVS 16.2): Logs contain secrets or personal data.

## Considered and left out

- **Missing Security Headers:** it names where a control sits and not what it protects.
- **Session Cookie Missing Security Attributes:** every attribute is known and has its own finding, so nothing would be left for it to cover.
- **Cross-Site Scripting, as a parent:** reflected, stored, and DOM-based cover every case.
- **Improper Token Validation, as a parent:** the specific token findings cover the known cases.
- **Insecure Account Recovery, as a parent:** it named no root cause. Its cases are now separate findings.
- **Broken Tenant Isolation:** it mixed two issues. Reaching another tenant's record is an authorization finding. Missing separation behind the access checks is an isolation finding.
- **Weak TLS Configuration, Weak Password Policy, and Unrestricted File Upload:** each had several root causes and is now split.
- **Variants with the same root cause:** blind SQL injection, server-side request forgery without a visible response, and HTML injection without script. They use the main finding, with a modifier where the risk differs.

## Questions

- **New type:** should `isolation` be added for separation between tenants, applications, and networks?
- **Browser protections:** this type also names a place and not a purpose. It could become `cross-origin-access` for CORS, framing, cross-window messages, and JSONP. Strict Transport Security would move to cryptography, and script limits such as Content Security Policy would move to injection. Should it change?
- **BOPLA:** should OAFS-0001 be removed, as proposed on its line?

## Not covered yet

- **Documentation requirements** in ASVS, such as 2.1 and 6.1. They describe what a team should write down.
- **Areas that need their own planning:** memory safety, OAuth servers and OpenID providers beyond the entries above, cryptographic design, and WebRTC.
- **Other kinds of application**, such as mobile applications and features built on language models.
