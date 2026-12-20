# Batch Video Generation Plugin

Equivalent of the "批量视频生成插件" shown in creator tutorials: the plugin
plans, Muse executes. There is no external plugin to install; this skill
plus the prompt-pack script is the plugin.

## Inputs to settle first

- One-line story or topic, target total duration, aspect ratio (9:16 default
  for Douyin/Xiaohongshu, 16:9 for landscape scenery).
- Continuity mode per project, never carried over from the last project:
  seamless tail-frame relay, or separate scenes with normal cuts.
  《18年的青岛》 is separate scenes; 古建舞 is seamless; 真人实测 is a
  single 10-second take and does not need batching.
- Style anchor: character (face, hair, outfit), scene, lighting, visual
  style. Write it once, then paste it verbatim into every shot prompt.
  Fixed characters from memory win: the 真人实测女生 sheet, the four
  《18年的青岛》 character images. For 十二系壁纸 the anchor is per-type
  differentiation, never one face for all types.

## Workflow

1. Split the story into N shots of about 10 seconds each. State the
   arithmetic up front: N shots, N×10 seconds, rounds of at most 6 shots.
   Each shot gets: scene, action by second (0-3 / 3-6 / 6-10), camera,
   dialogue (exact line, short) or no dialogue, sound, tail-frame note.
2. Build the prompt pack with `scripts/prompt_pack.py`: it stamps the style
   anchor into every shot prompt and emits a checklist, so no shot drifts.
3. Show the storyboard to the user and get approval before generating
   beyond a first sample shot when style or character is unconfirmed.
4. Generate shot by shot. Seamless mode: extract the real last frame of
   the finished shot with ffmpeg and pass it as the reference for the
   next shot; only the continuing action changes in the prompt.
5. Takes: draw up to 3 takes per shot only when the shot matters or the
   first take fails checks; quota is real, do not burn 3x by default.
   Score takes on realism, face/outfit consistency, join match, dialogue.
6. Check every join: extract frames just before and after, compare them
   yourself. Regenerate a mismatched downstream shot instead of hiding
   it under a crossfade. Check total duration with ffprobe.
7. Deliver each shot separately plus the stitched cut, so the user can
   reorder or drop a scene. Note any join that still shows, and remind
   about the AI生成 label when publishing.

## Hard limits to state honestly

- One generated clip is about 10 seconds; longer means segments.
- Face locking from reference images is imperfect; three-view + first
  frame helps but does not guarantee the same face.
- Chinese dialogue can sound off; keep lines short and exact.
- This runs as an agent workflow in chat, not a native button inside
  Muse. A space (web app) can be built as the visual front end for
  planning and tracking shots; generation still runs through the agent.

## Alternatives

- Single 10-second clip when the idea fits; batching adds joins to check.
- Storyboard stills first when scene order or look is unsure.
