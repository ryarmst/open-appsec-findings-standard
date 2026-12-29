# Findings list

This is the planned structure of the catalog: 207 findings, of which 111 are drafted. Titles, root causes, and parents are settled here before a finding is written.

**To comment on a finding, comment on its line in a pull request.** Each finding is one line. A finding indented under another is its child. A line gives the title, the ID or "planned", the kind, the ASVS 5.0 section it relates to, and **one root cause**. Common names that describe the attack, such as clickjacking, become aliases so that people can still find them.

The list follows the [key principles](principles.md) and the [terminology](terminology.md). A parent exists only for cases that its children do not cover, and its line names such a case.

**v1.0** marks the 111 findings planned for the first release: every finding drafted so far, and a selection of common and high-risk ones. A parent and its children are always in the same release, so that no case is left out. The rest follow in later releases.

IDs are assigned when a finding is merged. The ASVS section shows coverage only; the exact requirement is chosen when the finding is written.

## Authorization

- **Broken Function Level Authorization** (OAFS-0010, v1.0, vulnerability, ASVS 8.2): A function does not check whether the user may use it.
- **Broken Object Level Authorization** (OAFS-0011, v1.0, vulnerability, ASVS 8.2): A record is returned or changed without checking whether the user may reach it. A modifier raises the impact for records of another tenant.
- **Improper Authorization to Read Object Properties** (OAFS-0002, v1.0, vulnerability, ASVS 8.2, 15.3): A response includes properties that the user may not see. *Also known as: BOPLA.*
- **Improper Authorization to Modify Object Properties** (OAFS-0003, v1.0, vulnerability, ASVS 8.2, 15.3): A request can change properties that the user may not change. *Also known as: BOPLA; often miscategorized as mass assignment.*
- **Contextual Access Rule Not Enforced** (OAFS-0009, v1.0, vulnerability, ASVS 8.2): The server does not enforce a rule that depends on circumstances, such as the time, the location, or the state of a record.
- **Tenant Identifier Trusted from Request** (planned, vulnerability, ASVS 8.4): The application uses a tenant identifier from the request instead of the one tied to the session.
- **Permission Changes Not Applied Immediately** (planned, weakness, ASVS 8.3): Access decisions use an old copy of the user's permissions.
- **Cloud Storage Permissions Allow Public Access** (OAFS-0101, v1.0, vulnerability, no ASVS section): Storage permissions let anyone list, read, or change files that are not meant to be public.

## Isolation

These findings are about separation and least privilege, which limit harm when another control fails. They are reported even if every access check works.

- **Insufficient Tenant Isolation** (planned, missing defense, ASVS 8.4): Only the application's own access checks keep tenants apart, in a part of the system that no child describes, such as a message queue or search index.
  - **Tenant Data Not Separated in Database** (planned, missing defense, ASVS 8.4): Records of all tenants share tables, with no separate database, schema, or row-level rule behind the application's checks.
  - **Database Account Shared Across Tenants** (planned, missing defense, ASVS 8.4, 13.2): The application uses one database account that can reach the data of every tenant.
  - **File Storage Shared Across Tenants** (planned, missing defense, ASVS 8.4): Files of all tenants are reachable with the same storage location and credentials.
  - **Encryption Key Shared Across Tenants** (planned, missing defense, ASVS 8.4): One key protects the data of every tenant, so a leaked key exposes all of them.
  - **Cached Data Not Separated by Tenant** (planned, vulnerability, ASVS 8.4): The cache key does not include the tenant, so one tenant can receive data cached for another.
  - **Missing Resource Limits per Tenant** (planned, missing defense, ASVS 8.4): No limit applies to each tenant, so one can make the service unavailable to the others.
- **Separate Applications or Tenants Share an Origin** (planned, missing defense, ASVS 3.5): Content that should be separate is served from one origin, so the same-origin policy does not keep it apart.
- **Separate Applications or Tenants Share a Site** (planned, missing defense, ASVS 3.5): Origins differ, but share a registrable domain. Browsers treat them as the same site, so SameSite cookies give no protection between them.
- **Missing Egress Controls** (OAFS-0102, v1.0, missing defense, ASVS 13.2): Outgoing connections are not limited to the systems the application needs.
- **Application Service Has Unnecessary Privileges** (planned, exposure, ASVS 13.2): The application process runs with more operating system or cloud privileges than it needs.
- **Overprivileged Database Account** (OAFS-0005, v1.0, exposure, ASVS 13.2): The account that the application uses can do more than its purpose needs.
- **Uploads Stored in Executable Location** (planned, weakness, ASVS 5.3): Uploaded files are stored where the server treats them as code.

## Authentication

- **Missing Authentication for Sensitive Function** (OAFS-0068, v1.0, vulnerability, ASVS 8.2): A function that needs a signed-in user can be used without one.
- **Backend Service Accepts Unauthenticated Requests** (planned, missing defense, ASVS 13.2, 12.3): An internal service trusts any caller that can reach it on the network.
- **Response Reveals Whether Account Exists** (OAFS-0031, v1.0, weakness, ASVS 6.3): Responses differ between accounts that exist and accounts that do not. *Also known as: account enumeration.*
- **Missing Protection Against Password Guessing** (OAFS-0069, v1.0, missing defense, ASVS 6.3): Nothing slows or stops repeated sign-in attempts. *Also known as: brute force, credential stuffing.*
- **Weak Passwords Accepted** (OAFS-0070, v1.0, weakness, ASVS 6.2): Short, common, or known breached passwords can be set. *Also known as: weak password policy.*
- **Password Rules Discourage Strong Passwords** (planned, advisory, ASVS 6.2): Rules such as a low maximum length or blocked pasting work against strong passwords and password managers.
- **Default Credentials Not Removed** (OAFS-0071, v1.0, vulnerability, ASVS 6.3, 13.2): An account still has the password it was shipped with.
- **Multi-Factor Authentication Not Required** (OAFS-0072, v1.0, missing defense, ASVS 6.3): A password alone gives access where the risk calls for a second factor.
- **Multi-Factor Authentication Not Enforced on Server** (OAFS-0073, v1.0, vulnerability, ASVS 6.3): The server does not check that the second factor was completed. *Also known as: MFA bypass.*
- **One-Time Code Has Insufficient Entropy** (OAFS-0037, v1.0, weakness, ASVS 6.5): The code is short or generated predictably. Codes have their own minimum, because attempts can be limited.
- **One-Time Code Attempts Not Limited** (OAFS-0074, v1.0, vulnerability, ASVS 6.6): The number of guesses for one code is not limited.
- **One-Time Code Not Revoked After Use** (OAFS-0040, v1.0, weakness, ASVS 6.5): A second-factor code is accepted again during its validity period.
- **Authentication Factor Cannot Be Revoked** (planned, missing defense, ASVS 6.5): A lost or stolen factor, such as a security key, cannot be removed.
- **Insufficient Identity Verification in Account Recovery** (planned, vulnerability, ASVS 6.4): Recovery accepts weak evidence of identity that no child describes, such as support staff accepting a date of birth.
  - **Account Recovery Uses Secret Questions** (planned, weakness, ASVS 6.4): Answers can be guessed or found, and cannot be kept secret.
  - **Account Recovery Skips Multi-Factor Authentication** (planned, weakness, ASVS 6.4): A user who resets the password is signed in without the second factor.
- **Password Reset Link Uses Untrusted Host** (OAFS-0075, v1.0, vulnerability, ASVS 6.4): The link is built from a request header that the attacker controls. *Also known as: password reset poisoning.*
- **Administrators Can Set User Passwords** (planned, weakness, ASVS 6.4): An administrator can choose a user's password, and so act as that user.
- **Sensitive Account Change Without Reauthentication** (OAFS-0076, v1.0, missing defense, ASVS 6.2, 7.5): A session alone is enough to change the password, email address, or second factor.
- **User Not Notified of Sensitive Account Change** (planned, missing defense, ASVS 6.3): The user is not told when sign-in details change, so a takeover goes unnoticed.
- **OAuth Redirect URI Not Strictly Validated** (OAFS-0077, v1.0, vulnerability, ASVS 10.4): The server accepts more destinations for codes or tokens than the client registered.
- **OAuth Client Missing Browser-Based Request Forgery Protection** (planned, vulnerability, ASVS 10.2): The client does not check that a sign-in response belongs to a request it started.
- **OAuth Client Granted Unnecessary Scopes** (planned, exposure, ASVS 10.2, 10.4): A client receives more access than its purpose needs.
- **Deprecated OAuth Flow Enabled** (planned, weakness, ASVS 10.4): The server still offers a flow that exposes tokens or passwords by design.
- **Federated Account Matched on Unverified Attribute** (planned, vulnerability, ASVS 6.8): Accounts are matched on a value that another identity provider can also claim.

## Security tokens

- **Insufficient Token Entropy** (OAFS-0036, v1.0, weakness, ASVS 7.2, 11.5): A token is too short or comes from a predictable source. This is a flaw even if guessing it is not practical. *Also known as: predictable token.*
- **Excessive Token Expiration Time** (OAFS-0038, v1.0, weakness, ASVS 6.4, 6.5, 10.4): A token, such as a password reset link or access token, stays valid longer than its purpose needs.
- **Single-Use Token Not Revoked After Use** (OAFS-0039, v1.0, weakness, ASVS 6.4, 10.4): A token meant for one use is accepted again, such as a password reset link or OAuth code.
- **Token Signature Not Verified** (OAFS-0041, v1.0, vulnerability, ASVS 9.1): A self-contained token, such as a JSON Web Token (JWT), is accepted without a valid signature.
- **Token Signature Algorithm Not Restricted** (OAFS-0042, v1.0, vulnerability, ASVS 9.1): The token itself decides how it is verified, for example by stating that it has no signature. *Also known as: JWT algorithm confusion.*
- **Token Verified with Untrusted Key** (OAFS-0043, v1.0, vulnerability, ASVS 9.1): The application verifies a token with a key that the token itself supplies or points to.
- **Token Signing Key Has Insufficient Entropy** (OAFS-0044, v1.0, vulnerability, ASVS 11.2): The signing key is short or publicly known, so an attacker can find it and create tokens.
- **Token Expiration Not Enforced** (OAFS-0045, v1.0, vulnerability, ASVS 9.2): The token states when it expires, but the application does not check.
- **Token Audience Not Validated** (OAFS-0046, v1.0, vulnerability, ASVS 9.2, 10.3): A token issued for another service is accepted.
- **Token Type Not Validated** (OAFS-0047, v1.0, vulnerability, ASVS 9.2): A token issued for another purpose is accepted, such as an ID token used as an access token.

## Session management

- **Session Cookie Missing HttpOnly Attribute** (OAFS-0006, v1.0, missing defense, ASVS 3.3): Scripts on the page can read the session cookie.
- **Session Cookie Missing Secure Attribute** (OAFS-0048, v1.0, missing defense, ASVS 3.3): The browser may send the session cookie over an unencrypted connection.
- **Session Cookie Missing SameSite Attribute** (OAFS-0049, v1.0, missing defense, ASVS 3.3): The application leaves it to each browser to decide when other sites may cause the cookie to be sent.
- **Session Cookie SameSite Attribute Set to None** (OAFS-0050, v1.0, weakness, ASVS 3.3): The application allows every site to cause the cookie to be sent, without needing this.
- **Session Cookie Scope Too Broad** (OAFS-0051, v1.0, exposure, ASVS 3.3): The cookie is sent to other hosts that do not need it.
- **Session Token Not Renewed After Authentication** (OAFS-0052, v1.0, vulnerability, ASVS 7.2): The session token from before sign-in stays valid after it. *Also known as: session fixation.*
- **Session Not Revoked on Sign-Out** (OAFS-0032, v1.0, weakness, ASVS 7.4): The server does not revoke the session when the user signs out.
- **Other Sessions Not Revoked After Credential Change** (OAFS-0053, v1.0, weakness, ASVS 7.4): Existing sessions continue after the password or second factor changes.
- **Sessions Not Revoked When Account Is Disabled** (planned, weakness, ASVS 7.4): A disabled or deleted account can still be used until its sessions expire.
- **Missing Session Inactivity Timeout** (OAFS-0054, v1.0, missing defense, ASVS 7.3): An unused session does not end.
- **Missing Absolute Session Lifetime** (OAFS-0055, v1.0, missing defense, ASVS 7.3): A session that stays in use never ends.
- **Users Cannot View or Revoke Active Sessions** (OAFS-0056, v1.0, missing defense, ASVS 7.5): A user who suspects misuse has no way to see or stop other sessions.
- **Administrators Cannot Revoke User Sessions** (planned, missing defense, ASVS 7.4): There is no way to end the sessions of one user or of all users during an incident.

## Injection

- **SQL Injection** (OAFS-0004, v1.0, vulnerability, ASVS 1.2): Untrusted input becomes part of a SQL query.
- **NoSQL Injection** (OAFS-0057, v1.0, vulnerability, ASVS 1.2): Untrusted input changes the structure or operators of a NoSQL query.
- **LDAP Injection** (planned, vulnerability, ASVS 1.2): Untrusted input becomes part of a directory query.
- **Operating System Command Injection** (OAFS-0058, v1.0, vulnerability, ASVS 1.2): Untrusted input is interpreted by a system shell, such as Bash or PowerShell.
- **Operating System Command Argument Injection** (planned, vulnerability, ASVS 1.2): Untrusted input adds options to a fixed command, without a shell.
- **Untrusted Input Evaluated as Application Code** (OAFS-0059, v1.0, vulnerability, ASVS 1.3): Input reaches a function that runs code in the application's own language, such as `eval`. The finding names the language. *Also known as: code injection.*
- **Server-Side Template Injection** (OAFS-0060, v1.0, vulnerability, ASVS 1.3): Untrusted input becomes part of a template instead of its data.
- **XML Parser Resolves External Entities** (OAFS-0030, v1.0, vulnerability, ASVS 1.5): The parser loads files or URLs that the sender of the XML names. *Also known as: XML external entity injection, XXE.*
- **Deserialization of Untrusted Data** (OAFS-0061, v1.0, vulnerability, ASVS 1.5): Untrusted data decides which objects the application creates.
- **Reflected Cross-Site Scripting** (OAFS-0062, v1.0, vulnerability, ASVS 1.2): Input from the request is placed in the page without encoding for its context.
- **Stored Cross-Site Scripting** (OAFS-0063, v1.0, vulnerability, ASVS 1.2, 1.3): Saved input is placed in a page without encoding or sanitizing.
- **DOM-Based Cross-Site Scripting** (OAFS-0064, v1.0, vulnerability, ASVS 1.2, 3.2): Browser code passes untrusted input to a function that can run it. The report lists each source, such as a URL fragment, and sink, such as an element property.
- **HTML Injection** (OAFS-0065, v1.0, vulnerability, ASVS 1.2, 1.3): Untrusted input adds markup to a page, but scripts cannot be made to run.
- **HTTP Response Header Injection** (planned, vulnerability, ASVS 4.2): Line breaks in untrusted input are written to a response header. *Also known as: CRLF injection, HTTP response splitting.*
- **Email Header Injection** (planned, vulnerability, ASVS 1.3): Line breaks in untrusted input add recipients or headers to an email.
- **Spreadsheet Formula Injection** (planned, vulnerability, ASVS 1.2): Exported cells can start a formula that the spreadsheet program runs.
- **Untrusted Input Not Encoded in Logs** (planned, vulnerability, ASVS 16.4): Input with line breaks can create false log entries. *Also known as: log injection.*
- **Object Prototype Modifiable by Untrusted Input** (planned, vulnerability, ASVS 15.3): Untrusted property names change the defaults of every JavaScript object. *Also known as: prototype pollution.*
- **Web Page Missing Content Security Policy** (OAFS-0007, v1.0, missing defense, ASVS 3.4): No second layer limits which scripts can run if one is injected.
- **Content Security Policy Too Permissive** (OAFS-0066, v1.0, weakness, ASVS 3.4): The policy allows more than the page needs. Examples are inline scripts, dynamic code, a broad script source, a trusted host with a known bypass, any base URI, plugins, or any form target.
- **Content Security Policy Nonce Reused** (planned, weakness, ASVS 3.4): The nonce is the same in several responses, so an attacker can include it.
- **API Response Missing Browser Rendering Protection** (OAFS-0008, v1.0, missing defense, ASVS 3.2): A response meant for programs could run as a page if a browser opens it.
- **Missing Content Type Sniffing Protection** (OAFS-0067, v1.0, missing defense, ASVS 3.4): The browser may guess a different content type and treat data as script.

## Input validation

These findings are reported even if no injection flaw is known. Strict validation limits flaws that have not been found.

- **Input Not Validated Against Expected Format** (planned, missing defense, ASVS 2.2): Data with a defined format, such as an email address, is accepted when it does not follow it or when it uses risky parts of the standard.
- **Markup Accepted in Plain Text Field** (planned, missing defense, ASVS 2.2): A field such as a username accepts scripts or markup, even if no page currently runs it.
- **Input Validated Only in Browser** (OAFS-0096, v1.0, weakness, ASVS 2.2): The server does not repeat the checks that the page performs.
- **Input Changed After Validation** (planned, weakness, ASVS 1.1): A later step decodes, normalizes, or converts the input, so the checked value is not the one used. A conversion to similar characters, for example, can create a quote or path separator. *Also known as: Unicode best-fit mapping.*
- **Validation Relies on Blocked Patterns** (planned, weakness, ASVS 2.2): The check looks for known bad input instead of allowing known good input, so variations pass.
- **Parsers Interpret Input Differently** (planned, weakness, ASVS 1.5): Two components read the same URL, JSON, or XML in different ways, so a check in one does not hold in the other.
- **Duplicate Parameters Handled Inconsistently** (planned, weakness, ASVS 15.3): Components pick different values when a parameter appears twice. *Also known as: HTTP parameter pollution.*
- **Unexpected Data Type Accepted** (planned, missing defense, ASVS 15.3): A value of another type, such as an array instead of text, changes the result of a comparison. *Also known as: type juggling.*
- **Redirect Accepts Untrusted Target** (OAFS-0028, v1.0, vulnerability, ASVS 3.7): The application redirects the user to a destination from untrusted input without checking that it is trusted. *Also known as: open redirect.*
- **Redirect Target Allow-List Bypass** (OAFS-0029, v1.0, vulnerability, ASVS 3.7): A check on the target exists, but it matches only part of the URL.
- **Server Request Destination Not Restricted** (OAFS-0097, v1.0, vulnerability, ASVS 1.3): The server connects to a URL from untrusted input without checking that it is allowed. *Also known as: server-side request forgery, SSRF.*
- **Server Request Destination Allow-List Bypass** (OAFS-0098, v1.0, vulnerability, ASVS 1.3): A check on the destination exists, but a redirect, name lookup, or unusual address avoids it.
- **Client IP Address Taken from Untrusted Header** (planned, weakness, ASVS 4.1, 15.3): The application takes the user's IP address from a header that the user can set.
- **Inconsistent HTTP Message Boundaries** (planned, vulnerability, ASVS 4.2): Two systems disagree about where a message ends, in a way that no child describes, such as a response left over from an earlier request. *Also known as: HTTP desync.*
  - **Conflicting Request Length Headers Accepted** (planned, vulnerability, ASVS 4.2): Servers accept a request with contradictory length information, and each believes a different one. *Also known as: HTTP request smuggling.*
  - **Request Length Not Checked in Protocol Conversion** (planned, vulnerability, ASVS 4.2): A front-end server converts HTTP/2 to HTTP/1.1 without checking the length or line breaks. *Also known as: HTTP/2 downgrade smuggling.*
  - **Request Body Ignored on Reused Connection** (planned, vulnerability, ASVS 4.2): The server answers without reading the body, and then treats the body as the next request. *Also known as: client-side desync.*
- **Uploaded File Type Not Restricted** (OAFS-0099, v1.0, vulnerability, ASVS 5.2, 5.3): The type and content of a file are not limited to what the function needs. *Also known as: unrestricted file upload.*
- **Uploaded Files Not Scanned for Malware** (planned, missing defense, ASVS 5.4): Harmful files can be passed on to other users.
- **Untrusted Input Used in File Path** (OAFS-0100, v1.0, vulnerability, ASVS 5.3): A path or file name from untrusted input decides which file is opened. *Also known as: path traversal.*
- **Archive Entry Path Not Validated** (planned, vulnerability, ASVS 5.3): File names inside an archive are trusted when it is unpacked. *Also known as: zip slip.*

## Cross-application attacks

- **Missing Browser-Based Request Forgery Protection** (OAFS-0025, v1.0, vulnerability, ASVS 3.5): The application does not verify that a request originated from a trusted or intended workflow. *Also known as: cross-site request forgery, CSRF.*
- **Request Forgery Token Not Validated** (OAFS-0026, v1.0, vulnerability, ASVS 3.5): A token is sent, but a missing or made-up value is accepted.
- **Request Forgery Token Not Bound to Session** (OAFS-0027, v1.0, weakness, ASVS 3.5): A token from another session is accepted, or the token only has to match a cookie.
- **GET Request Changes State** (planned, weakness, ASVS 3.5): A request type meant only for reading changes data, which avoids protections such as SameSite=Lax.
- **WebSocket Connection Origin Not Validated** (planned, vulnerability, ASVS 4.4): The server accepts a connection from any origin with the user's session cookie. *Also known as: cross-site WebSocket hijacking.*
- **Missing Protection Against Framing by Untrusted Origins** (OAFS-0103, v1.0, missing defense, ASVS 3.4): The application does not limit which origins may show its pages in a frame. *Also known as: clickjacking.*
- **Cross-Window Message Origin Not Validated** (planned, vulnerability, ASVS 3.5): The page acts on messages without checking which origin sent them.
- **Cross-Window Message Sent Without Target Origin** (planned, vulnerability, ASVS 3.5): The page sends data with the target `*`, so any origin in that window can read it.
- **JSONP Endpoint Enabled** (planned, weakness, ASVS 3.5): The endpoint returns data as a script, which avoids the same-origin policy, whatever the data is.
- **User-Specific Data Included in Script Response** (planned, vulnerability, ASVS 3.5): A script file contains data for the signed-in user, and any origin can include it. *Also known as: cross-site script inclusion, XSSI.*
- **Missing Cross-Origin Opener Policy** (planned, missing defense, ASVS 3.4): Another origin that opens the page keeps a reference to its window.
- **Authenticated Resource Loadable by Other Origins** (planned, missing defense, ASVS 3.5): Another origin can load a resource with the user's session and learn from the result. *Also known as: cross-site leaks.*
- **CORS Misconfiguration** (OAFS-0014, v1.0, vulnerability, ASVS 3.4): The policy is wrong in a way that no child describes, such as still trusting a former supplier.
  - **CORS Policy Reflects Any Origin** (OAFS-0015, v1.0, vulnerability, ASVS 3.4): The response trusts whatever origin sent the request.
  - **CORS Policy Allows Wildcard Origin** (OAFS-0016, v1.0, exposure, ASVS 3.4): Every origin may read responses that were not meant for everyone.
  - **CORS Policy Trusts Any Subdomain** (OAFS-0017, v1.0, weakness, ASVS 3.4): Every subdomain is trusted, including forgotten or less secure ones.
  - **CORS Policy Trusts Null Origin** (OAFS-0018, v1.0, vulnerability, ASVS 3.4): The origin `null` is trusted, and a page from any origin can produce it.
  - **CORS Origin Allow-List Bypass** (OAFS-0019, v1.0, vulnerability, ASVS 3.4): The check matches only part of the origin, for example its ending.
  - **CORS Policy Trusts Unencrypted Origins** (OAFS-0020, v1.0, weakness, ASVS 3.4): A trusted origin uses plain HTTP, so an attacker on the network can impersonate it.
  - **CORS Policy Allows Unnecessary Credentialed Access** (OAFS-0021, v1.0, exposure, no ASVS section): Trusted origins may send requests with the user's session without needing it.
  - **CORS Policy Allows Unnecessary Methods** (OAFS-0022, v1.0, exposure, no ASVS section): Trusted origins may use methods that they do not need.
  - **CORS Policy Allows Unnecessary Headers** (OAFS-0024, v1.0, exposure, no ASVS section): Trusted origins may send request headers or read response headers that they do not need.

## Data handling and exposure

- **Internal Details in Error Messages** (OAFS-0034, v1.0, exposure, ASVS 16.5): Errors show technical detail, such as stack traces, to the user.
- **Software Version Disclosed** (OAFS-0078, v1.0, advisory, ASVS 13.4): Responses name the exact version of a component.
- **Sensitive Response Missing Cache Restrictions** (OAFS-0033, v1.0, missing defense, ASVS 14.3): The response does not tell caches not to store it.
- **CORS Response Missing Vary Header** (OAFS-0023, v1.0, weakness, no ASVS section): Caches are not told that the response depends on the origin.
- **Cached Response Depends on Input Missing from Cache Key** (planned, vulnerability, no ASVS section): The response changes with a header or parameter that the cache ignores, so one request can change what others receive. *Also known as: web cache poisoning.*
- **Cache Stores Private Response as Static File** (planned, vulnerability, ASVS 14.2): The cache decides by the URL alone, and the application answers a made-up file name with a private page. *Also known as: web cache deception.*
- **Sensitive Data in URL** (OAFS-0079, v1.0, exposure, ASVS 14.2): URLs contain secrets or personal data, and URLs are logged and shared.
- **Missing Referrer Policy** (planned, missing defense, ASVS 3.4): The application does not state how much of its URLs the browser may send to other origins.
- **Referrer Policy Shares Full URL with Other Origins** (planned, weakness, ASVS 3.4): A policy exists, but it sends the complete URL.
- **Sensitive Data in Browser Storage** (OAFS-0080, v1.0, exposure, ASVS 14.3): Sensitive data is kept in browser storage that no child describes, such as IndexedDB or the Cache API.
  - **Sensitive Data in Local Storage** (OAFS-0081, v1.0, exposure, ASVS 14.3): The data stays after the browser closes, and any script of the origin can read it.
  - **Sensitive Data in Session Storage** (OAFS-0082, v1.0, exposure, ASVS 14.3): Any script of the origin can read the data while the tab is open.
- **Sensitive Data Not Cleared on Sign-Out** (planned, weakness, ASVS 14.3): Data stays in the browser when the session ends.
- **Sensitive Data Shown Without Masking** (planned, exposure, ASVS 14.2): Full values are shown where a part would be enough.
- **Sensitive Data Shared with Third Parties** (planned, exposure, ASVS 14.2): Data is sent to an outside service that does not need it, such as analytics.
- **Sensitive Data in Logs** (planned, exposure, ASVS 16.2): Logs contain secrets or personal data.
- **User File Metadata Not Removed** (planned, exposure, ASVS 14.2): Files shared with others still contain details such as the place a photo was taken.
- **Secret Included in Client-Side Code** (OAFS-0083, v1.0, vulnerability, ASVS 13.3): A key or password is sent to every visitor.
- **Secret Stored in Source Code** (OAFS-0084, v1.0, weakness, ASVS 13.3): Everyone with access to the code also has the secret. *Also known as: hard-coded secret.*
- **Internal Files Publicly Accessible** (OAFS-0085, v1.0, vulnerability, ASVS 13.4, 15.2): Files that no child describes are deployed with the application, such as logs or internal documents.
  - **Source Maps Publicly Accessible** (OAFS-0086, v1.0, exposure, ASVS 13.4, 15.2): Files made for debugging reveal the original source code of the page.
  - **Source Control Metadata Publicly Accessible** (OAFS-0087, v1.0, vulnerability, ASVS 13.4): A folder such as `.git` lets anyone rebuild the source code and its history.
  - **Backup Files Publicly Accessible** (OAFS-0088, v1.0, vulnerability, ASVS 13.4): Old copies of code or data can be downloaded.
  - **Configuration Files Publicly Accessible** (OAFS-0089, v1.0, vulnerability, ASVS 13.4): Settings, which often include secrets, can be downloaded.

## Cryptography

- **Application Available over Unencrypted HTTP** (OAFS-0090, v1.0, vulnerability, ASVS 12.2, 4.1): The application can be used without encryption.
- **Missing HTTP Strict Transport Security** (OAFS-0091, v1.0, missing defense, ASVS 3.4): The browser is not told to use only encrypted connections. *Also known as: missing HSTS.*
- **HTTP Strict Transport Security Policy Too Weak** (planned, weakness, ASVS 3.4): A policy exists, but it is too short or does not cover subdomains.
- **Outdated TLS Version Supported** (OAFS-0092, v1.0, weakness, ASVS 12.1): The server still accepts protocol versions with known weaknesses.
- **Weak TLS Cipher Suite Supported** (OAFS-0093, v1.0, weakness, ASVS 12.1): The server still accepts weak encryption settings.
- **Untrusted TLS Certificate** (OAFS-0094, v1.0, weakness, ASVS 12.2): Browsers cannot verify the certificate, for example because it has expired.
- **TLS Certificate Not Verified by Application** (planned, vulnerability, ASVS 12.3): The application accepts any certificate when it connects to another service.
- **Unencrypted Connection Between Internal Services** (planned, missing defense, ASVS 12.3): Traffic inside the network can be read or changed.
- **Weak Password Hashing** (OAFS-0095, v1.0, weakness, ASVS 11.4): Passwords are stored with a fast or unsalted hash, or in a form that can be reversed.
- **Sensitive Data Stored Without Encryption** (planned, missing defense, ASVS 14.2): Stored data can be read by anyone who obtains the files.
- **Weak Encryption Algorithm or Mode** (planned, weakness, ASVS 11.3): Data is encrypted in a way that can be broken.
- **Encrypted Data Missing Integrity Protection** (planned, weakness, ASVS 11.3): Encrypted data can be changed without being noticed.

## Configuration

- **GraphQL Introspection Enabled** (OAFS-0035, v1.0, exposure, ASVS 4.3): Anyone can read the complete description of the API.
- **API Documentation Publicly Accessible** (planned, advisory, ASVS 13.4): Documentation meant for internal use can be read by anyone.
- **Outdated API Version Still Available** (planned, exposure, ASVS 15.2): An old version stays reachable without the protections of the current one.
- **Unnecessary HTTP Methods Enabled** (planned, advisory, ASVS 4.1, 13.4): The server answers methods that the application does not use.
- **HTTP Method Override Enabled** (OAFS-0112, v1.0, exposure, ASVS 4.1): A request can state another method than the one it was sent with, for example with `_method=POST`, so controls may consider the wrong method. *Also known as: HTTP verb tunneling.*
- **Administrative Interface Exposed to Untrusted Networks** (OAFS-0104, v1.0, exposure, ASVS 8.4): Only the sign-in page protects a powerful function that few people need to reach.
- **Debug Features Enabled in Production** (OAFS-0105, v1.0, exposure, ASVS 13.4, 15.2): Tools meant for development are available in the live system.
- **Directory Listing Enabled** (planned, exposure, ASVS 13.4): The web server shows the names of all files in a folder.
- **DNS Record Points to Unclaimed Resource** (planned, vulnerability, no ASVS section): A record points to an outside service that someone else can claim. *Also known as: subdomain takeover.*
- **Outdated Security Contact Details** (planned, advisory, no ASVS section): People who find a flaw cannot reach the right team.

## Components

- **Component with Known Vulnerability** (OAFS-0106, v1.0, vulnerability, ASVS 15.2): A published fix has not been applied.
- **End-of-Life Component** (OAFS-0107, v1.0, weakness, ASVS 15.2): The component no longer receives security fixes.
- **Dependency Source Not Restricted** (planned, vulnerability, ASVS 15.2): The build can fetch a public package in place of an internal one. *Also known as: dependency confusion.*
- **Untrusted Third-Party Code Loaded in Page** (planned, weakness, ASVS 3.6): The page runs code from an outside party without assurance, in a way that no child describes, such as from a domain that has expired.
  - **Third-Party Script Missing Integrity Check** (planned, missing defense, ASVS 3.6): The file is fixed and could be checked with Subresource Integrity (SRI), but is not.
  - **Third-Party Script Cannot Be Integrity Checked** (planned, exposure, ASVS 3.6): The provider changes the file at any time, as a tag manager does, so SRI cannot be used.
  - **Third-Party Script Loads Additional Scripts** (planned, exposure, ASVS 3.6): A checked script loads others that are not checked, so SRI protects only the first.

## Resource limits

- **Missing Rate Limiting** (OAFS-0108, v1.0, missing defense, ASVS 2.4): The number of requests from one client is not limited, or the limit is easy to avoid.
- **Cost of Request Not Limited** (planned, vulnerability, ASVS 15.2): One request can cause unlimited work, in a way that no child describes, such as an unlimited page size.
  - **Upload Size Not Limited** (planned, vulnerability, ASVS 5.2): Large files are accepted until storage or memory runs out.
  - **Archive Expansion Not Limited** (planned, vulnerability, ASVS 5.2): A small archive can expand to an extreme size.
  - **GraphQL Query Cost Not Limited** (planned, vulnerability, ASVS 4.3): The depth and cost of a query are not limited.
  - **Regular Expression with Excessive Backtracking** (planned, vulnerability, ASVS 1.3): Certain input makes a pattern take extremely long to evaluate. *Also known as: ReDoS.*

## Business logic

- **Workflow Step Order Not Enforced** (OAFS-0012, v1.0, vulnerability, ASVS 2.3): The server does not check that earlier steps were completed.
- **Business Operation Not Protected Against Concurrent Requests** (OAFS-0013, v1.0, vulnerability, ASVS 2.3, 15.4): Two requests at the same moment both pass a check that only one should. *Also known as: race condition.*
- **Missing Concurrency Control on Data Updates** (planned, missing defense, ASVS 2.3, 15.4): Two users who edit the same record are not told of each other, so the later change silently replaces the earlier one. *Also known as: lost update.*
- **Business Limits Not Enforced** (OAFS-0109, v1.0, vulnerability, ASVS 2.3): A documented limit on amount, quantity, or frequency is not checked.
- **Client-Supplied Value Trusted for Business Decision** (OAFS-0110, v1.0, vulnerability, ASVS 2.2): The server believes a value, such as a price, that it should work out itself.
- **Business Function Missing Protection Against Automation** (planned, missing defense, ASVS 2.4): Nothing separates scripts from people where that matters, such as limited sales.
- **High-Value Action Missing Second Approval** (planned, missing defense, ASVS 2.3): One person can complete an action that should need two.
- **Failed Operation Leaves Inconsistent State** (planned, weakness, ASVS 2.3): Completed steps are not undone when a later step fails.
- **Security Check Fails Open** (planned, vulnerability, ASVS 16.5): An error during a check lets the action continue.

## Logging

- **Security Events Not Logged** (OAFS-0111, v1.0, missing defense, ASVS 16.3): Important actions leave no record.
- **Security Events Do Not Trigger Alerts** (planned, missing defense, ASVS 16.4): Records exist, but nobody is told of an attack.
- **Logs Not Protected from Change** (planned, missing defense, ASVS 16.4): Someone who controls the application can remove the traces.
- **Content Security Policy Violations Not Reported** (planned, advisory, ASVS 3.4): The owners do not learn when the policy blocks something.

## Notes on structure

- **Injection names stay.** Names such as SQL Injection already state the root cause: untrusted input reaches a specific interpreter. The [title style](terminology.md#title-style) gives the rule.
- **Response splitting is not request smuggling.** Splitting happens when line breaks in input are written to a header, so it is an alias of HTTP Response Header Injection. Smuggling and desync happen when two systems measure a message differently, so they share the parent Inconsistent HTTP Message Boundaries. The two groups are linked as related.
- **Protections moved to their purpose.** Content Security Policy and content type protections limit injected scripts, so they are under injection. Strict Transport Security is under cryptography. Third-party scripts are under components.
- **Untrusted destinations are input validation.** Redirects, server requests, and file paths all use a location from untrusted input without checking it.
- **One finding for a permissive Content Security Policy.** Its directives share one fix, one test, and usually one risk. Each weak directive is an affected item. The finding must describe each kind of weakness, including a trusted host with a known bypass, and behaviors record them separately.
- **CORS stays split.** Its findings differ in fix and risk: trusting any origin exposes data, while broad methods only weaken a layer.
- **Session timeouts stay split.** One ends unused sessions and the other limits every session, and an application can lack either.
- **Local and session storage stay split.** Data in local storage remains after the browser closes, so the risk differs.
- **Types follow the purpose.** Account administration, file handling, and caching are not types, because each touches several purposes. Tags connect their findings instead.
- **Security tokens and authentication.** Security tokens cover what every token needs, whatever it is for. One-time codes are an authentication factor, so they are under authentication.

## Considered and left out

- **Improper Authorization, as a parent:** functions, records, properties, and circumstances each have a finding. OAFS-0009 now covers circumstances and is named for them.
- **Missing Security Headers:** it names where a control sits and not what it protects.
- **Session Cookie Missing Security Attributes:** every attribute is known and has its own finding.
- **Broken Object Property Level Authorization (BOPLA):** its two children covered every case. Both still carry the name so that a search finds them. The ID of its draft, OAFS-0001, stays unused.
- **Cross-Site Scripting, as a parent:** reflected, stored, and DOM-based cover every case with a script. HTML Injection covers markup without one.
- **Variants with the same root cause:** blind SQL injection, and server requests without a visible response. They use the main finding, with a modifier where the risk differs.

## Not covered yet

- **Documentation requirements** in ASVS, such as 2.1 and 6.1. They describe what a team should write down.
- **Areas that need their own planning:** memory safety, OAuth servers and OpenID providers beyond the entries above, cryptographic design, and WebRTC.
- **Other kinds of application**, such as mobile applications and features built on language models.
