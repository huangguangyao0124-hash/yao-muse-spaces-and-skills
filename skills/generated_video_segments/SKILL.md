# Generated Video in Segments

## Settle the shape before generating

- Check the longest single clip the current video tool can generate before planning segment lengths, since that limit changes between model versions. A single clip of thirty seconds was verified on 2026-12-18, so recheck rather than assuming either ten or thirty seconds, and state the plan as a segment count and a total duration before generating beyond a first sample clip.

- Prefer the longest single clip that fits each segment. Splitting a segment the tool could have made in one pass adds joins and spends generation quota for no gain.

- Restate that arithmetic when the user changes a number mid-task, and generate to the corrected total rather than the first number mentioned.

- Ask which continuity mode this project wants when it is not already clear, seamless continuous action or separate scenes joined by normal cuts.

- Never carry the continuity mode over from the previous video project, since the same user may want invisible joins on one piece and plain separate segments on the next.

- Generate one sample segment first and wait for approval when the style, character or look is unconfirmed, or when the user asks to see one before the rest.

- Settle the audio plan before generating, choosing between narration generated with the clip, spoken dialogue with lip movement, ambient sound only, or a silent cut the user dubs later. A script that includes narration lines does not prove the generated clip contains them.

- Confirm the audio plan in the sample segment before generating the rest, and check the delivered file actually carries the expected sound. Regenerating a finished segment to add narration the user then decides to record themselves wastes that generation.

- Budget the segment count against the generation quota you can observe, and state only the window and reset time the tool actually shows. Do not present a daily or weekly allowance as fact when the tool has not said which it is.

- Prepare a handoff pack when quota blocks the remaining segments and the user can generate elsewhere. Include the reference image, the exact remaining prompts, the character and style lock wording, the approved segments and the audio plan, then stitch and verify the returned segments in order when they come back.

## Make seamless segments actually seamless

- Never splice two independently generated clips and present the result as seamless, since camera position, costume and lighting usually jump at the join.

- Extract the last frame of the finished segment with `ffmpeg` and pass that frame as the image input for the next `media.generate_video` call, or continue with the prior result snapshot when that better preserves the scene.

- Keep the character, costume, setting and camera description identical across the segment prompts, and describe only the action that continues.

- Regenerate a downstream segment whose opening frame does not match the previous ending. Do not hide the mismatch under a crossfade or dissolve, since the overlap shows both takes at once as a ghost or residual image even when single frames look matched.

- Cut on a matched frame or during fast motion instead, so the action covers the join without blending the two takes.

## Make separate segments read as scenes

- Generate each scene as its own clip with its own prompt when the user wants separate segments, and let the joins be ordinary cuts.

- Repeat the same character and style description in every scene prompt so the pieces still belong to one piece.

- Deliver the individual segments as well as any joined version, so the user can reorder or drop a scene without asking for a rebuild.

## Verify before delivering

- Check the joined file duration with `ffprobe` and confirm it matches the segment count the user approved.

- Extract a run of frames across each join with `ffmpeg`, not only the frames either side, and compare them yourself at full size before claiming a join is invisible. Ghosting lives in the frames during the join.

- Offer a single clip version early when a seamless extension still shows at the join after a fix attempt. One clip that fits the idea beats a longer video with a visible seam, and the user may prefer the shorter cut.

- Say plainly how many segments the video has, how long it runs and which continuity mode you used, and name any join that still shows.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer a storyboard of still frames for approval before generating segments when the user is unsure about scene order or look.
