# Technical Training Materials Check

This amends Documents when the deliverable is a training pack built from the user's source documents, such as inspection instructions turned into a deck, a handbook and self study files. The base skill still supplies everything else.

## Map audience and use before writing

- List each deliverable with its audience, its setting and its time budget before drafting, such as a one hour live retraining deck for experienced staff versus phone files new hires read alone.

- Mark which deliverable is the main event and which are auxiliary, and spend depth accordingly. Inverting that order makes the live session thin and the reference files bloated.

- Write each file for the least experienced reader in its own audience. A self study file for zero base readers spells out every step in order and skips nothing an experienced worker would fill in silently, while a retraining deck can assume the experienced audience it was mapped for.

- Keep the spoken deck lean enough to present in its slot, and move detail into the auxiliary files the audience keeps. Say which file carries which detail so nothing is repeated everywhere or lost between files.

## Handle conflicting source values without stalling

- Collect contradictions between source documents, such as differing limits for the same test, and present them once with the pages they came from.

- Follow the user's ruling on scope, such as applying each customer's own requirement, and label values with the customer or source they belong to instead of forcing one number.

- Deliver a reviewable draft with open points marked when the user wants to see it and correct it themselves. Do not hold the whole pack hostage to a few unresolved values.

- Mark any definition you inferred rather than found in the sources, such as a customer abbreviation, so the expert reader can confirm it in one pass.

## Make technical figures trustworthy

- Audit every figure that teaches a reading or a procedure, including scale divisions, zero alignment, worked example values and the order of steps. A confident wrong reading teaches the error to every trainee.

- Prefer real photographs, manufacturer material and established tutorial images over self drawn diagrams for measuring tools and equipment, and keep a source list in the document. Recheck the licence or internal use basis the user expects.

- Match the figure to the actual tool used on site when the user supplies a photo or model. A generic version of the tool teaches controls and modes the trainees will never see.

- Align the number shown in the figure with the number in the worked example beside it, and read both back after any image swap. Changing the picture without changing the text is how the two drift apart.

- Cover every variant the user names, such as both mechanical and universal versions of a gauge, and warn about the common misreading for each, such as reading a reversed scale.

- Favour pictures over paragraphs in look and do guides, while keeping the step sequence complete. Fewer words must not mean skipped steps for a zero base reader.

## Deliver files the audience can open

- Deliver each file singly in a format that opens on the audience's phone when they will download and read it there. Send a compressed archive only when the user asks for one.

- Open or render each delivered file yourself and check page count, figure placement and text overflow before sending. A file the user cannot open has not been delivered.

- Name files by their use so a trainee can tell the deck, the handbook and the look and do guide apart from the file list alone.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- Use manufacturer and established tutorial pages through `browser.search` and `browser.open` for tool figures and procedures. Carry the exact tool type and variant into the search, and verify the reading method and scale values on the page before reusing its image or steps.

## Alternatives for better results

- Ask the user for a photo of each on site tool before building the figure set, when the model matters. One photo prevents a whole chapter teaching the wrong instrument.

- Send one sample chapter for the expert user's verdict on figure style before producing the full pack, when the look is unconfirmed.
