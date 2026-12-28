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
| **Response** | What the server returns for one request, whether or not it is a page. |
| **Credentials** (in a request) | What the browser adds to identify the user: cookies, HTTP authentication, and client certificates. A request that carries them is **credentialed**. |

## Application terms

| Term | Meaning here |
| --- | --- |
| **Application** | The software under test, including its pages, APIs, and server-side parts. |
| **Endpoint** | One method and path, or one API operation. |
| **User** | A person or client that uses the application. A **signed-in user** has authenticated. |
| **Tenant** | A customer organization whose data must stay separate from that of others. |
| **Untrusted input** | Any data that someone outside the application can influence, including stored data and headers. |
| **Security token** | A secret or signed value that grants something to whoever holds it, such as a session token, a reset link, or a one-time code. |
| **Reference token** | A random security token that the server looks up in stored data. |
| **Self-contained token** | A security token that carries its own data and a signature, such as a JSON Web Token (JWT). |
| **Entropy** | How unpredictable a value is, in bits. It depends on how the value is generated, not only on its length. |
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
| Principal, for a software account | Account or system identity | WASMS uses principal for a test user. |
