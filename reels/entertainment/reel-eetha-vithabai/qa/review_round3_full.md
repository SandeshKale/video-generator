# Independent review, round 3: reel-eetha-vithabai / reel.mp4 (60 s, 1080x1920, 60 fps)

Method: 48 frames extracted at full size (frame 0, inside every cut, mid-scene, end card, 59.8 s) and read one by one, plus an 8-frame phone-size strip at 360 px, cover.png, onscreen-text.txt, caption.md, voice-gates.md, mix-report.json, per-second frame-difference (motion) and ebur128 on the delivered file. I cannot hear audio: Voice and Mix are scored from the numbers and the transcript gates only.

## Scores
| Axis | Score | Why |
|---|---|---|
| Hook | 7 | Voice and headline from 0.0 s, strong curiosity line, "क्यों?" stamp 2.3 s. But the first 2 s are dark and low-key, the dancers' faces are hidden under cloths (no face to land on), and the headline ticket and the caption say the same words at 0-1.3 s. At 2.6-3.3 s the headline ticket sits across the close-up dancer's eyes. |
| Story | 8 | Clear chain (offer -> film -> cast -> money -> childhood -> sacrifice -> 1962 -> dispute both sides -> court -> question). Attribution chip on every life claim, both sides, no verdict, hypothetical closing question. Slight lurch: the box-office beat (13-16 s) interrupts the character set-up. |
| Motion | 8 | Mean frame diff 3.0-15.7 per second, no dead second. Counter, route dot, snow, wipes, parallax keep it alive. Lowest: Himalaya 29-32 s (~4-5), 38-39 s (~5), end card 53-59 s (3-4.7, ok for an end card). The 8.2-12.7 s cast beat is a blurry near-static backdrop with only chips moving. |
| Voice | 7 | Numbers only: all 11 takes Whisper cov 0.96-1.02, rate 3.15-3.56 w/s (<=3.6 met), similarity 0.94-0.98. Still fast on average (~3.2 w/s vs the 2.7-2.9 repo reference) and unauditioned. ghungroo (about 20 s) and "नर्डलॉजिक डॉट सी ओ" (about 54 s) unconfirmed by ear. Not auditioned. |
| Mix | 8 | -13.8 LUFS integrated, -1.6 dBTP on the delivered file. Voice over music+SFX median 19.2 dB (target >=19, just passes), min 14.1 (>=13). Tail 56-60 s music-only at about -22.7 dB, fine. Not auditioned. |
| Polish | 7 | Consistent handbill system, clean cuts, all Devanagari proofread OK (see below), end card clean. Deductions: cards cover faces (2.6-3.3 s eyes; 6.5 s ईथा ticket cuts the right dancer's face; 26 s house card hides the dancer's head), heavy re-use of the same few clips, the bottom ~24 % of every frame is a flat empty purple scrim (looks vacant at phone size). |
| Realism | 7 | Source is 480x854 AI footage upscaled 2.25x, visibly soft at full size. Contact is good in the checked shots (ghungroo feet on ground with dust, stage dancer on planks, cart on track, chai table). Remaining oddities: oversized tanpura beam in the yatra clip, headless-looking cloth-covered dancers (0.0 s, 27.8 s), one vivid teal horn (16.5-17.8 s). |

## Verdict
Not shippable by the strict rule (every axis >= 8): Hook 7, Voice 7, Polish 7, Realism 7. No hard sensitivity blocker found. Voice must be listened to once by a human before posting regardless.

## Blockers
None under the sensitivity/safety rules. Verified on the delivered file:
- No Maatrubhumi, no Nana Patekar (grep of onscreen-text and caption: 0 hits).
- No performer captioned as Vithabai or Shraddha Kapoor: cast chips (8.3-12.9 s) sit on the studio-camera shot with no person on it.
- Every life claim carries a chip ("कहा जाता है" teal / "फ़िल्म में दिखाया गया है" haldi / "कहानियों में कहा जाता है"). Family (pink) and makers (indigo) tickets are symmetric, banner "दोनों की बात . कोई फ़ैसला नहीं". Court line says release not stopped and final decision pending.
- No legible garbled lettering found in any frame (38 s top-left, blurred grille behind the family ticket, is not legible text).
- End card = nerdlogic atom-bracket logo, nerdlogic.co, LIKE/SHARE/SUBSCRIBE, no personal photo. Held about 56.5-60 s with a pulsing button. (site/profile.jpg is still referenced in index.html line 347 as a ring image; not visible in the delivered frames, but confirm it is not used on any frame.)
- Box office: chip "भारत नेट कलेक्शन . 11 दिन . ₹91.50 करोड़ . स्रोत: Sacnilk, 15 दिसंबर . दिन 11 = 14 दिसंबर", counter lands on ₹91.50 at 14.9 s on "करोड़"; 11 blocks light.
- Safe zones: all overlays inside x150-918, y160-1210; caption pill y1370-1455; nothing below y1536 except decorative snow particles (29-33 s, behind/under the caption, not text).
- Cover: 3 words "ईथा किसकी कहानी?", ईथा fully inside its ticket (ticket x100-980, y920-1500, inside a centred 3:4 crop), no clipping. 5 hashtags exactly (#Eetha #तमाशा #हिंदीसिनेमा #FilmExplained #nerdlogic). Facebook caption 181 chars (<250). Alt text 887 chars.

## Should-fix (ordered by value)
1. Hook, 0-3.3 s: dark first second with hooded/faceless dancers. Brighten frame 0 or start on the close-up face shot already used at 2.6 s; drop the duplicate caption words at 0-1.3 s (headline and caption both read "राज कपूर का ऑफ़र ठुकराया"). At 2.6-3.3 s move/shrink the headline ticket so it does not cover the dancer's eyes.
2. Face-cropping cards: 6.5 s (ईथा ticket edge through the right dancer's cheek/nose), 26 s (house card hides the dancer's head, only mouth visible), 2.6-3.3 s (eyes). Shift cards or offset the clip crop.
3. Repetition: studio gate/camera shot is used at 3.8-7, 8.2-13, 22.5-27 s (each time a blurred, near-static backdrop); yatra/tanpura crowd at 13.3-16, 20.5-22.5 and 40-42 s; lavani cloth dancers at 0-3, 27-29, 44-46, 52-55. The 40-42 s "court" beat has a tanpura devotee under "बॉम्बे हाई कोर्ट", which is unrelated. If any fresh clip exists, swap 8.2-12.7 s (the weakest, mostly blur) and 40-42 s.
4. 11.3-12.9 s: "तमाशा सम्राज्ञी" is a "कहा जाता है" claim (voice says it) but the chip above it still reads "फ़िल्म में". Switch that chip to the teal "कहा जाता है" for the same attribution rule used elsewhere.
5. 37-39 s: the seated women (Pandharpur devotees, clip s02) sit directly under the "दोनों की बात" banner and both side tickets and can read as "the family". Swap for the skirt/ankle shot (34-36 s) or a non-people shot, or accept and rely on the AI tag.
6. Voice pace: average ~3.2 w/s with several takes at 3.4-3.56 w/s. If the director hears it as rushed, regenerate g1/g5/g6/g8/g9 slower; do not time-stretch.

## Nits
- Bottom ~24 % of the frame (y>1460) is a flat dark scrim in every scene; correct for Instagram's UI but empty in a phone-feed strip and on YT Shorts/Facebook.
- 29-33 s Himalaya: about half the frame is empty sky; "1962" tilted stamp touches the "कहा जाता है" chip at 29 s (disclosed, tilted-ticket x 145-147). The "असली नक्शा नहीं" disclaimer line at 32-33 s is thin cream text on bright snow/rock (contrast moderate).
- 2.6-3.3 s hook ticket fades semi-transparent while the g2 caption is already on screen (transient, about 0.3 s).
- 52.9 s: tagline "फ़िल्म, विज्ञान और टेक" is semi-transparent over the dancers (transitional frame, resolves by 54 s).
- Cover: smiling bulbs + hot magenta rays read as festive; slightly off-tone for a dispute story. Not wrong, and fully legible.
- Whisper heard ठुकराया as "थुकराया" and ग्यारह as "ग्यारा": check by ear along with the two flagged words.
- Hook question and CTA question are both about the film's right to exist; the final question is hypothetical ("अगर परिवार राज़ी न हो") and the makers' view is given earlier, so it is acceptable, but it frames the family's consent as the axis.

## Proofread (character by character on frames and onscreen-text.txt)
Checked: राज कपूर का ऑफ़र ठुकराया? / कहा जाता है / क्यों? / फ़िल्म में दिखाया गया है / फ़िल्म . 4 दिसंबर 2026 / ईथा / तमाशा कलाकार की कहानी / सिनेमा / मंच / श्रद्धा कपूर / फ़िल्म में किरदार विठाबाई / पंढरपुर / तमाशा सम्राज्ञी / बॉक्स ऑफ़िस / भारत नेट कलेक्शन . 11 दिन / ईथा . 4 दिसंबर रिलीज़ / दिन 1-11 / कहानियों में कहा जाता है / गाँव गाँव . घुमंतू मंडली / ढोलकी / घुँघरू / भीड़ रुक गई / बड़े ऑफ़र ठुकराए / दर्जनों परिवार, एक मंच / मंडली का मंच = रोज़ी / बर्फ़ीली सरहद / सांकेतिक रास्ता, माहौल की तस्वीर . असली नक्शा नहीं / परिवार का कहना है कुछ बातें ग़लत दिखाई गईं (zoomed: गईं with chandrabindu correct) / निर्माताओं का कहना है फ़िल्म किताब की घटनाओं से प्रेरित / बॉम्बे हाई कोर्ट / रिलीज़ नहीं रुकी / आरोपों पर अंतिम फ़ैसला बाक़ी / लोक कलाकार की कहानी, कौन कहेगा? / आपकी राय / अगर परिवार राज़ी न हो, तो क्या ऐसी फ़िल्म बननी चाहिए? / कमेंट में बताओ / दोस्त को भेजो / लाइक शेयर सब्सक्राइब / फ़िल्म, विज्ञान और टेक . आसान भाषा में / पूरी कहानी में दोनों पक्ष रखे हैं. No typos found. Caption copy ("नर्डलॉजिक डॉट सी ओ को") matches the spoken line.

## Fixed this round (confirmed on the delivered file)
Cover title no longer clipped; ox colour muted (16.5-17.8 s still shows a teal horn, source artifact); dholki window lifted above the caption band (20 s); 1962 disclaimer line now large enough to read; voice takes all <=3.6 w/s.
