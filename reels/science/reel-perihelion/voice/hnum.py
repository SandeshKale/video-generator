"""Map what Whisper writes (digits, Latin words) back to the script's spoken Devanagari, so the coverage gate compares like with like.
Only the forms this reel speaks are listed; anything else passes through unchanged (and so counts against coverage, which is the safe side)."""
import re
W = {5: 'पाँच', 8: 'आठ', 14: 'चौदह', 15: 'पंद्रह', 17: 'सत्रह', 21: 'इक्कीस', 23: 'तेईस', 50: 'पचास', 71: 'इकहत्तर', 125: 'एक सौ पच्चीस', 0: 'शून्य', 1: 'एक', 2: 'दो', 3: 'तीन', 4: 'चार', 6: 'छह', 9: 'नौ', 12: 'बारह', 28: 'अट्ठाईस', 41: 'इकतालीस', 45: 'पैंतालीस', 80: 'अस्सी', 164: 'एक सौ चौंसठ', 900: 'नौ सौ', 2003: 'दो हज़ार तीन'}
FIXED = {'23.5': 'साढ़े तेईस', '23,5': 'साढ़े तेईस', '3 जनवरी': 'तीन जनवरी', '147,600': 'एक लाख सैंतालीस हज़ार छह सौ', '147600': 'एक लाख सैंतालीस हज़ार छह सौ', '3:30': 'साढ़े तीन', '5:45': 'पौने छह', '4 जनवरी': 'चार जनवरी'}
LATIN = [(r'(?i)\bkm\b', 'किलोमीटर'), (r'(?i)\baustralia\b', 'ऑस्ट्रेलिया'), (r'(?i)\bquadrantids?\b', 'क्वाड्रैंटिड्स'), (r'(?i)\beh\s*1\b', 'ई एच वन'), (r'(?i)\bpeak\b', 'पीक'), (r'(?i)\blike\b', 'लाइक'),
         (r'(?i)\bshare\b', 'शेयर'), (r'(?i)\bsubscribe\b', 'सब्सक्राइब'), (r'(?i)nerd\s*logic', 'नर्डलॉजिक'), (r'(?i)\bdot\b', 'डॉट'),
         (r'(?i)\bc\.?\s*o\b', 'सी ओ'), (r'(?i)\bdelhi\b', 'दिल्ली'), (r'(?i)\bpunjab\b', 'पंजाब')]
def to_words(tx):
    for k, v in FIXED.items(): tx = tx.replace(k, ' ' + v + ' ')
    tx = re.sub(r'(\d+)\.(\d)', lambda m: f"{to_words(m.group(1))} दशमलव {to_words(m.group(2))}", tx)
    tx = re.sub(r'(\d+)\s*%', r'\1 प्रतिशत', tx)
    tx = re.sub(r'\d+', lambda m: W.get(int(m.group(0)), m.group(0)), tx)
    for p, v in LATIN: tx = re.sub(p, v, tx)
    return re.sub(r'\s+', ' ', tx).strip()
