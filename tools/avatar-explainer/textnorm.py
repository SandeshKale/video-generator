"""Language-aware matching of script words to heard words (English and Devanagari), at character level."""
import re, difflib
MERGE = {'ट':'त','ठ':'थ','ड':'द','ढ':'ध','ष':'स','श':'स','ण':'न','ञ':'न','ङ':'न','ऑ':'ओ','ऐ':'ए','औ':'ओ','ई':'इ','ऊ':'उ','आ':'अ'}
NUM = {'२':'2','०':'0','१':'1','३':'3','४':'4','५':'5','६':'6','७':'7','८':'8','९':'9'}
# the transcriber writes numbers as digits and acronyms in Latin: fold both sides to one spelling
SPOKEN = [('सत्ताईस सौ पचास', '2750'), ('तैंतीस हज़ार', '33000'), ('तीस हज़ार', '30000'), ('तीन हज़ार', '3000'), ('दो हज़ार तेरह', '2013'), ('सत्ताईस-सौ', '2700'),
          ('अठारह', '18'), ('चौबीस', '24'), ('बारह', '12'), ('तीस', '30'), ('छह', '6'), ('प्रतिशत', '%'), ('प्रतीशत', '%'),
          ('बी ई ई', 'bee'), ('बीईई', 'bee'), ('आर बी आई', 'rbi'), ('आरबीआई', 'rbi'), ('एसी', 'ac'), ('a.c.', 'ac'), ('ए आई', 'ai'), ('a.i.', 'ai'), ('जी एस टी', 'gst'), ('जीएसटी', 'gst')]
def skel(t):
    t = t.lower().replace('mewz', 'muse').replace(',', '')
    for a, b in SPOKEN: t = re.sub(r'(?<![\u0900-\u097F])' + re.escape(a) + r'(?![\u0900-\u097F])', b, t)
    t = re.sub(r'[\u093c\u094d\u0901\u0902\u0903\u093e-\u094c\u0951-\u0954]', '', t)     # nukta, virama, matras
    return ''.join(MERGE.get(c, NUM.get(c, c)) for c in t if c.isalnum())
def stream(words):
    """[(text, t0, t1)] -> (chars, per-char (word index, t0, t1))"""
    s, at = [], []
    for i, (w, a, b) in enumerate(words):
        k = skel(w)
        for j, c in enumerate(k):
            s.append(c); at.append((i, a + (b - a) * j / len(k), a + (b - a) * (j + 1) / len(k)))
    return ''.join(s), at
def align(script_words, heard):
    """times for script words from heard [(word, t0, t1)]: returns ([(t0,t1) or None], share of characters matched)"""
    a, ai = stream([(w, 0, 0) for w in script_words]); b, bi = stream(heard)
    out = [None] * len(script_words); n = 0
    for i, j, size in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        n += size
        for k in range(size):
            w = ai[i + k][0]; t0, t1 = bi[j + k][1], bi[j + k][2]
            out[w] = (t0, t1) if out[w] is None else (min(out[w][0], t0), max(out[w][1], t1))
    return out, n / max(1, len(a))
def coverage(want, heard):
    a, b = skel(want), skel(heard)
    return sum(m.size for m in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks()) / max(1, len(a))
