---
name: wedding-invitation-video
description: Make an end-to-end vertical (9:16) wedding or family-event invitation video from photos/AI or real clips, a music track and the family's exact wording, with premium Devanagari (Marathi/Hindi) text overlays. Use for wedding, sakharpuda/engagement, haldi, reception or similar invitations.
---

# Wedding invitation video, end to end

Output: one 1080x1920, 30 fps, H.264 + AAC stereo file, about 55-65 s, one idea per scene.

## 0. Rules that are never broken

1. **Wording is copied, never typed from memory.** Put the family's text in `brief-text.json` (one list per scene) and have the
   build compare every rendered page against it. Do not translate, "correct" or transliterate. If a printed card exists, compare
   spellings with it and report each difference to the family.
2. **Faces and bodies are not altered** in the edit: no regeneration, beautifying, warping or motion interpolation. Allowed:
   trim, speed, slow zoom, sharpen, colour grade, overlays.
3. **Nothing covers a face or hands.**
4. **Family exclusions are hard gates** (for example, "no antarpat / cloth partition in the phere"). Check frame by frame and add
   an automated word check on docs and specs.
5. **Privacy before any upload** (section 9). Names, villages, venue, date and faces are personal data.
6. Say what was not checked. "Nobody listened to the mix" is a valid line in a report.

## 1. Intake

Ask once, for:
- Exact text: invocation, deities, verse, couple with parents and villages, muhurat, each pre-event with date/time, venue with pin
  code, closing line.
- Printed card (PDF/photo) as a spelling reference.
- Approved reference stills: each person, and the outfit for **each event**.
- Music file, and whether it is licensed for the intended use.
- Exclusions, language, running time.

## 2. Scene plan

Typical order (keep events in date order):

| # | Scene | Picture |
|---|---|---|
| 1 | Invocation | deity |
| 2 | Family deities | temple doors |
| 3 | Verse / request | couple |
| 4-5 | Groom, bride (with parents) | entry walks |
| 6 | Muhurat | empty ornate arch |
| 7-8 | Pre-events | engagement ring exchange, haldi |
| 9 | Ceremony line | phere / ritual |
| 10 | Venue | venue exterior |
| 11 | Closing | couple, garlands |

Every event with its own date deserves its **own clip**.

## 3. Clips (AI-generated or filmed)

One clip per scene, about 6 s, vertical, at least 720x1280. Prompt template:

```text
Vertical 9:16, 6 seconds, photorealistic. Use the attached approved photos for exact faces and body proportions.
<EVENT>: <action>, <outfits>, <setting>, slow push-in.
Faces in the upper half; keep the bottom quarter free of faces and hands.
Feet grounded with contact shadows, five fingers, petals fall downward.
No text, letters, logos or watermarks.
```

## 4. Clip quality gate (before any editing)

- `ffprobe` every file; make a contact sheet of 12 frames per clip.
- Look at **native-resolution crops of hands and faces** across the whole clip. Push-ins often break late.
- Check costume continuity against the approved stills, and every family exclusion.
- Look in the corners for generator watermarks.
- If the repo has it, gate with `scripts/semantic_clip_qc.py`; only PASS clips enter the edit:

```bash
python3 scripts/semantic_clip_qc.py clip.mp4 --window clip.mp4=0-3.4 --out qa/semantic-qc --review review.json
```

A clip that is clean only at the start can still be used: take the clean window and slow it to fill the scene
(`setpts=(PTS-STARTPTS)/SPEED,framerate=fps=30`; keep SPEED at about 0.7 or higher). Otherwise ask for a re-roll with an exact prompt.

## 5. Text pages

Render HTML/SVG with headless Chromium to **transparent PNGs**, one plate and one text layer per page, so they can animate separately.

- Vendor fonts and load every face before the screenshot. A display face such as Yatra One, Rozha or Tiro Devanagari, plus Mukta
  for small lines.
- **Do not set `lang="mr"`** on the page. It selected a Marathi language system that broke conjuncts in Yatra One (श्री, प्रसन्न).
- Some display faces draw date digits as Western numerals. Check every date; use Yatra One or Mukta for digit lines.
- Safe zone: x 150-918, y 140-1536.
- Over people, use a compact card low in the frame; over empty sets, place it in the open space. Re-check hands at every point in
  the push-in, not just the first frame.
- **Leave headroom under any ornament on the card's top edge.** A medallion can hide matras and anusvara; code checks will not
  see it.
- Reading time: at least 0.5 s + 1/3 s per word, fully visible. Split long content into two pages. The page must clear before the
  dissolve, so two pages never overprint.
- **Proofread every page at 1:1 from the rendered video**, again after any font, padding or layout change.

Card look that worked: deep maroon brocade, gold-foil double border, filigree corners, soft glow behind, gold headings, ivory body.

## 6. Music

1. Look before cutting: spectrogram plus speech recognition on the whole track, to find spoken intros, applause and announcements.
2. Pick an excerpt that opens quietly, builds, and ends on a quiet passage.
3. Beat-grid it and put scene changes on every N beats (about 10-13 beats per scene):

```python
oenv = librosa.onset.onset_strength(y=y, sr=sr)
_, beats = librosa.beat.beat_track(onset_envelope=oenv, sr=sr)
bt = librosa.frames_to_time(beats, sr=sr)
i0 = int(np.argmax(bt >= start_at))
ibi = float(np.median(np.diff(bt[i0:i0 + total_beats])))   # steady grid; live playing wobbles
boundary = [sum(NB[:k]) * ibi for k in range(len(NB))]
```

4. Fade in 1.2 s, fade out 3.2 s, then **two-pass** `loudnorm=I=-14:TP=-1.5:LRA=9`, 48 kHz stereo.

## 7. Render

Composite in Python (numpy/Pillow) with ffmpeg pipes. Everything above the footage is a pure function of time.

- Footage: one bicubic resample to 1080x1920 with a slow zoom 1.00 to 1.03, alternating direction; mild unsharp; warm grade;
  vignette; fine grain.
- Scene change: 0.5 s dissolve with a slight warm lift. Fade the whole video in and out.
- Card in: 0.42 s ease-out rise; text wipes top to bottom over 0.55 s; one shimmer sweep clipped to the letters. Card out: 0.22 s.
- Petals: two depth tiers with gravity, sway and tumbling; large soft ones stay in the side margins when people are in frame.
- Garland (toran), only where the top of frame is free: drops in and settles as a damped pendulum.
- Render 4 time ranges in parallel to CRF 18 segments, concat without re-encoding, then encode once:

```bash
ffmpeg -i video-noaudio.mp4 -i final-audio.wav -map 0:v:0 -map 1:a:0 -vf hqdn3d=3:2:6:4.5 \
  -c:v libx264 -preset medium -crf 23 -pix_fmt yuv420p -r 30 -g 60 \
  -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart invitation-final.mp4
```

Delete segments and intermediates as you go; they are large.

## 8. QA on the finished file

| Check | How |
|---|---|
| Format | `ffprobe` duration, size, fps, codecs; `sha256sum`; `ffmpeg -v error -i f.mp4 -f null -` |
| Every scene | contact sheets; confirm the sheet really includes the **last** scene |
| Wording | page-by-page crops at 1:1, against `brief-text.json` |
| Exclusions | many frames across the sensitive scene, not one |
| Motion | frame-to-frame difference: no frozen stretches; big jumps only at dissolves |
| Audio | `ebur128` loudness and true peak, `silencedetect`, clipped samples, listening tool if available, then a human |
| Overlays | safe zone, transparency, no collisions |

Fix and re-render; do not ship a defect as a caveat unless an asset is truly missing.

## 9. Delivery and privacy

1. **Check repository visibility before the first commit** that holds any wording, stills or video:
   `gh api repos/OWNER/REPO --jq .private`. A public repo publishes the family's details, and history is hard to erase.
2. Use a private repo for wording, pages and renders. Never commit phone numbers or the printed card.
3. Size limits met in practice: chat file 30 MiB; a Drive connector upload about 7 MB; GitHub warns above 50 MB and refuses
   above 100 MB.
4. A share copy under 30 MiB for a one-minute video (two-pass):

```bash
ffmpeg -y -i invitation-final.mp4 -c:v libx264 -b:v 3850k -maxrate 7000k -bufsize 9000k -pass 1 -an -f null /dev/null
ffmpeg -y -i invitation-final.mp4 -c:v libx264 -b:v 3850k -maxrate 7000k -bufsize 9000k -pass 2 \
  -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart invitation-share.mp4
```

5. Families send the **video file** to guests; a repository link is not an invitation.

## 10. Report

Give: file and location, sha256, size, duration, format; scene-to-clip map; music excerpt and treatment; a pass/fail table with
evidence; then open items plainly: licence of the music, watermarks, low-resolution sources, spelling differences from the card,
that the family must confirm likeness (for AI clips), and anything nobody has listened to or checked.
