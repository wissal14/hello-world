# Tools: checked 2026-12-27

Re-check before relying on a row. Prices are vidIQ credits and change:
use `vidiq_generation_models_list`, `vidiq_balance` and each tool's `quoteOnly`.

## Free route (default, owner's instruction)

Limits seen in web searches on 2026-12-27, many from secondary sites. Confirm in the tool itself.

| Step | Free tool | Limit or catch |
|---|---|---|
| Script, shot list, prompts | Claude, this workspace | |
| Stills | Google Flow or Gemini app | Daily limits |
| Clips | Google Flow, Veo 3.1 Lite | About 50 credits a day, 10 per 4-8 s clip, no rollover, 18+ |
| Clips, alternative | Wan 2.2 on a free hosted demo or notebook | Queues and short GPU time; not tested |
| Voice, best accent | Owner's own recording | |
| Voice, synthetic | Azure ar-TN Hedi or Reem, F0 tier | About 0.5M characters a month; sign-up may ask for a bank card; confirm these voices are included |
| Lip-sync | No free route verified | Prefer shots that need none; test before promising |
| Edit, captions | CapCut free | Some effects are Pro only |
| Music and effects | CapCut's library | Check the licence for commercial use |
| Joining, loudness, export | ffmpeg in Claude's container | |

### Checked from Claude's container on 2026-12-27 (network hosts were added that day)

| Tool | Result |
|---|---|
| `edge-tts` (pip) | Lists `ar-TN-HediNeural` (male) and `ar-TN-ReemNeural` (female). No key. Unofficial use of Microsoft Edge's read-aloud service: may stop working, commercial terms unclear. Speech test worked 2026-12-27 with `--proxy "$HTTPS_PROXY"`; accent not yet judged by the owner |
| image.pollinations.ai | Reachable, no key, lists only the `sana` model. Tested 2026-12-27: poor match to the master style (near-photo or flat 3D, cold background), 576x1024, watermark, 1 image per 45 s. Not good enough for production |
| huggingface.co | Reachable. Video Spaces run on `<owner>-<space>.hf.space`; each needs its host allowed. `wan-ai-wan-2-2-5b.hf.space` returned 404. Candidate: `zerogpu-aoti/wan2-2-fp8da-aoti-faster`. A free account token gives about 5 GPU minutes a day |
| labs.google (Flow) | Host allowed, but Flow needs the owner's Google sign-in: Claude cannot operate it |
| Lip-sync | No free route verified |

vidIQ generation below costs credits: not used unless the owner asks.

## Usable directly by Claude

| Tool | Used for | Limits |
|---|---|---|
| vidIQ images | Sheets and stills, up to 10 reference images | 12-28 per image. Nano Banana Pro (28) is listed as best for likeness and reference edits |
| vidIQ video | Image-to-video, reference-to-video, text-to-video | MiniMax H3 is default and cheapest listed: 48 for 8 s, 9 references. Seedance 2: 240, listed for subject consistency. Veo 3.1 Fast: 136 |
| vidIQ look `animated-3d` | Closest built-in look to the master | Generic. The master image still leads |
| vidIQ voice | Synthetic speech, voice changer | 4 Arabic voices: 3 standard, 1 Egyptian. **None Tunisian.** Speech up to 28 per 1,000 characters; changer 1 per 3 s |
| vidIQ lip-sync | Existing clip plus audio | 10 per second, max 60 s, one clear face |
| vidIQ motion control | Owner films a movement, the character copies it | 12 per second at 720p |
| vidIQ music, effects, compose, upscale | Finishing | Music 25-40; compose 1 per 4 s |
| vidIQ research | Outliers, trends, Reels/TikTok | |
| Metricool | Scheduling, analytics | |
| ffmpeg, Python, Pillow | Cutting, joining, loudness, export, contact sheets | No GPU here |

## Operated by the owner; Claude prepares the inputs

| Tool | Used for | Notes |
|---|---|---|
| Google Flow / Veo | Stills and clips | Google lists Tunisia as supported, 18+. Check current credits in the app |
| Gemini / AI Studio | Images, speech tests | Speech accent can be steered by prompt; Tunisian quality unproven, so test |
| CapCut | Edit, captions, effects | Main editor. Check Arabic captions by hand |
| Azure Speech or a reseller | ar-TN voices Hedi and Reem | The Tunisian synthetic option to test first |
| Wan 2.2 | Open-source image-to-video | Needs a GPU: about 8-12 GB for the 5B model, about 24 GB for larger ones. Cannot run in Claude's container |
| Higgsfield | Image and video | Connector added to the account but sign-in not completed |

## Not available on the audit date

Speech recognition in the container (use vidIQ `transcribe_media`), any GPU, Gemini or ElevenLabs keys,
and the Canva and Figma connectors, which the network refused.
