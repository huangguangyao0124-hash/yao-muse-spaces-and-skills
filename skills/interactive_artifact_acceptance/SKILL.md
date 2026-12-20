# Interactive Artifact Acceptance

## Name the core actions before building

- Write the few actions the artifact exists for as plain verbs with a visible result, such as mention a member and get that member's reply, drag a node and have it stay put, or type an instruction and receive the answer in place.

- Distinguish a real action from a lookalike. An input that edits displayed text is not a session, a mention that only renders a name has not woken anyone, and a generated image that cannot be opened is not yet usable.

- Research the reference product the user names before imitating it, and copy its interaction model rather than only its layout. Note how it handles selection, dragging, opening detail, connecting items and returning to the overview.

- Ask one short question only when the core action itself is ambiguous. Build the obvious reading when the user's words already name the action and its result.

## Test every core action yourself

- Exercise each core action end to end in the built artifact before saying it is ready, with realistic content rather than an empty state. Follow the result through to where the user reads it.

- Test the awkward paths the user will hit first, including overlapping items, items partly off screen, long text, repeated clicks, refresh during a pending reply and reopening the artifact later.

- Check that state survives a refresh without inventing events. A reload must not announce a fresh join, duplicate a message, lose a position the user set or reset work in progress.

- Check responsiveness with a realistic amount of content. A surface that stutters, lags behind typing or refreshes itself while being used fails acceptance even when every feature exists.

- Verify the artifact at the width the user will open it on, and confirm tap targets work there and double click targets work with a pointer, rather than testing only one input style.

## Fix, then retest the same action

- Reproduce the exact failing action the user reports before changing code, then repeat that same action after the fix. A rebuilt page is not evidence the action now works.

- Keep one formal version in front of the user. When a rebuild replaces an earlier artifact, retire or clearly supersede the old one in the same pass so the user never has to ask which of two copies is current.

- Preserve the user's existing content and records across a rebuild, and say what carried over. A fix that empties the artifact trades one failure for another.

## Report what was actually tested

- Say which core actions you exercised and what result you saw, in the user's terms rather than build terms.

- Name anything you could not test, such as a member whose account is not connected yet or a device you cannot reach, and leave that part described as untested instead of ready.

- Invite the user to try the one action that matters most first, so their verdict lands on the core rather than on decoration.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ship a small working core the user can test before adding secondary panels, when the interaction model is unproven. Their correction on one real action is worth more than a complete looking surface.

- Record the core action list with the artifact so later revisions retest the same actions instead of rediscovering them from complaints.
