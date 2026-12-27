---
name: ai-animation-production
description: Run the full AI animated video pipeline, from idea to exported Reel, TikTok, Short or YouTube video, stage by stage with approval gates and credit costs. Use when starting a video project, storyboarding, making a shot list, animating stills, adding lip-sync, editing, doing quality control or exporting.
---

# AI animation production

Read `CLAUDE.md`, `workspace/APPROVALS.md`, `workspace/production/WORKFLOW.md` and `TOOLS.md`.

## Start a project

1. If the production direction is not approved, stop at planning.
2. Copy `workspace/projects/_TEMPLATE` to `workspace/projects/YYYY-MM_short-name`. Fill in PROJECT.md.
3. Ask only for what is missing: goal, platform, length, voice brief.
4. Check credits. Give a cost table for the whole video (stills, clips, voice, lip-sync, music, about
   30% for retakes) and say which parts the owner could make in Flow or CapCut instead.

## At every stage

- Say which stage and gate this is, the tool, why, the input, the output and what it feeds.
- Save prompts, seeds, model names and job ids beside the output so a shot can be repeated.
- Only the script gate waits for the owner (see CLAUDE.md). Pass later gates on your own checks
  and report what you could not check. Publishing and spending always wait for a yes.
- Hosted tool links can expire: tell the owner to download anything worth keeping. This container is
  temporary and video files are not committed.

## With other skills

- Prompts and style checks: `visual-style-analysis`. Characters: `character-consistency`.
  Any spoken Tunisian word: `tunisian-derja-voiceover`.
- Paid vidIQ generation: load `vidIQ:vidiq-video-generation` for current call rules. This workspace's
  gates still apply, so always quote first and pass the approved still as the start frame. Never let
  the tool write Derja narration itself.
- Publishing: `vidIQ:vidiq-publishing` or Metricool. Draft first.

## Owner-operated tools

Deliver a ready pack per shot: file to upload, prompt to paste, settings, expected result, and the most
likely failure with its fix. Teach the reason once so the owner can do the next one alone.
