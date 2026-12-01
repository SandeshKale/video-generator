# Reel: "Mahabharata ki ginti" — how many fought at Kurukshetra? (60 s, Hindi voice-over, nerdlogic.co)
Status: SCRIPT + STYLE + MOCKUP for approval. Facts: `research/sources.md`.

## Why this reel
Creator asked (1 Dec 2026) for a 60 s Mahabharata reel using **option 2** (photoreal stills generated on the CPU, moved with real depth parallax; Blender for objects). Account history: epic tie-ins (Ramayana, Ram Setu, Jatayu, Vishwaroop/Kurukshetra) are the strongest topics; the strongest formula is epic claim → real thing/number → honest limit → twist.

## Story (storytelling gate)
- **Protagonist:** a number — how many fought at Kurukshetra. **Mechanism (showable):** the epic's own army maths: patti (1 chariot, 1 elephant, 3 horses, 5 foot) ×3 seven times ×10 = one akshauhini; 18 of them = ~39 lakh.
- **Reversal:** after the war the same epic (Stri Parva 26) gives 1.66 billion dead — more than 400× the army. **Honest ending:** the numbers are an epic's scale, not a census; plus the 18-pattern. Question CTA.
- **One-sentence test:** The Mahabharata counts its army precisely, BUT its own death toll is 400 times bigger, THEREFORE its numbers are poetry of scale, not a census. ✔
- **Open loops:** "kitne yoddha?" (0 s) → number by ~22 s → "ek aur sankhya" (~28 s) → paid off at ~33 s → meaning + 18-pattern → question.

## Narration (Devanagari, 15 lines, 177 words) — numbers spelled for TTS
1. महाभारत के युद्ध में कितने योद्धा लड़े थे? महाभारत ख़ुद इसका हिसाब देता है।
2. आदि पर्व में सेना की एक इकाई है — अक्षौहिणी।
3. एक रथ, एक हाथी, तीन घोड़े और पाँच पैदल सैनिक — इसे पत्ति कहते हैं।
4. फिर हर बार तीन गुना, सात बार। और आख़िर में दस गुना।
5. यानी एक अक्षौहिणी में इक्कीस हज़ार आठ सौ सत्तर रथ, उतने ही हाथी, पैंसठ हज़ार से ज़्यादा घोड़े, और एक लाख से ज़्यादा पैदल सैनिक।
6. कुरुक्षेत्र में ऐसी अठारह अक्षौहिणी सेना जमा हुई थी।
7. जोड़िए, तो क़रीब उनतालीस लाख योद्धा।
8. लेकिन युद्ध के बाद, स्त्री पर्व में, युधिष्ठिर एक और संख्या बताते हैं।
9. एक अरब, छियासठ करोड़ लोग मारे गए।
10. ये पूरी सेना से चार सौ गुना से भी ज़्यादा है।
11. यानी एक ही ग्रंथ में, दो संख्याएँ, जो आपस में मेल नहीं खातीं।
12. इसका मतलब ये नहीं कि कहानी झूठी है।
13. महाभारत गिनती की किताब नहीं, महाकाव्य है। यहाँ संख्याएँ युद्ध का पैमाना दिखाती हैं।
14. और अठारह का खेल देखिए — अठारह दिन, अठारह अक्षौहिणी, अठारह पर्व।
15. आपके हिसाब से, असली संख्या क्या रही होगी? कमेंट में लिखिए।

## Style (Lemo-Opuscar record)
- **Slug: `data-physical`** (real statistics built as countable objects) adapted to **option 2**: the countable objects are photoreal (CPU-generated) and every plate moves with real depth parallax. Runner-up: `dark-documentary`.
- **Invariants kept:** one unit = one visible object (the patti is shown as its 10 actual pieces); the multiplication is shown as copies, never only as a number; every number on screen is said in the voice.
- **Adapted:** vertical 1080×1920 @ 30 fps; Blender renders all motion (depth-displaced photo plates + camera moves + the multiplying unit grid), page only adds plain 40 px captions and the end card (standing rules).
- **Look (own identity):** dawn dust over a plain — sand-gold haze `#D9B26A`, bronze `#B8732E`, ash-blue shadow `#2B3440`, conch-white `#F1EADA`, one blood-vermilion accent `#C8352A` for the death-toll beat; Yatra One (display, Devanagari) + Inter + IBM Plex Mono.
- **Honesty labels:** "AI IMAGE · ILLUSTRATION" on every generated plate; "OUR SUM · MINIMUM" on 39 lakh; source tag (Adi Parva 2 / Stri Parva 26) under each number.

## Asset families (≥5)
CPU photoreal stills (RealVisXL) + depth parallax in Blender · Blender procedural unit grid (instanced chariot/elephant/horse/soldier tokens) · kinetic Devanagari type and counters · public-domain/archival manuscript texture (if reachable; else generated parchment, labelled) · data objects (×3 ladder, 400× bar) · audio (OmniVoice clone, score, SFX).

## MOCKUP (1 Dec 2026) — `mockup/mockup-sheet.jpg`, `blender/film.py --mock`
Three scenes rendered for real in Blender (Cycles, emission, 1080×1920, 6 samples): **2.0–2.4 s per frame** → a 60 s film at 30 fps (1,800 frames) ≈ 70 min on this box.
- **Hook:** CPU-generated dawn army plate, depth-displaced and pushed in by the camera (real parallax), headline "कितने योद्धा?".
- **Patti:** the patti built as its actual pieces: 1 elephant + 1 chariot (back row), 3 horses (middle), 5 foot soldiers (front), cut-out cards standing at real depths on a sand floor, camera trucks so the rows separate. The full build multiplies this unit ×3 seven times (instanced grid) and ×10.
- **Death toll:** a dusk aftermath plate, a 39-lakh block and a 421×-taller vermilion column drawn to scale (the camera cranes up it).
- Stills: RealVisXL V5 Lightning on CPU, ~75 s each; cut-outs via rembg isnet-general-use; depth via Depth-Anything-V2-Small (Apache-2.0). Font: Yatra One (OFL, devanagari + latin merged).
- **Known flaws to fix in the build:** the hook push goes too far (depth smear at the bottom edge); the soldier row clips the right edge; the 39-lakh block leaves frame during the crane; the chariot reads as a four-wheeled cart (re-generate as a two-wheeled ratha); the horse saddle is modern; grade, grain and vignette not added yet.
