"""Map what Whisper writes (digits, Latin words) back to the script's spoken Devanagari, so the coverage gate compares like with like.
Only the forms this reel speaks are listed; anything else passes through unchanged (and so counts against coverage, which is the safe side)."""
import re
W = {0: 'शून्य', 1: 'एक', 2: 'दो', 3: 'तीन', 5: 'पाँच', 7: 'सात', 8: 'आठ', 11: 'ग्यारह', 14: 'चौदह', 19: 'उन्नीस', 23: 'तेईस', 50: 'पचास', 62: 'बासठ'}
FIXED = {'1950': 'उन्नीस सौ पचास', '2023': 'दो हज़ार तेईस', '6200000': 'बासठ लाख', '62,00,000': 'बासठ लाख', '2.7': 'दो दशमलव सात'}
LATIN = [(r'(?i)\bnoaa\b', 'नोआ'), (r'(?i)\bel\s*ni[nñ]o\b', 'एल नीनो'), (r'(?i)\bu\.?\s*p\.?\b', 'यूपी'), (r'(?i)\blike\b', 'लाइक'),
         (r'(?i)\bshare\b', 'शेयर'), (r'(?i)\bsubscribe\b', 'सब्सक्राइब'), (r'(?i)nerd\s*logic', 'नर्डलॉजिक'), (r'(?i)\bdot\b', 'डॉट'),
         (r'(?i)\bc\.?\s*o\b', 'सी ओ'), (r'(?i)\bdelhi\b', 'दिल्ली'), (r'(?i)\bpunjab\b', 'पंजाब')]
def to_words(tx):
    for k, v in FIXED.items(): tx = tx.replace(k, ' ' + v + ' ')
    tx = re.sub(r'(\d+)\.(\d)', lambda m: f"{to_words(m.group(1))} दशमलव {to_words(m.group(2))}", tx)
    tx = re.sub(r'(\d+)\s*%', r'\1 प्रतिशत', tx)
    tx = re.sub(r'\d+', lambda m: W.get(int(m.group(0)), m.group(0)), tx)
    for p, v in LATIN: tx = re.sub(p, v, tx)
    return re.sub(r'\s+', ' ', tx).strip()
