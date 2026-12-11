"""Shared spoken-number normaliser for the coverage gate (Whisper writes digits / Latin 'lakh' / '1.5'; the script is spoken Devanagari)."""
import re
NUMW = {'एक':1,'दो':2,'तीन':3,'चार':4,'पाँच':5,'पांच':5,'छह':6,'सात':7,'आठ':8,'नौ':9,'दस':10,'बीस':20,'इक्कीस':21,'बाईस':22,'उनतीस':29,'उनसठ':59,'तैंतीस':33,'चौंतीस':34,'पंचानवे':95,'पचास':50,'तीस':30,'चालीस':40,'साठ':60,'सत्तर':70,'अस्सी':80,'नब्बे':90,}
MULT = {'सौ':100,'हज़ार':1000,'हजार':1000,'लाख':100000,'करोड़':10**7,'करोड':10**7}
def nn(t):
    t = re.sub(r'(?i)\blakhs?\b', 'लाख', t); t = re.sub(r'(?i)\bhundred\b', 'सौ', t); t = re.sub(r'(?i)\bthousand\b', 'हज़ार', t)
    t = re.sub(r'(\d)\s*,\s*(?=\d)', r'\1', t)                       # 1,59,000 -> 159000
    t = re.sub(r'\b1\s*\.\s*5\b', 'डेढ़', t)                           # '1.5 lakh' == 'डेढ़ लाख'
    t = re.sub(r'(?i)\bnerd ?logic\b', 'नर्डलॉजिक', t); t = re.sub(r'\s*\.\s*co\b', ' डॉट सी ओ', t); t = re.sub(r'(?i)\bdot\b', 'डॉट', t); t = re.sub(r'(?i)\bco\b', 'सी ओ', t)
    toks = re.sub(r'[,.?!।—\-]', ' ', t).split(); out = []; run = []
    def val(w): return int(w) if w.isdigit() else NUMW.get(w)
    def flush():
        if not run: return
        total = cur = 0
        for w in run:
            if w in MULT:
                m = MULT[w]
                if m == 100: cur = (cur or 1) * 100
                else: total += (cur or 1) * m; cur = 0
            else: cur += val(w)
        out.append(str(total + cur)); run.clear()
    for w in toks:
        if w in MULT or w in NUMW or w.isdigit(): run.append(w)
        else: flush(); out.append(w)
    flush(); return ' '.join(out)
