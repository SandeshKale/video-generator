# IPL 2027 mini-auction — clip verification (13 Dec 2026)

Build target: Thu 17 Dec 2026. Verification only — no building/posting/scheduling.
Clips downloaded from Drive folder "IPL 2027 mini-auction" (1xwAXxLu71JQJlaNGnbOAWFQxHOjV-Av9)
to `clips/`; byte sizes match Drive listing exactly. Mid-frames in `clips/frames/`.

## Technical — all 12 identical spec

Every clip: **H.264, 480×854 (9:16), 24 fps, 6.042 s**. No deviations.
Motion gate: PSNR between frames at 2.8 s and 3.2 s (0.4 s apart) — finite and low
on every clip, i.e. real frame change throughout; **no static/frozen clip**.

## Per clip

| Clip | PSNR (motion) | Verdict | Notes (mid-frame eye-check vs brief shot intent) |
|---|---|---|---|
| ipl-shot01 | 22.9 dB | PASS | Empty stadium (Ekana), slow push-in. No text/crests/logos. Hook frame works; flat overcast light, headline chip will carry it. |
| ipl-shot02 | 16.4 dB | PASS | Bidder writing on bid sheet at long table. Sheet text illegible lines only (prep flag holds). Generic man, not a player. |
| ipl-shot03 | 15.4 dB | PASS | Goa beach/cliffs golden hour, waves moving. No text. Generic beach — chip must say only "Goa, 16 Dec", never label as venue (prep flag). |
| ipl-shot05 | 19.0 dB | PASS | Wooden gavel + sound block close-up. No text/engraving. Clean contact/shadow. |
| ipl-shot07 | 13.9 dB | PASS | Gold coin stacks + sack. Coin-face embossing illegible, no numbers/markings. Slight CGI sheen (known from still) — acceptable under "47.45 ÷ 7" chip. |
| ipl-shot09 | 18.2 dB | PASS | Floodlit turf at dusk, yellow stumps grounded. No text/logos. Matches Gujarat chip shot. |
| ipl-shot12 | 16.6 dB | PASS | Rows of empty green stadium seats. No text. Soft (960×540 source, known flag) but clean at 480p. |
| ipl-shot14 | 11.3 dB | PASS | B&W crowd silhouettes, hands raised vs bright light. No text/faces. Generic concert crowd as briefed. |
| ipl-shot15 | 18.3 dB | PASS | Small gold trophy cup, warm light. No legible engraving/text. Low-res source (known flag) renders clean. |
| ipl-shot17 | 13.4 dB | PASS | Auction hall, crowd at long bid tables writing. Bid sheets illegible; prep-flagged soda-can logo not visible in mid-frame. No player faces, no legible text. |
| ipl-shot20 | 13.0 dB | PASS | Chai vendor pouring between mugs, steam rising, sepia. Hands grip plausibly, pour stream coherent, no text. |
| ipl-shot22 | 18.8 dB | PASS | Loop echo of shot01 stadium. No text/crests. |

## Physics / contact

No floating or intersecting objects, no broken hands, no impossible motion seen in
mid-frames. Stumps, trophy, gavel and coin stacks all grounded with contact shadows.

## Re-roll list

**None. All 12 clips pass** — ready for the 17 Dec build. Remaining build-day items
are script placeholders only ([PLAYER]/[TEAM]/[TOP_BID]/[X] after the 16 Dec auction,
Gujarat purse ₹8.75 vs ₹9.05 cr re-check), per brief-draft.md publish-day list.
