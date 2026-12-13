#!/usr/bin/env python3
"""Fill the post-auction placeholders (run on the morning of 17 Dec 2026, see REVOICE.md).
  python3 tools/fill.py                                   # placeholders + Gujarat Rs 8.75 cr (what is built now)
  python3 tools/fill.py --gt 9.05                         # Gujarat purse confirmed at Rs 9.05 cr (g1, g5, g6 lines + chips change)
  python3 tools/fill.py --player "Ben Stokes" --player-hi "बेन स्टोक्स" --team "Team" --team-hi "टीम का हिंदी नाम" --top 14.5 [--gt 9.05]
Rewrites the g1/g2/g5/g6/g8 sentences in script.json and site/fill.js. Then re-voice only the changed groups (REVOICE.md)."""
import json, os, argparse
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ap = argparse.ArgumentParser(); ap.add_argument('--gt', type=float, default=8.75); ap.add_argument('--player'); ap.add_argument('--team'); ap.add_argument('--player-hi'); ap.add_argument('--team-hi'); ap.add_argument('--top', type=float)
a = ap.parse_args()
W = 'शून्य एक दो तीन चार पाँच छह सात आठ नौ दस ग्यारह बारह तेरह चौदह पंद्रह सोलह सत्रह अठारह उन्नीस बीस इक्कीस बाईस तेईस चौबीस पच्चीस छब्बीस सत्ताईस अट्ठाईस उनतीस तीस इकतीस बत्तीस तैंतीस चौंतीस पैंतीस छत्तीस सैंतीस अड़तीस उनतालीस चालीस इकतालीस बयालीस तैंतालीस चौंवालीस पैंतालीस छियालीस सैंतालीस अड़तालीस उनचास पचास इक्यावन बावन तिरपन चौवन पचपन छप्पन सत्तावन अट्ठावन उनसठ साठ इकसठ बासठ तिरसठ चौंसठ पैंसठ छियासठ सड़सठ अड़सठ उनहत्तर सत्तर इकहत्तर बहत्तर तिहत्तर चौहत्तर पचहत्तर छिहत्तर सतहत्तर अठहत्तर उन्यासी अस्सी इक्यासी बयासी तिरासी चौरासी पचासी छियासी सत्तासी अट्ठासी नवासी नब्बे इक्यानवे बानवे तिरानवे चौरानवे पचानवे छियानवे सत्तानवे अट्ठानवे निन्यानवे'.split()
def hi_int(n):
    n = int(n)
    if n < 100: return W[n]
    h, r = divmod(n, 100); return W[h] + ' सौ' + (' ' + W[r] if r else '')
def hi_dec(x):
    s = ('%g' % x) if False else str(x); ip, _, fp = s.partition('.')
    return hi_int(int(ip)) + ((' दशमलव ' + ' '.join(W[int(c)] for c in fp)) if fp and int(fp) else '')
lsg_slot = round(47.45 / 7, 2); gt_slot = round(a.gt / 3, 2); ratio = round((47.45 / 7) / (a.gt / 3), 1)
ph = a.top is None
sent = json.load(open(R + '/script.json'))['sentences']; S = {s['g']: s for s in sent}
S['g1']['B'] = f"लखनऊ की हर जगह के लिए {hi_dec(lsg_slot)} करोड़। गुजरात की, सिर्फ़ {hi_dec(gt_slot)}। नीलामी है, या पैसों का मैच?"
S['g2']['B'] = ("गोवा में सबसे बड़ी बोली लगी, यहाँ खिलाड़ी और टीम का नाम आएगा, इतने करोड़ की।" if ph else f"गोवा में सबसे बड़ी बोली लगी, {a.player_hi} पर, {a.team_hi} ने, {hi_dec(a.top)} करोड़ की।")
S['g5']['B'] = f"गुजरात के पास {hi_dec(a.gt)} करोड़, तीन जगह के लिए। यानी हर जगह सिर्फ़ {hi_dec(gt_slot)}।"
S['g6']['B'] = f"मतलब एक जगह पर लखनऊ का बजट, गुजरात से {hi_dec(ratio)} गुना। एक बड़ी बोली, प्लान पलट सकती है।"
x = None if ph else round(a.top / a.gt * 100)
S['g8']['B'] = ("सबसे बड़ी बोली, गुजरात के पूरे पर्स का इतने प्रतिशत थी। सही दाम, या ज़्यादा?" if ph else f"सबसे बड़ी बोली, गुजरात के पूरे पर्स का {hi_int(x)} प्रतिशत थी। सही दाम, या ज़्यादा?")
for g in ('g1', 'g2', 'g5', 'g6', 'g8'): S[g]['cap'] = S[g]['B']
json.dump(dict(sentences=sent), open(R + '/script.json', 'w'), ensure_ascii=False, indent=1)
fill = dict(placeholder=ph, player=a.player or '[PLAYER]', team=a.team or '[TEAM]', top=a.top, x=x, gt=a.gt)
open(R + '/site/fill.js', 'w').write('// Placeholders filled on 17 Dec 2026 after the auction (see ../REVOICE.md). tools/fill.py rewrites this file and the g1/g2/g5/g6/g8 script lines together.\nwindow.FILL = ' + json.dumps(fill, ensure_ascii=False) + ';\n')
print('gt', a.gt, 'slot', gt_slot, 'ratio', ratio, 'x', x, '| groups to re-voice: g1 g2 g5 g6 g8')
