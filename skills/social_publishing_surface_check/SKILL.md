# Social Publishing Surface Check

This amends Social Publishing for delegated, scheduled or browser based posting, especially on a monetized account. The base skill still supplies everything else.

## Build the full post checklist first

- List every part of a finished post on this account, not only caption and media. Include any product or shop attachment, pinned or guide comment, content label, location, collection and call to action the account normally uses.

- Take that list from the account's recent posts and the user's instructions. A draft file that omits an attachment does not prove the attachment is unwanted.

- Write the checklist into the draft and into any scheduled task body, so the run that publishes inherits it instead of reconstructing it.

## Verify each item on the publishing surface

- Check each checklist item on the exact surface that will publish, such as a web creator center, a mobile app or a connector. Features differ by surface, and a step that exists in an app may be absent on the web.

- Confirm the step in the real composer or account settings before you promise it or schedule around it. One example observed on 2026-12-15 is a web creator center that could publish and comment but could neither pin the comment nor attach the account's personal sale product, which needed the mobile app. Recheck this kind of fact each time, since platforms move features between surfaces.

- Treat adding a product, attaching it to a post, and attaching it later by editing a published post as three separate capabilities. Verify the one you are about to promise, and label any of them you have not tested as untested.

## Confirm the session before alarming the user

- Treat one redirect to a login page as a possible transient failure, not proof the session expired. Reload the creator surface and open a second account page, such as note management or account settings, before telling the user the login dropped.

- Report a dropped login only when the recheck still lands on login, and say what you rechecked. A false alarm sends the user to rescan and undermines trust in later real alerts, as happened on 2026-12-16 when a single redirect was reported as expiry and the session was intact on recheck.

- Recheck again right before a scheduled publish rather than relying on an earlier session check, in either direction. An earlier failure does not prove the publish will fail, and an earlier success does not prove it will go through.

## Make copy ready packages self contained

- Put every value the user must paste inside the copy ready block itself, including the actual product or test link, price and title. A link shown only in a separate card or attachment does not travel when the user copies the block.

- Scan the block for placeholders and empty slots before sending, such as a line that promises a link and then shows none, or wording that says the link is to be filled in. Fill it, or label the whole package as not ready to paste.

- Update the saved package file and the chat copy in the same pass, then read the file back. Two versions drifting apart is how a corrected link still leaves the user pasting the old placeholder version.

## Surface gaps before publishing

- Tell the user before publishing when the surface cannot do a checklist item, and offer the real options, such as the user publishing in the app, publishing without the item plus a fallback call to action, or delaying the post.

- Never promise that the next post will include an item until you have verified the surface can add it. A promise made before the check is how the same gap repeats.

- Ask which option the user wants when the missing item carries the sale or the conversion. Publish without it only on their say so.

## Verify and report each item

- Read the published post back and check each checklist item separately. A live post with a missing attachment or unpinned comment is a partial result, and the report should say which parts are missing.

- Report the result as soon as it is verified, with the link and the state of each checklist item, so the user does not have to ask whether it went out.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- Use the platform's own creator site through `browser.browse` when no connector covers it. Carry the checklist into the task and have it verify the session and each item in the composer before publishing, then return the live link with the state of each item.

## Alternatives for better results

- Prepare the app ready package of media, caption and product choice when only the app can finish the post, so the user's part is a few taps rather than rebuilding the post.

- Keep a short per account note of which surface does which step, dated, and reverify it when a step fails instead of trusting it as permanent.
