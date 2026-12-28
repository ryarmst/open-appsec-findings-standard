# Key principles

These are the rules behind the project's decisions. When a new case is unclear, decide it by these. Add a principle when a decision will guide later ones, and keep each to a few lines. The [design plan](design-plan.md) has the details.

## What to report

1. **Testing never finds every flaw.** A defense that seems unnecessary today may be the only thing that limits a flaw nobody has found. Report missing and overly broad defenses even when no way to exploit them is known.
2. **Conditions change the risk, not whether to report.** Public data, a protective cookie setting, or a sound origin check lowers the rating. It does not remove the finding.
3. **Broad by purpose is not a finding.** A wildcard origin on public fonts is correct.
4. **Not every finding is a vulnerability.** Weaknesses, missing defenses, excess access, and advisories belong here too.

## How findings are organized

5. **Split by substance.** Make separate findings when at least two of these differ: fix, test method, typical risk.
6. **A parent must be reportable.** It is the broadest issue that one finding and one recommendation can cover. Anything broader is a type.
7. **Report one level for the same evidence.** Never report a finding together with its parent or child.
8. **Connect findings across parents.** Use a related link with a reason for people, and shared behaviors to show what to check next.

## Risk

9. **Rate risk, not severity.** The baseline is a starting point with stated assumptions. The tester decides the final rating.
10. **Count each factor once.** A condition belongs in the baseline assumptions or in a modifier, not both. When two findings share a cause of harm, only one carries its risk.
11. **Write conditions precisely.** A modifier applies only when the condition changes this issue's risk. "Affects administrators" is too loose; "makes administrators more exposed to attack" is not.

## Behaviors

12. **Behaviors are neutral.** They record what an application does. Findings judge it.
13. **A match is a candidate.** A person or a further check confirms it before it is reported. Normal settings that may still be too broad prompt a review instead, so a sound application produces no candidates.
14. **"Checked and fine" is not "never checked".** Record results that are not a problem.

## Writing and sources

15. **Name the real mechanism.** Describe how a flaw works in practice, such as a check that only looks at the end of a domain, and not how it looks.
16. **Do not teach testing.** The OWASP WSTG does that. State what must be seen, not how to look for it. The evidence lines in behaviors do this.
17. **Everything is new and generic.** Never include client data, or text from an employer, client, or share-alike source.
18. **OpenCRE is the hub for mappings.** Map directly only where it has gaps, state why when nothing fits, and report the gaps.
19. **Drafts need a person.** Text written with a language model stays in draft until a person has reviewed it.
20. **IDs are permanent.** They never change meaning and are never reused.
