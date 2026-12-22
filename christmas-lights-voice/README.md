# Christmas Lights: narration master (voice only)
`christmas-lights-narration.wav`: 48 kHz stereo (identical channels), 24-bit PCM, exactly 60.000 s (2,880,000 samples), -14.0 LUFS integrated, true peak -3.6 dBTP.
Voice: OmniVoice, speed 1.0, every take cloned from the same reference take (`reels/tech/reel-quick-commerce-itna-jaldi/audio/takes3/h1_ref.wav`), no tempo change. Pauses injected after generation (`scripts/pause_inject.py`, room tone matched to each take's floor); beats placed by `voice/assemble.py` with numpy at exact sample offsets over one continuous room-tone bed; one loudnorm (two-pass, linear) then a 0.4 dB scalar trim to land on -14.0, then 48 kHz stereo.
Silence 39.2 % (20 ms RMS below 12 % of overall RMS), 15 stops >= 0.4 s (one per 4.0 s).
## Whisper coverage per group (prompted with the vocabulary; raw unprompted figures differ on spelling only)
| group | take s | coverage | heard |
|---|---|---|---|
| B1 | 5.19 | 0.97 | पहला एलेक्रिक क्रिसमस ट्री 1882 में जला सिर्फ 80 बल्ब लाल सफेद निले |
| B2 | 6.24 | 0.98 | एडवर्ड जॉनसन एडिसन के दोस्त निव्योर्क में बल्ब बने 3 साल ही हुए थे पेड घूमता था च्याबार एक मिनट में |
| B3 | 4.64 | 0.97 | उससे पहले पेड पर मोमबतियां जलती थी आग लगने का डर हर साल पेड जल जाते थे |
| B4 | 3.33 | 0.93 | 100 पुराने बल्ब 40 वॉट, 100 लेडि बल्ब सिर्व चार वॉट |
| B5 | 5.97 | 0.96 | हजार बल्ब पूराने 400 वॉट एलेडी 40 वॉट एक पूरानी लडी जित्नी भिजली में 10 एलेडी लडियां जलती हैं |
| B6 | 6.09 | 0.92 | 6 गंटे रोज तीस रात पूराने 72 यूनिट, एलेडी 7 यूनिट राद भर जलने पर भी एलेडी गरम नहीं होता |
| B7 | 6.24 | 1.0 | 1884 में 120 बल्ब 1901 में पहली बार बिकने लगे एक पेड से शुरू हुआ आज दुनिया भर में |
| B8 | 7.67 | 0.97 | आपके घर में कितने बल्ब हैं? कमेंट में लिखिये ये रील उस दोस्त को भेजिये जिसे क्रिसमस पसंद है लाइक, शेर और सब्स्क्राइब करें नर्डॉजिक |
