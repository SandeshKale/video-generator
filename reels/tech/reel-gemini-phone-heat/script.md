# फोन गरम (Gemini) · target 38 s · 1080x1920 30 fps

**Provenance:** the Qwen 4 Max package (https://chat.qwen.ai/c/49e421b3-54d9-41a3-979d-c57f35f78804) could not be read from the build sandbox (host not reachable). Scripts, storyboard, avatar direction,
cover and risks here are Claude's, built only from the creator's summary (corrected claims) plus web-search summaries. Compare with the Qwen version before posting.
The storyboard is `script.json` (layout S = split at y 900, F = full presenter, G = full graphic with captions off).

## Script in 4 avatar chunks
### Chunk 1 → grok_avatar_01.mp4
Mood: concerned, relatable; no smile

- `a` [S · hook] फोन तवे जैसा गरम हो रहा है?
- `b` [F · chip] ज़रूरी नहीं कि फोन ख़राब हो।
### Chunk 2 → grok_avatar_02.mp4
Mood: calm explainer, small head tilt on "अक्सर"

- `c` [S · stat] अक्सर वजह कोई ऐप होती है, जो पीछे चलती रहती है।
- `d` [S · list] Settings में Battery खोलिए, देखिए कौन सबसे ज़्यादा खा रहा है।
### Chunk 3 → grok_avatar_03.mp4
Mood: helpful and relaxed; faint smile when suggesting Gemini

- `e` [S · ask] समझ न आए तो जेमिनी से पूछिए।
- `f` [G · demo] बैटरी वाली स्क्रीन का स्क्रीनशॉट भी भेज सकते हैं।
- `g` [F · chip] भारी ऐप को बंद या अपडेट कीजिए।
### Chunk 4 → grok_avatar_04.mp4
Mood: serious, steady on the warning signs; faint smile only on the closing line

- `h` [S · list] अभी के लिए चार्जिंग हटाइए, कवर उतारिए, धूप से दूर रखिए।
- `i` [G · list] बैटरी फूली हो, धुआँ या जलने की बू हो, तो फ़ौरन सर्विस सेंटर।
- `j` [S · cta] लाइक, शेयर और सब्सक्राइब करें, नर्ड लॉजिक डॉट सी ओ को।

## Sound
OmniVoice Hindi (Indian voice, the reel sessions' `h1_ref`), voice at 0.00 s, soft synth bed ducked under the voice, whoosh on each cut, master -14 LUFS.

## Cover
`cover.png` (`cover_build.py`): the creator's exact photo, teal ground, "फोन गरम? वजह यहाँ".

## Facts
- F1: Phone heating is often caused by an app working hard. [BRIEF]
- F2: Basic safety: stop charging, remove the cover, move out of sun and heat. [APPLE, BRIEF]
- F3: Swelling, smoke or a burning smell: stop using it and go to a service centre. [APPLE, BRIEF]

## Owed before posting
- Real screen recording → `inputs/demo/gemini-heat.mp4` (Gemini से पूछने की असली screen recording). Until then the shot shows a labelled DEMO SLOT.
- 4 avatar clips → `inputs/grok/grok_avatar_01..04.mp4` (prompts and audio in `inputs/grok_audio/`), then `python3 tools/avatar-explainer/make.py <this folder>`.

## Risks
- Facts are from a summary and search results, not opened primary pages (PIB, RBI, Apple).
- Voice and mix have not been listened to; numbers and English words in Hindi need one human listen.
- Gemini screenshot upload and Android menu names differ by phone; check on the recording device.
- Money talk: state "example", not advice; real EMI terms differ by lender and card.
