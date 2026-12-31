# Licence-clean sourcing plan — visuals and audio (no restricted stock)

Rule: nothing is used unless its licence is recorded here before the build. **Build record (31 Dec 2026):** used = NASA Blue Marble + Black Marble from the repo (public domain, NASA credited, no logos); Hind, Khand, Inter, IBM Plex fonts from `assets/fonts` (OFL); our own sun calculation; our own Blender models (lighthouse, rock, sea, clouds, arcs). Audio = earshot SFX bank renders (MIT, code-made) + a code-made score (ours) + the cloned voice. Nothing was downloaded: `api.openverse.org`, `gibs.earthdata.nasa.gov` and other hosts were unreachable, so there are no Openverse files and no credits file is needed.

## Visuals
| Item | Source | Licence | Status | Fallback |
|---|---|---|---|---|
| Night globe, India city lights | `assets/space/earth/black-marble-2012-8192.jpg` (NASA Black Marble) | NASA imagery, public domain; acknowledge NASA, never show NASA logos, no endorsement | **in repo** | none needed |
| Globe day side, clouds | `blue-marble-topo-bathy-5400.jpg`, `clouds-combined-2048.jpg`, `ocean-mask-2048.png` | NASA, public domain | **in repo** (Blue Marble is ~7.4 km/px) | none needed |
| Great Nicobar island close-up (30 m) | NASA GIBS WMS, layers `HLS_S30_Nadir_BRDF_Adjusted_Reflectance` or `BlueMarble_ShadedRelief_Bathymetry`, bbox about 93.6–94.1 E, 6.7–7.3 N, width ≤ 2048 (larger returns a blank tile) | NASA public domain | **blocked here**: `gibs.earthdata.nasa.gov` refused by the proxy (open item U3). Needs the host allowed for the build session. | island drawn as a **labelled schematic** (from the Blue Marble coastline) |
| Terrain relief | image-brightness relief labelled ILLUSTRATIVE (as in Ram Setu v2) | derived from the above | planned | flat plate |
| Sun position, terminator, day-length arcs, gap chart | our own `research/sun_calc.py` (PyEphem, MIT-style open code) | ours | **done (numbers)**; the Blender data layer is to be built | none needed |
| Lighthouse | procedural Blender model from the Wikipedia description (35 m, cast iron, red-white bands), labelled "चित्रण · असली मीनार नहीं" | ours | planned | optional AI clip |
| Dawn sky/sea lighting | Poly Haven CC0 HDRIs already in `assets/hdri/` (`aarfontein_dawn_2.hdr`, `aarfontein_sunrise.hdr`) | CC0 | **in repo** | none needed |
| Dust overlay | `assets/animations/video-overlay/dust-particles.webm` | per `assets/ATTRIBUTION.md` (Pixabay content licence) | **in repo** | skip |
| Fonts | Khand 700, Hind 500, DM Mono (`assets/fonts/`) | OFL | **in repo** | — |
| Brand | `assets/brand/nerdlogic-profile.jpg` (atom logo); never a personal photo | ours | **in repo** | — |
| Real Indira Point photos | Wikimedia Commons (licence per file) | CC BY / CC BY-SA possible; host was rate-limited (HTTP 429) in earlier sessions | **not fetched**, optional (optional, not planned); if used: credit on screen, unmodified, in a lit plane with moving elements | not used |
| AI dawn/lighthouse clips | creator-generated (prompts in `clip-prompts.md`) | the creator's generation terms; label as AI | **not owed (optional upgrade only)** | Blender-only (the default) |
Not used: any Getty/Shutterstock/Pexels-restricted stock, any film frame, any news photo, any NASA logo, any map with a licence we have not recorded.

## Audio (all code-made or CC0; no copyrighted music)
- **Voice:** OmniVoice clone, speed ≤ 1.0, 9 takes (`script.md` §3). Gates: Whisper coverage 0.93–1.08, ≤ 3.6 words/s, pronunciation on "इंदिरा पॉइंट", "डोंग", "निकोबार", every number, and "नर्डलॉजिक" (short spoken form, lexicon BR-4 option A; display `nerdlogic.co`); pause injection with room tone (`scripts/pause_inject.py`); the 1.2 s gap before g7's land-sinking line is designed.
- **Score:** code-made (numpy synth, as in earlier reels): pluck pulse from frame 0, bowed/harp "light" voice on gold events, thin pedal for the silence in S7, resolution on the sunrise; ducked under the voice with a 1.2–4.5 kHz carve; no lead melody under speech.
- **SFX:** `earshot` bank (MIT, code-made): airy whoosh, `swell/air` into the dawn, `tick/glass` on the clock, `cymbal/reverse` into sunrise, `wings/flap` for one bird, logo sting. The bank has no sea or surf entries: the sea bed is synthesised (filtered noise with a slow swell).
- **Openverse:** `api.openverse.org` is unreachable from this sandbox (checked 29 Dec) and audio hosts were blocked in earlier reels, so no Openverse file is planned. If the build session can reach it, a CC0 gull/wave recording may be added, with a line in `audio/CREDITS.md`.
- **Mix targets:** −14 LUFS, true peak ≤ −1 dBTP, voice over music+SFX median ≥ 16 dB (bed audible per creator preference; the 19 dB older target is not required), minimum ≥ 13 dB on voiced frames. Earshot critique on the final file: 0 critical, 0 major. **Not heard by a person** unless the creator listens; say so in the delivery message.
