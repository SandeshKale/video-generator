# Clip gates — IPL 2027 auction reel (12 Grok clips, 480x854, 24 fps, 6.04 s, AAC dropped)
Creator-side verification (research/clip-verification.md): every clip H.264 480x854 24 fps 6.042 s, PSNR at 2.8 s vs 3.2 s finite on all 12 (real motion, none frozen), no legible text/logos/crests/player faces, no floating or intersecting objects. Re-checked here on frames of the final MP4 and the converted 1080p VP9 files.

| Shot | Used in | Physics / contact / light | Verdict |
|---|---|---|---|
| 01 Ekana stadium | g1 hook | flat overcast light, consistent; stumps/pitch grounded | PASS |
| 03 Goa cliffs | g2 (1 s) | waves move plausibly, light consistent | PASS (chip says only "Goa, 16 Dec", never the venue) |
| 02 bidder writing | g2 | hand grips pen, sheet text illegible, contact shadows fine; generic man, not a player | PASS |
| 05 gavel + block | g3 | clean contact/shadow, no engraving | PASS |
| 07 coin stacks + sack | g4 | slight CGI sheen (known), coin faces illegible, stacks grounded | PASS (minor) |
| 09 floodlit turf | g5 | yellow stumps grounded, light plausible | PASS |
| 12 empty seats | g6 | soft 960x540 source, clean at 480p | PASS (soft) |
| 14 crowd silhouettes | g7 | B&W concert crowd, generic, no faces | PASS |
| 15 trophy | g8 | warm light consistent, no engraving; low-res source | PASS |
| 17 auction hall | g8 | crowd writing at tables, bid sheets illegible, no player faces | PASS |
| 20 chai pour | g9 | pour stream coherent, hands grip plausible, steam rises | PASS |
| 22 stadium echo | g9 end | same as 01 | PASS |

Not claimed: these are real openly licensed photos animated by AI (labelled PHOTO + AI MOTION on every frame, credits in the first comment), not match footage. Shot 07 and 17 show soft detail at 1080p (480p sources); accepted because shapes and captions carry the meaning.
Page gates: overlay-lint 0 findings (0.25 s), pixel safe-zone 0 flagged (x 149-917, y 150-1455), frame-difference motion check every 0.5 s (min 3.4/255, no static stretch), Devanagari strings proof-read against script.json.
