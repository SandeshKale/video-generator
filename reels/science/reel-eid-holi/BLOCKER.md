# reel-eid-holi — build blocked at step 0 (assets)

Drive folder 1ZUaFoSEfICfANaz_Re5ftXbV9UG_hnsA lists 12 clips (eid-holi-calendar-shot01..12.mp4), 12 stills
and GROK-PROMPTS.md (read OK via the Drive connector).
The clips cannot be downloaded into this container:
- connector `download_file_content` returns base64 into the chat context (1.7-8.6 MB per clip) and cannot write to disk;
- direct HTTPS (drive.google.com / drive.usercontent.google.com, both now allowed) returns the Google sign-in page,
  because the files are private (not link-shared).
Nothing was rendered, voiced or scored. No claim is made about the clips (9 PASS + 01/04/05 crop is the user's note, unverified here).

Unblock (either): set the 12 .mp4 files to "Anyone with the link: Viewer", or commit them to this branch under reels/science/reel-eid-holi/clips/.
Then run the fixed 6 steps: refined script, visual strategy, character consistency, ultra realism, physics, deep QA.
