# Animation and placement spec

Machine-readable twin: `placement-spec.json` (same numbers). Canvas 1080×1920, 30 fps reference. Total about 60.5 s; times are a starting grid and every scene is independent.

## Scene order
| # | file | in–out (s) | one idea | text (verbatim) |
|---|---|---|---|---|
| 1 | `01-ganesh-invocation` | 0.0–5.0 | invocation | ॥ श्री गणेशाय नमः ॥ |
| 2 | `02-deities` | 5.0–11.0 | the three deities | ॥ श्री खंडोबा प्रसन्न ॥ / ॥ श्री तुळजाभवानी प्रसन्न ॥ / ॥ श्री येमाई प्रसन्न ॥ |
| 3 | `03-couplet` | 11.0–18.0 | the couplet | प्रथम पूजा गणरायाची । अर्धांगिनी पार्वती शंकराची ॥ यावे विवाह सोहळ्याला विनंती जाधवर परिवाराची |
| 4 | `04-groom` | 18.0–24.5 | the groom | चि. हर्षल (M.B.A., B.Tech.) — … यांचे सुपुत्र |
| 5 | `05-bride` | 24.5–31.0 | the bride | चि. सौ. कां. काजल (B.E.) — … यांची सुकन्या |
| 6 | `06-muhurat` | 31.0–37.5 | date and muhurat | ॥ यांचा शुभ विवाह ॥ मिती माघ कृष्ण ८ शके १९४८, रविवार दि. २८/०२/२०२७ रोजी दुपारी १२ वा. ११ मि. या शुभ मुहूर्तावर |
| 7 | `07-shubh-mangal-savdhan` | 37.5–41.5 | celebration | शुभ मंगल सावधान |
| 8 | `08-pre-events` | 41.5–48.5 | pre-wedding events | साखरपुडा … / हळदी समारंभ … |
| 9 | `09-venue` | 48.5–54.5 | where | विवाह स्थळ — पंकज लॉन्स, … ४२२६०५ |
| 10 | `10-closing` | 54.5–60.5 | closing | जरूर या! — समस्त जाधवर परिवार |

Full strings, with the exact line breaks used on screen, are in `placement-spec.json` (`text_lines`) and `brief-text.json`.

## Motion vocabulary (applies to every scene unless a row below says otherwise)
- **In (0.9 s):** `layers/deco` fades in 0.5 s while the toran drops from y −60 px to 0 (0.7 s, ease-out). `layers/text` starts 0.35 s later: fade plus rise (translateY +34 px → 0, 0.6 s, ease-out cubic).
- **Hold:** diya glows flicker (`sprites/glow.png` under each diya, scale 0.9↔1.1, opacity .55↔.9, 1.6 s sine); about 2 petals/s fall from the toran (`sprites/petal-*.png`, 1.6–2.4 s life, sway ±26 px, rotate ±140°, fade out in the last 0.4 s, deterministic by index).
- **Shimmer:** once per scene at the time in the table below: `sprites/shimmer-band.png` (320 px) slides left→right over `layers/text` only, 0.9 s, screen/add blend, clipped to the text alpha so letter shapes never change.
- **Out (0.4 s):** text fades 0.1 s before the ornament; all opacity only, no scale or blur.

## Per-scene overrides
| scene | stagger inside the scene | shimmer at | petals/s | extra |
|---|---|---|---|---|
| 1 | one line | 1.6 s | 2 | lotus medallion pulses once on the in |
| 2 | three lines, 0.7 s apart | 3.4 s | 2 | gold rules draw left→right under each line |
| 3 | lines 1–2, then 3–4 at +2.6 s | 4.0 s | 2 | |
| 4 | name 0 s → degrees 0.5 → parents/place 1.0 → "सुपुत्र" 2.0 | 2.8 s | 2 | |
| 5 | name 0 s → degree 0.5 → parents/place 1.0 → "सुकन्या" 2.0 | 2.8 s | 2 | |
| 6 | title 0 → tithi 0.6 → date 1.3 → time 2.0 → "मुहूर्तावर" 2.6 | 3.4 s | 2.5 | rings sparkle at 1.3 s |
| 7 | "शुभ मंगल" 0 → "सावधान" 0.5, punch scale 1.08→1.0 over 1 s | 1.2 s | 9 | petal burst of 40 at 0.6 s, 2.2 s life; rings sparkle twice |
| 8 | card 1 at 0, card 2 at +2.6 s (card 1 dims to 70 %) | 4.2 s | 2 | |
| 9 | heading 0 → venue name 0.6 → address 1.2 | 3.0 s | 2 | |
| 10 | "जरूर या!" scale 0.92→1.0 soft overshoot at 0, family line at 0.9 | 1.8 s | 5 | hold last frame; end card not included |

To animate lines separately, mask `layers/text/*.png` by the row bands in `qa/verify.json` (`text_extent`) or re-run `build.mjs` with one line per scene.

## Compositing notes
- Place the PNG on top of the footage at 100 %, no scaling: the safe zone is already built in. The plaque is 90 % opaque, so busy footage still leaves the text readable; if the footage must show through, reduce the **deco** layer opacity to about 0.85 and keep the text layer at 1.0.
- Text has a soft dark drop shadow baked in; don't add another.
- Keep the footage graded warm or neutral; the maroon and gold read best on dusk or night temple footage, and were also checked on a bright pale background (`preview/contact-light.png`).
- No music or sound is included; a shehnai or dhol hit on scene 7 is only a suggestion.
