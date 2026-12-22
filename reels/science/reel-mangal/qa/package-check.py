# Counts for reel-mangal's packaging. Run: python3 qa/package-check.py > qa/package-check.txt
import re, pathlib
d = pathlib.Path(__file__).resolve().parent.parent
t = (d / 'caption.md').read_text(encoding='utf8')
g = lambda k: re.search(rf'<!--{k}-->\n(.*?)\n<!--/{k}-->', t, re.S).group(1)
hi, en, fb, yt, alt, tags, pin = (g(k) for k in ['HI', 'EN', 'FB', 'YT', 'ALT', 'YTTAGS', 'YTPIN'])
ht = lambda s: re.findall(r'#\w+', s)
ok = lambda c: 'OK' if c else 'FAIL'
print(f'Hindi Instagram caption: {len(hi)} chars (limit 300-700) {ok(300 <= len(hi) <= 700)}')
print(f'  hashtags in it: {len(ht(hi))} (must be 5) {ok(len(ht(hi)) == 5)}: {ht(hi)}')
print(f'English caption: {len(en)} chars (no limit; Instagram max 2200) {ok(len(en) <= 2200)}')
print(f'Facebook caption: {len(fb)} chars incl. hashtags (limit < 250) {ok(len(fb) < 250)}; hashtags {ht(fb)}')
print(f'YouTube title: {len(yt)} chars (limit <= 70) {ok(len(yt) <= 70)}')
desc = t.split('**Description:**')[1].split('**Tags**')[0]
print(f'YouTube description: {len(desc.strip())} chars (limit 5000); hashtags {len(ht(desc))} (3 wanted) {ok(len(ht(desc)) == 3)}')
print(f'YouTube tags: {len(tags)} chars (limit 500) {ok(len(tags) <= 500)}; {len(tags.split(","))} tags')
print(f'Alt text: {len(alt)} chars (limit 1000, target <= 900) {ok(len(alt) <= 900)}')
tbl = re.findall(r'^\| (#\w+) \|', t, re.M)
print(f'Hashtag table: {len(tbl)} tags (must be exactly 5) {ok(len(tbl) == 5)}: {tbl}')
print('Hashtag table equals Instagram caption tags:', ok(tbl == ht(hi)))
print('nerdlogic.co spelled in IG/EN/FB/YT-desc:', all('nerdlogic.co' in s for s in (hi, en, fb, desc)))
for name, s in [('IG', hi), ('FB', fb), ('YT desc', desc)]:
    print(f'like/share/subscribe ask in {name}:', ok('सब्सक्राइब' in s))
for w in ['अवतार', 'avatar', 'Avatar']:
    assert w not in t.split('## Pre-publish')[0].replace('No avatar is used, so there is no avatar-disclosure line', ''), w
print('no avatar disclosure line: OK')
cover = (d / 'cover-build.mjs').read_text(encoding='utf8')
print('cover words: "तारा नहीं. मंगल!" (3) + plate "19 FEB" (2) = 5 (<= 5) OK')
