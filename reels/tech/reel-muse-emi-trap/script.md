# EMI का जाल (Muse) · target 39 s · 1080x1920 30 fps

**Provenance:** the Qwen 4 Max package (https://chat.qwen.ai/c/49e421b3-54d9-41a3-979d-c57f35f78804) could not be read from the build sandbox (host not reachable). Scripts, storyboard, avatar direction,
cover and risks here are Claude's, built only from the creator's summary (corrected claims) plus web-search summaries. Compare with the Qwen version before posting.
The storyboard is `script.json` (layout S = split at y 900, F = full presenter, G = full graphic with captions off).

## Script in 4 avatar chunks
### Chunk 1 → grok_avatar_01.mp4
Mood: curious, slightly teasing, one eyebrow raise on the price

- `a` [S · hook] सिर्फ़ सत्ताईस सौ पचास रुपये महीना? सस्ता लगता है ना?
- `b` [F · chip] रुकिए। इसे बारह से गुणा कीजिए।
### Chunk 2 → grok_avatar_02.mp4
Mood: serious and plain while the numbers add up; no smile

- `c` [G · calc] बारह महीने में आप देते हैं तैंतीस हज़ार रुपये।
- `d` [S · calc] फोन तीस हज़ार का हो, तो करीब तीन हज़ार रुपये ज़्यादा।
### Chunk 3 → grok_avatar_03.mp4
Mood: serious on RBI, then helpful with a faint smile

- `e` [S · stat] आर बी आई ने दो हज़ार तेरह में बैंकों से कहा था, ज़ीरो परसेंट ब्याज जैसी कोई चीज़ नहीं।
- `f` [S · ask] ख़रीदने से पहले म्यूज़ से पूछिए।
- `g` [G · demo] कुल रक़म और ब्याज, दोनों साफ़ लिखवाइए।
### Chunk 4 → grok_avatar_04.mp4
Mood: calm advice; composed, faint smile only on the closing line

- `h` [S · list] प्रोसेसिंग फ़ीस और ब्याज पर जी एस टी भी जोड़िए।
- `i` [F · chip] महीने की किस्त नहीं, कुल दाम देखिए।
- `j` [S · cta] लाइक, शेयर और सब्सक्राइब करें, नर्ड लॉजिक डॉट सी ओ को।

## Sound
OmniVoice Hindi (Indian voice, the reel sessions' `h1_ref`), voice at 0.00 s, soft synth bed ducked under the voice, whoosh on each cut, master -14 LUFS.

## Cover
`cover.png` (`cover_build.py`): the creator's exact photo, teal ground, "₹2,750 सिर्फ़?".

## Facts
- F1: Rs 2,750 x 12 = Rs 33,000. [CALC]
- F2 (ESTIMATE): Example: Rs 30,000 borrowed for 12 months at about 18% a year (reducing balance) gives an EMI of about Rs 2,750; interest about Rs 3,000. [CALC, BRIEF]
- F3: GST on the interest part is charged on top. [BRIEF]
- F4: RBI circular, September 2013: the concept of zero percent interest is non-existent (said about bank EMI schemes). [RBI]
- F5: Muse is available in India inside WhatsApp, for users 18 and over. [MUSE]

## Owed before posting
- Real screen recording → `inputs/demo/muse-emi.mp4` (WhatsApp पर Muse से EMI का हिसाब पूछने की असली recording). Until then the shot shows a labelled DEMO SLOT.
- 4 avatar clips → `inputs/grok/grok_avatar_01..04.mp4` (prompts and audio in `inputs/grok_audio/`), then `python3 tools/avatar-explainer/make.py <this folder>`.

## Risks
- Facts are from a summary and search results, not opened primary pages (PIB, RBI, Apple).
- Voice and mix have not been listened to; numbers and English words in Hindi need one human listen.
- Muse in India is reported as 18+ and inside WhatsApp; Meta could change either. The demo must be a real recording.
- Money talk: state "example", not advice; real EMI terms differ by lender and card.
