# Terminology

Findings use precise terms so that readers and tools understand them in the same way. Use the terms below in every finding, concept, modifier, and behavior. Add a term when a review shows that a word was unclear.

## Web and browser terms

| Term | Meaning here |
| --- | --- |
| **Origin** | The combination of scheme, host, and port, such as `https://app.example.com`. Browsers use it to decide what a page may read. |
| **Site** | The scheme and the registrable domain, such as `https://example.com`. Browsers use it for `SameSite` cookies. `app.example.com` and `shop.example.com` are different origins but the same site. |
| **Registrable domain** | The part of a name that an organization can register, such as `example.co.uk`. It is also called eTLD+1. |
| **Host** | A name or address that a server answers on, without scheme or port. |
| **Cross-origin**, **cross-site** | Between two different origins, or between two different sites. A cross-site request is always cross-origin, but not the reverse. |
| **Trusted origin** | An origin that the application has deliberately allowed. Any other origin is **untrusted**. |
| **Malicious origin** | An origin that an attacker controls. A **page on a malicious origin** is what the user visits. |
| **Page** | A document that the browser displays, together with its scripts. |
| **Network path** | The systems and connections between a client and a server. An attacker there can read or change traffic that is not encrypted. |
| **Frame** | A part of a page that displays another page. The displayed page keeps its own origin. |
| **Untrusted network** | A network whose users the organization does not control, such as the internet or a network for guests. |
| **Response** | What the server returns for one request, whether or not it is a page. |
| **Credentials** (in a request) | What the browser adds to identify the user: cookies, HTTP authentication, and client certificates. A request that carries them is **credentialed**. |

## Application terms

| Term | Meaning here |
| --- | --- |
| **Application** | The software under test, including its pages, APIs, and server-side parts. |
| **Endpoint** | One method and path, or one API operation. |
| **Object** | A record, file, or other item that the application stores and a request can refer to. |
| **User** | A person or client that uses the application. A **signed-in user** has authenticated. |
| **Credential** | Something that proves identity, such as a password, a key, or a passkey. For what a browser adds to a request, see the table above. |
| **Authentication factor** | A kind of evidence of identity: something the user knows, has, or is. A **second factor** is of a different kind than the first. |
| **One-time code** | A short code that a user types in to prove control of a device or account. |
| **Authenticate again** | Prove identity during an active session, before a sensitive action. Titles use **Reauthentication**. |
| **Component** | Software from others that the application includes or runs on, such as a library, framework, runtime, or operating system. |
| **Tenant** | A customer organization whose data must stay separate from that of others. |
| **Untrusted input** | Any data that someone outside the application can influence, including stored data and headers. |
| **Validate** | Check input against defined rules, and refuse it if it does not meet them. The input is not changed. |
| **Business limit** | A limit that the business defines, such as an amount or a number of uses. A **rate limit** protects resources by restricting how often a client can use a function. |
| **Encode** | Change characters so that a certain context treats them as data, such as writing `<` as `&lt;` in HTML. The content stays the same. |
| **Sanitize** | Remove the unsafe parts of input and keep the rest, such as removing script from rich text. |
| **Source** and **sink** | Where untrusted input enters browser code, and the function or property that can run it. |
| **Secret** | A password, key, or token that software uses and that must not become known. A value that its provider intends to be public is not a secret. |
| **Security token** | A secret or signed value that grants something to whoever holds it, such as a session token, a reset link, or a one-time code. |
| **Reference token** | A random security token that the server looks up in stored data. |
| **Self-contained token** | A security token that carries its own data and a signature, such as a JSON Web Token (JWT). |
| **Entropy** | How unpredictable a value is, in bits. It depends on how the value is generated, not only on its length. |
| **Request forgery token** | A random value that shows that a request came from a trusted or intended workflow. It is also called a CSRF token or anti-forgery token. |
| **Session token** | The security token that identifies a signed-in session. |
| **Revoke** | Make a token or session unusable on the server before it expires. |
| **Expire** | Become unusable because a set time has passed. |
| **Third party** | An organization other than the application's owner. |

## Terms to avoid

| Avoid | Use instead | Why |
| --- | --- | --- |
| Website | Origin, site, page, or application | It can mean any of the four, and they have different security rules. |
| Address, for a URL | URL | An address can also be an IP, email, or postal address. |
| Stop accepting, for a token | Revoke | It is the established term for the action the server must take. |
| Domain, for an origin | Origin or host | A domain has no scheme or port. |
| Bypass, as the only description | The check that is missing or incomplete | It describes the result. "Allow-list bypass" is fine, because it names the check. |
| Attack names in titles, such as clickjacking | The missing or faulty control, with the attack name as an alias | The title should state the root cause. |
| Anti-forgery token, CSRF token | Request forgery token | One term for one thing. The finding for a missing defense uses the full name, browser-based request forgery, to separate it from server-side request forgery. |
| Login, logout | Sign-in, sign-out | The text already uses signed-in user. A URL such as `/logout` keeps its name. |
| Sensitive information | Sensitive data | One term for one thing. |
| Lacks, in titles | Missing | One term for one thing. |
| Principal, for a software account | Account or system identity | WASMS uses principal for a test user. |

## Title style

A title states the root cause in title case, without a verdict such as "vulnerability". Use one of these forms where it fits:

| Form | Example |
| --- | --- |
| Missing + control, or subject + Missing + control | Missing Rate Limiting; Session Cookie Missing Secure Attribute |
| Subject + Not + past participle | Token Signature Not Verified |
| Subject + active verb + object | Redirect Accepts Untrusted Target |
| Adjective + subject, for something that exists but is unsuitable | Insufficient Token Entropy; Overprivileged Database Account |
| Checked value + Allow-List Bypass | CORS Origin Allow-List Bypass; Redirect Target Allow-List Bypass |

Subject + state, such as "Directory Listing Enabled", is fine when the state itself is the issue. Do not turn a verb into a noun and add "Allowed": write "Redirect Accepts Untrusted Target", not "Redirection to Untrusted Target Allowed".

### Established names

An established name stays as the title only if it names one of these:

- **the interpreter that receives untrusted input:** SQL Injection, Server-Side Template Injection, and Cross-Site Scripting, where the browser runs the script
- **the check that failed:** Broken Object Level Authorization and Broken Function Level Authorization

All other names for an attack or its effect become aliases. Examples are open redirect, XXE, clickjacking, race condition, and session fixation. "Code Injection" is not used because it does not say which interpreter is meant.
