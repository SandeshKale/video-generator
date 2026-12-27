# बिजली बिल (Muse on WhatsApp) · target 38 s · 1080x1920 30 fps

**Provenance:** the Qwen 4 Max package (https://chat.qwen.ai/c/49e421b3-54d9-41a3-979d-c57f35f78804) could not be read from the build sandbox (host not reachable). Scripts, storyboard, avatar direction,
cover and risks here are Claude's, built only from the creator's summary (corrected claims) plus web-search summaries. Compare with the Qwen version before posting.
The storyboard is `script.json` (layout S = split at y 900, F = full presenter, G = full graphic with captions off).

## Script in 4 avatar chunks
### Chunk 1 → grok_avatar_01.mp4
Mood: concerned but friendly, a small eyebrow raise on the bill; no big smile

- `a` [S · hook] बिजली का बिल देखकर झटका लगता है?
- `b` [F · chip] तो पहले अपने AC का रिमोट उठाइए।
### Chunk 2 → grok_avatar_02.mp4
Mood: calm, explaining; one nod on "छह प्रतिशत"

- `c` [G · thermo] एसी को अठारह से चौबीस डिग्री पर कीजिए, और साथ में पंखा।
- `d` [S · stat] बी ई ई के मुताबिक़ हर एक डिग्री पर एसी की बिजली करीब छह प्रतिशत बचती है।
### Chunk 3 → grok_avatar_03.mp4
Mood: helpful, relaxed; faint smile when suggesting Muse

- `e` [S · calc] हमारा अनुमान, एसी की करीब तीस प्रतिशत बिजली बच सकती है।
- `f` [S · ask] अब व्हाट्सऐप पर म्यूज़ से अपने बिल का हिसाब पूछिए।
- `g` [G · demo] बिल की फ़ोटो भेजिए और सवाल लिखिए।
### Chunk 4 → grok_avatar_04.mp4
Mood: honest tone on the estimate, warmer faint smile on the closing line

- `h` [S · list] जवाब को अपने बिल की यूनिट से ज़रूर मिलाइए।
- `i` [F · chip] AI का हिसाब अंदाज़ा है, गारंटी नहीं।
- `j` [S · cta] लाइक, शेयर और सब्सक्राइब करें, नर्ड लॉजिक डॉट सी ओ को।

## Sound
OmniVoice Hindi (Indian voice, the reel sessions' `h1_ref`), voice at 0.00 s, soft synth bed ducked under the voice, whoosh on each cut, master -14 LUFS.

## Cover
`cover.png` (`cover_build.py`): the creator's exact photo, teal ground, "बिजली बिल कम कैसे?".

## Facts
- F1: Each 1°C higher AC setting saves about 6% of the AC electricity (BEE). [BEE]
- F2 (ESTIMATE): Raising 18°C to 24°C and using a fan: about 30% less AC electricity. Estimate. [BRIEF]
- F3 (ESTIMATE): For a home running AC daily this can be about Rs 500-600 a month. Estimate; depends on unit, hours and tariff. [BRIEF]
- F4: Muse is available in India inside WhatsApp, for users 18 and over. [MUSE]

## Owed before posting
- Real screen recording → `inputs/demo/muse-bill.mp4` (WhatsApp पर Muse से बिल पूछने की असली recording). Until then the shot shows a labelled DEMO SLOT.
- 4 avatar clips → `inputs/grok/grok_avatar_01..04.mp4` (prompts and audio in `inputs/grok_audio/`), then `python3 tools/avatar-explainer/make.py <this folder>`.

## Risks
- Facts are from a summary and search results, not opened primary pages (PIB, RBI, Apple).
- Voice and mix have not been listened to; numbers and English words in Hindi need one human listen.
- Muse in India is reported as 18+ and inside WhatsApp; Meta could change either. The demo must be a real recording.
- Savings are estimates; do not let an edit drop the word अनुमान.
