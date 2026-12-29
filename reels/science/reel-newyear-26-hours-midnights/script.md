# "बारह बजने में 26 घंटे" — New Year's midnight takes 26 hours to cross the planet
Slot: **Thu 31 Dec 2026** (New Year's Eve), Hindi voice-over, ~60 s, 1080×1920 @ 30 fps. **Build-only: nothing posted or scheduled.**
Two-sentence line: *New Year does not arrive at once: midnight reaches Kiritimati at +14 h and the last place at −12 h, a 26-hour sweep, and India is 8 h 30 min into it. Because the date exists somewhere for 26 + 24 hours, 1 January lasts 50 hours on Earth.*

## Facts (full ledger and tiers in `research/sources.md`)
26 h = Kiritimati (UTC+14, first) to Baker/Howland Islands (UTC−12, uninhabited). Last **inhabited** midnight = UTC−11 (American Samoa, Niue), +25 h. India (UTC+5:30) = +8 h 30 min; when India says 12, Kiritimati reads 08:30 on 1 Jan. All offsets for 1 Jan 2027 computed from IANA tzdata; the 50 h figure is our derivation (26 + 24). Zone rules can change: line printed on screen.

## Story (But/Therefore)
Hook (0–3 s): voice starts on word 1; frame 0 already shows the toast footage, the headline "12 बजने में 26 घंटे" and a counter racing 0:00 → 26:00. → Open loop: *which place is first, which last, where are we?* → The wave crosses the globe stop by stop (each stop = a pin lighting up on the real night-lights Earth, the hour counter ticking) → India lands at +8:30 (the personal anchor, gold) → **reversal:** the last midnight (+26) falls on islands where nobody lives; the last real celebration is at +25 → "why 26 not 24?" the zone spread +14…−12 → payoff **1 January lasts 50 hours** → comment ask (pick a city) → nerdlogic.co CTA.

## Shot list (picture is a pure function of `t`; voice sets all timings)
| beat | line (Hindi, abridged) | picture | family |
|---|---|---|---|
| g1 | नया साल एक पल में नहीं आता… 26 घंटे | NASA night-lights fly-over (Korea→Nile) + hour counter 0→26 + full 26 h bar | real footage + data object |
| g2 | सबसे पहले किरिटिमाटी | NASA night-lights globe turns to Kiritimati, pin + ripple, flap clock 0:00 | globe (NASA imagery) |
| g3 | +15 मिनट चैथम, +1 घंटा ऑकलैंड/समोआ/टोंगा | globe follows the wave west, trail pins | globe |
| g4 | सिडनी +3, टोक्यो +5 | same | globe |
| g5 | भारत +8:30 (gold) | globe rests on India; card "भारत 00:00 = किरिटिमाटी 08:30" | globe + anchor |
| g6 | लंदन +14, न्यूयॉर्क +19 | globe | globe |
| g7 | आख़िरी बस्ती +25, फिर +26 बेकर/हॉवलैंड: कोई नहीं | hollow pin on empty ocean, bar end hollow | globe |
| g8 | टाइम ज़ोन 26 घंटे, 24 नहीं | NASA night-lights fly-over (USA) + bar with a dashed 24 h bracket and a +2 h red segment | footage + data |
| g9 | 1 जनवरी = 50 घंटे | NASA night-lights fly-over (India) + 26 h red + 24 h ice bar growing = 50 h | footage + data |
| g10 | कमेंट: कौन सा शहर | NASA night-lights fly-over (Nile→India→world) + city chips | footage |
| g11 | CTA | nerdlogic atom-bracket logo, nerdlogic.co, LIKE · SHARE · SUBSCRIBE | brand |

Families used: real NASA VIIRS Black Marble night-lights video (4 windows, public domain, credit NASA, no logo), NASA Black/Blue Marble globe rendered per frame, SVG data objects (hour bar, 50 h bar, split-flap clock), kinetic Devanagari type, tabler-free (none), synth score + SFX, cloned voice = 6.
Look: night-blue ground with a faint meridian grid; coral = the midnight wave, gold = India (home), ice = hours elapsed, hollow lilac = uninhabited; Mukta 800 + Unbounded 900 + Martian Mono; captions plain 40 px.
Audio brief: warm four-on-the-floor pulse from frame 0 that adds a voice per region, a ticking clock under the counter, soft bell on every pin, a held beat before "कोई नहीं", ducked under every word, a celebratory sting at the end card.

## Voice script (B = TTS text)
See `script.json`. OmniVoice cloned from the one liked opening take (`audio/takes/ref.wav`), **speed 0.88 for every group** (never above 1.0): at 1.0 the model reads ≥ 3.8 words/s, above the 3.6 w/s bar. Gates: Whisper coverage 0.93–1.08, ≤ 3.55 w/s, pronunciation terms in `voice/build_voice.py`.

## Honesty
Footage is NASA's Black Marble night-lights fly-over (images.nasa.gov id GSFC_20170412_Lights_m12573_EarthAtNight, public domain): real satellite data, a composite, not live. It is labelled as such on screen and credited to NASA with no NASA logo. The first build used six Mixkit stock clips; all six turned out to be Mixkit RESTRICTED (personal use only on the 720p downloads, checked 26 Dec) and were removed. The globe's day/night shading is approximate (solar geometry, not legal time zones). Derived figures (the 50 h) are labelled "हमारी गणना" on screen.

## Owed / optional upgrade clips
Exact generative prompts for place-specific footage are in `qa/reroll-prompts.md` (not required: the build uses the NASA footage).
