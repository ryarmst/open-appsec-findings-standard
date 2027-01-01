# Key principles

These are the goals and rules behind the project's decisions. When a new case is unclear, decide it by these. Update this document whenever a decision or a review comment would guide later ones, and keep each rule to a few lines. The [design plan](design-plan.md) has the details.

## Goals

- Give consultants and internal testers one shared set of finding names, descriptions, and mappings, with text ready for reports.
- Name the cause precisely, so that the reader knows what is wrong and what to fix.
- Help strengthen defenses, and not only list what could be exploited during a test.
- Stay free to use for any purpose, with OpenCRE as the link to other standards.

## What to report

1. **Testing never finds every flaw.** A defense that seems unnecessary today may be the only thing that limits a flaw nobody has found. Report missing and overly broad defenses even when no way to exploit them is known.
2. **Conditions change the risk, not whether to report.** Public data, a protective cookie setting, or a sound origin check lowers the rating. It does not remove the finding.
3. **Broad by purpose is not a finding.** A wildcard origin on public fonts is correct.
4. **Not every finding is a vulnerability.** Weaknesses, missing defenses, excess access, and advisories belong here too. A control that is absent is a missing defense, or a vulnerability if its absence can be exploited directly. A control that is present but flawed is a weakness.
5. **Each missing layer counts.** A second layer that would limit a failed control is its own finding when it is absent. For example, a shared database account for all tenants is reportable even if every access check works. So is a code with too little entropy, even if guessing it is not practical.

## How findings are organized

6. **One specific root cause.** This is the key goal for every finding. The title states that cause, and not the attack or its effect: "Session Token Not Renewed After Authentication", not "Session Fixation". Common attack names become aliases, with the exceptions in the [title style](terminology.md#title-style). A few may need to be broader, but never only to make reporting shorter.
7. **Purpose before mechanism.** Name and group findings by what a control protects, and not by where it is set. This applies to types as well, and tags carry the technology. "Missing Security Headers" says nothing about security, because headers serve unrelated purposes.
8. **A parent covers what its children do not.** Create one only if real cases would fit no child, and name such a case in it. It needs at least two children. If the children cover everything, there is no parent. Session cookie attributes are an example: all of them are known, so each has its own finding. A missing check and a flawed check are siblings, never parent and child.
9. **Split by substance.** If it is unclear whether two cases share a root cause, split them when at least two of these differ: fix, test method, typical risk. Several weak settings of one control, such as the directives of one Content Security Policy, are then one finding with an item for each.
10. **Report one level for the same evidence.** Never report a finding together with its parent or child.
11. **Connect findings across parents.** Use a related link with a reason for people, and shared behaviors to show what to check next.
12. **Agree the list before the text.** Settle titles, root causes, and parents first, with one line for each finding so that each can be discussed.

## Risk

13. **Rate risk, not severity.** The baseline is a starting point with stated assumptions. The tester decides the final rating.
14. **Count each factor once.** A condition belongs in the baseline assumptions or in a modifier, not both. When two findings share a cause of harm, only one carries its risk.
15. **Write conditions precisely.** A modifier applies only when the condition changes this issue's risk. "Affects administrators" is too loose; "makes administrators more exposed to attack" is not.

## Behaviors

16. **Behaviors are neutral.** They record what an application does. Findings judge it.
17. **A match is a candidate.** A person or a further check confirms it before it is reported. Normal settings that may still be too broad prompt a review instead, so a sound application produces no candidates.
18. **"Checked and fine" is not "never checked".** Record results that are not a problem.

## Writing and sources

19. **Use precise terms.** Follow the [terminology](terminology.md). Write "origin" where a browser compares origins, and never "website". Prefer the technical term to a paraphrase: "the server must revoke the token", not "the server must stop accepting it".
20. **Name the real mechanism.** Describe how a flaw works in practice, such as a check that only looks at the end of a domain, and not how it looks.
21. **Cover every case the finding includes.** Do not describe one form of an issue as if it were the only one. Request forgery, for example, can need only a link, and does not always rely on a session. Give a single case as an example, and check words such as "only", "must", "always", and "because".
22. **State facts, not filler.** Remove words that add no information, such as "data that matters to the user". Say what is affected and how. The site and tools follow this too: use a label where it is enough, and put the content before any explanation.
23. **Leave the writing to the tester.** Technical Details is written from scratch for each report, which is faster than replacing many small highlighted parts. Supply a structure only where every report needs the same one, such as a table of tokens before and after sign-in, and leave its cells blank. The evidence to include is listed in Reporting Guidance.
24. **Show risk in a table.** Use one table with a colored risk cell for each rating, and give each affected item its rating in the same way. Do not divide a section by risk.
25. **State recommendations as requirements.** Begin with what the application "must" do. Name the way that the platform or framework recommends, then a design that prevents the flaw everywhere, such as one central authorization mechanism. Add what to log where refused requests can reveal an attack.
26. **Write "may be able to" where success is not certain.** An attacker "can" do something only if nothing else has to be true.
27. **Do not teach testing.** The OWASP WSTG does that. State what must be seen, not how to look for it. The evidence lines in behaviors do this.
28. **Everything is new and generic.** Never include client data, or text from an employer, client, or share-alike source.
29. **OpenCRE is the hub for mappings.** Choose a requirement by the text of the standards it links to, because its name can mislead. Map directly only where it has gaps, state why when nothing fits, and report the gaps.
30. **Drafts need a person.** Text written with a language model stays in draft until a person has reviewed it.
31. **IDs are permanent.** They never change meaning and are never reused.
