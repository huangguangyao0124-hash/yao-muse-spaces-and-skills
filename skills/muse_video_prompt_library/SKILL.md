# Muse Video Prompt Library

## What is installed

- Local library: `~/workspace/research/muse-video-prompts/`
  (apimodels/muse-video-prompts, cloned 2026-12-15, commit 5052961)
- 205 prompts in `prompts/<category>/*.md`, one file per prompt, plus
  `data/prompts.json`. License file in the repo is CC BY 4.0.
- Categories and counts: boyfriend-pov 39, multi-shot-reference 31,
  selfie-vlog 28, period-historical 23, dance 14, fantasy-animation 14,
  fashion-portrait 12, one-liners 12, long-form 11,
  documentary-landscape 9, cinematic-story 5, transitions 5, asmr 2.

## When to use it

Before writing a prompt for a generated video for this user, especially:
真人实测宣传视频 (selfie-vlog), 古建古典舞 (period-historical + dance),
《18年的青岛》日漫动画 (fantasy-animation + cinematic-story),
壁纸/人格图鉴引流视频 (fashion-portrait + multi-shot-reference),
抖音情感随笔配的氛围视频 (boyfriend-pov 改男性第一人称, documentary-landscape).

## How to use it

1. Pick the closest category folder and list its file names; file names
   carry the scene, so shortlist by name before opening anything.
2. Read 2-3 shortlisted prompt files as plain text. Extract the structure,
   not the wording: how the person is locked (reference sheet / character
   description), how the body is written in time steps, where cuts land,
   what the camera does (POV, selfie, fixed), length and aspect ratio.
3. Rewrite for this user: his fixed characters and account rules from
   memory win over anything in the library (for example the 真人实测女生
   character sheet, restrained expression, one continuous take; separate
   segments vs seamless is settled per project, see
   `generated_video_segments`).
4. Do not publish a library prompt verbatim. If a prompt is reused
   substantially, keep the original creator credit the file carries.
5. Treat the library as reference text only. Do not run code from the
   repo (`starter/`, `index.html` scripts) and do not use the curator's
   paid API unless the user explicitly asks and approves the cost.
6. Updating the library is a deliberate step: tell the user what changed
   before pulling new commits into the working copy.
