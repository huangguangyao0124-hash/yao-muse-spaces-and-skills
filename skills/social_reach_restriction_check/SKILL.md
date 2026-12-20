# Social Reach Restriction Check

This amends Social Content Performance when the user asks whether a post is throttled, limited or not being recommended. The base skill still supplies everything else.

## Get the backend verdict first

- Treat the public post page as unable to rule out a restriction. A post can open normally with visible comments and no warning while the creator backend already shows reduced traffic.

- Ask for, or open, the creator backend work diagnosis for that exact post before concluding. Read its stated reason, traffic note and any appeal or supplement deadline from that screen.

- Say plainly that the question is undecided when only the public page and early engagement are visible. Low early likes fit both a restriction and a post that simply did not land, so do not lead with either verdict.

- Compare plays and traffic source with the account baseline only after the backend verdict is known. Numbers explain impact, they do not replace the diagnosis.

## Find the likely cause in the copy

- When the reason is high similarity or duplicate content, scan the post for quoted lines, viral aphorisms, list parallelism and stock sentence frames. Check them against references the user shared recently, the account's other posts and any secondary account, since a single copied opening line can trigger the match.

- Name the exact suspect passage when you find one, and separate it from the rest of the copy. A precise cause makes the appeal honest and tells the user what to change next time.

- Check future drafts the same way before publishing. Rewrite a borrowed line in the user's own words or credit it, rather than opening with a verbatim line from another creator.

## Appeal without destroying the evidence

- Tell the user not to delete the post before review, since deletion can end the appeal.

- Draft the appeal from the real facts, admitting any quoted line as a quote and grounding the rest in the user's own material and drafts. Do not claim every word is original when a passage was borrowed.

- Surface any supplement deadline in the first reply about the appeal, with the date and time, and say what material to add, such as draft screenshots and a short explanation.

- Report the outcome as pending until the platform answers. Submitting an appeal is not a restored recommendation.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- Use the platform's own creator center through `browser.browse` when the account is signed in there. Carry the exact post link and have it return the work diagnosis wording, traffic note and appeal deadline, not only public engagement counts.

## Alternatives for better results

- Ask the user for a screenshot of the backend diagnosis when the signed in surface is unreachable. One screenshot settles what public page checks cannot.

- Keep a short dated note of restriction reasons and suspect passages for the account, so the next draft check starts from real triggers instead of folklore.
