# Production workflow, v1 (DRAFT until approved)

**Approval gates (owner, 2026-12-27):** only GATE A, the script, waits for the owner. Gates B to F
are now self-checks: apply the bible's style score and the checklist below, fix problems, continue.
Publishing and spending always need the owner's explicit yes.

**Voice before video.** The approved voice sets each shot's length and the lip movements. Animating
first means paying for clips twice.

| # | Stage | Tool | Input | Output, and what it feeds |
|---|---|---|---|---|
| 1 | Idea | vidIQ outliers, Reels/TikTok search, trends | Niche, goal | 3 concepts → owner picks |
| 2 | Script | `tunisian-derja-voiceover` | Concept, owner's dialect and tone | Script → voice, storyboard |
| | **GATE A** | Owner | | Idea and script approved |
| 3 | Characters | `character-consistency` | Script | Character bible |
| 4 | Character sheets | Image tool with references | Bible, clean master crop | Front, 3/4, side, expressions → all stills |
| | **GATE B** | Owner | | Characters approved and locked |
| 5 | Voice | See "Voice routes" | Approved script | One audio file per line → timing, lip-sync |
| | **GATE C** | Owner's ear | | Pronunciation and acting approved |
| 6 | Storyboard and shot list | Claude | Script, real audio durations | `03_storyboard/SHOTLIST.md` |
| 7 | Scene stills | Image tool | Style block, sheet, shot list | One still per shot, checked with the bible's score |
| | **GATE D** | Owner | | All stills approved together as a sequence |
| 8 | Animation | Image-to-video tool | Approved still, motion prompt | 4-8 s clips |
| 9 | Lip-sync | See TOOLS.md | Clip with one clear front-facing speaker, line audio | Speaking clips |
| | **GATE E** | Owner | | Clips approved |
| 10 | Music and effects | vidIQ music and SFX, or CapCut | Shot list | Music, effects |
| 11 | Edit | CapCut, or ffmpeg / vidIQ compose | Clips, voice, music | Rough cut, then final cut |
| 12 | Quality control | Checklist below | Final cut | Fix list or pass |
| | **GATE F** | Owner | | Final approved |
| 13 | Export | ffmpeg or CapCut | Master | Platform files |
| 14 | Publish | Metricool or vidIQ | Files, captions | Draft first; publish only on the owner's yes |

Test one shot from stage 7 to 9 before producing the rest (a self-check, no approval wait).

## Voice routes, best Tunisian accent first

1. **Human performance.** The owner or a consenting Tunisian speaker records it. Real accent.
2. **Human performance, voice changed.** Record it, then use a voice changer that keeps words and
   timing (vidIQ `change_voice`). Suits several characters played by one person. Test how much accent survives.
3. **Tunisian synthetic voice.** Hedi or Reem (ar-TN). Tunisian by design, flatter acting.
4. **General Arabic voice.** Last resort: standard or Egyptian accent leaks through.

## Shot design

- Hook in the first 2 seconds. New picture every 2-4 seconds unless a held look is the joke.
- Speaking close-ups: one face, front or 3/4, mouth unobstructed. Put other lines over a listener's
  reaction or an over-the-shoulder shot: natural film grammar and no lip-sync needed.
- Chain clips by using the last frame of one as the first frame of the next only for continuous action.

## Quality control

- Identity, clothes and accessories identical in every shot. Light direction consistent.
- No morphing hands, teeth or background. No garbled text.
- Every Derja line correct by ear. Lip-sync within about 2 frames. Subtitles match the spoken words.
- Voice clear over music on a phone speaker. No clipping.
- Captions outside the app-button area. Watched once with sound and once without.
- Realistic AI content is labelled where the platform requires it; music rights are clear.

## Export

Master: 1080x1920, H.264, 30 fps (or the source's constant rate), 12-16 Mbps, AAC 48 kHz, faststart.

| Platform | Shape | Loudness target |
|---|---|---|
| TikTok | 9:16 | -12 LUFS |
| Instagram and Facebook Reels, YouTube Shorts | 9:16 | -14 LUFS |
| YouTube standard | 16:9: plan it at storyboard, do not crop | -14 LUFS |

```
ffmpeg -i master.mov -vf "scale=1080:1920:flags=lanczos,fps=30" -c:v libx264 -preset slow -crf 17 \
  -pix_fmt yuv420p -af "loudnorm=I=-14:TP=-1:LRA=11" -ar 48000 -c:a aac -b:a 256k \
  -movflags +faststart out.mp4
```
