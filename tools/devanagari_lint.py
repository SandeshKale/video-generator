#!/usr/bin/env python3
"""Devanagari lint for nerdlogic.co reels (draft, 19 Dec 2026).

Reads a reel folder and checks every Devanagari string that a viewer sees or hears
against docs/devanagari-lexicon.json:

  screen  = script.json `cap`, string literals in site/*.js|html and cover.html
  caption = caption.md, sources-comment.md
  voice   = script.json `B`

Usage:
  python3 tools/devanagari_lint.py reels/science/reel-samvidhan [--json out.json] [--lexicon docs/devanagari-lexicon.json]

Exit code 0 always: this is a report for a person, not a gate. Findings are
suggestions until Sandesh has decided the open rules (decision=Dn in the lexicon).
It does not shape text with the reel's fonts and it does not look at frames:
font coverage and line breaks as rendered still need the frame check.
"""
import argparse, json, os, re, sys, unicodedata
from pathlib import Path

DEV = re.compile(r'[\u0900-\u097F]')
WORD = re.compile(r'[\u0900-\u0963\u0966-\u097F]+')
STR_LIT = re.compile(r"'((?:[^'\\\n]|\\.)*)'|\"((?:[^\"\\\n]|\\.)*)\"|`((?:[^`\\]|\\.)*)`")
TAG = re.compile(r'<[^>]+>')
BR = re.compile(r'<br\s*/?>', re.I)


def untag(t):
    return TAG.sub('', BR.sub(' ', t))


def mostly_dev(t):
    return len(DEV.findall(t)) >= len(re.findall(r'[A-Za-z]', t))
FONT_PRELOAD = re.compile(r"\b(txt|glyphs|preload|warm)\w*\s*=\s*['\"]")


def load_lexicon(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def strings_from_code(text):
    """Yield (line_no, string) for each string literal or text node holding Devanagari."""
    for no, line in enumerate(text.split('\n'), 1):
        if not DEV.search(line):
            continue
        s = line.strip()
        if s.startswith('//') or s.startswith('/*') or s.startswith('*') or s.startswith('<!--'):
            continue
        if FONT_PRELOAD.search(line):
            continue  # glyph lists used only to warm fonts, never shown
        found = False
        for m in STR_LIT.finditer(line):
            lit = next(g for g in m.groups() if g is not None)
            if DEV.search(lit):
                found = True
                yield no, lit
        if not found:
            for seg in re.findall(r'>([^<>]*[\u0900-\u097F][^<>]*)<', line):
                yield no, seg


def collect(reel_dir):
    """Return list of dicts: layer, file, loc, text."""
    reel = Path(reel_dir)
    out = []
    sj = reel / 'script.json'
    if sj.exists():
        data = json.loads(sj.read_text(encoding='utf-8'))

        def walk(o, path):
            if isinstance(o, dict):
                for k, v in o.items():
                    walk(v, path + [k])
            elif isinstance(o, list):
                for i, v in enumerate(o):
                    walk(v, path + [str(i)])
            elif isinstance(o, str) and DEV.search(o) and path[-1] in ('B', 'cap'):
                out.append(dict(layer='voice' if path[-1] == 'B' else 'cap', file='script.json',
                                loc='.'.join(path), text=o))
        walk(data, [])
    for p in sorted(list(reel.glob('site/*.js')) + list(reel.glob('site/*.html')) +
                    list(reel.glob('site/lib/*.js')) + list(reel.glob('cover.html'))):
        if p.name in ('timing.js',) or 'gsap' in p.name:
            continue
        for no, s in strings_from_code(p.read_text(encoding='utf-8', errors='replace')):
            out.append(dict(layer='screen', file=str(p.relative_to(reel)), loc=str(no), text=s))
    for name in ('caption.md', 'sources-comment.md'):
        p = reel / name
        if p.exists():
            for no, line in enumerate(p.read_text(encoding='utf-8').split('\n'), 1):
                if DEV.search(line):
                    out.append(dict(layer='caption', file=name, loc=str(no), text=line.strip()))
    return out


def layer_match(rule_layers, layer):
    if layer in rule_layers:
        return True
    return layer == 'cap' and 'screen' in rule_layers


def lint(items, lex):
    findings = []
    spell = [(re.compile(r'(?<![\u0900-\u097F])' + re.escape(unicodedata.normalize('NFC', s['wrong'])) + r'(?![\u0900-\u097F])'), s)
             for s in lex['spellings']]
    pats = [(re.compile(p['re']), p) for p in lex['patterns']]
    nostart = set(lex['line_break']['no_line_start'])
    for it in items:
        t = unicodedata.normalize('NFC', it['text'])
        plain = untag(t)
        for rx, s in spell:
            if layer_match(s['layers'], it['layer']) and rx.search(plain):
                findings.append(dict(it, rule=s['rule'], found=s['wrong'], fix=s['right'],
                                     decision=s.get('decision', ''), note=s.get('check', '')))
        for rx, p in pats:
            if not layer_match(p['layers'], it['layer']):
                continue
            for m in rx.finditer(plain):
                frag = m.group(0)
                if p['id'] == 'NUM-4' and re.fullmatch(r'(19|20)\d\d-\d\d', frag):
                    continue
                if p['id'] == 'PUN-2':
                    head = plain[:m.start() + 2]
                    if re.search(p.get('except', '$^'), head.rstrip(' <"\'')):
                        continue
                if (p.get('only_if_devanagari') or it['layer'] == 'caption') and not mostly_dev(plain):
                    continue
                findings.append(dict(it, rule=p['id'], found=frag.strip(), fix=p['msg'],
                                     decision=p.get('decision', ''), note=''))
                break
        # line breaks inside one on-screen string
        if it['layer'] in ('screen', 'cap') and re.search(r'<br\s*/?>|\\n', t):
            parts = re.split(r'<br\s*/?>|\\n', t)
            for a, b in zip(parts, parts[1:]):
                nxt = WORD.findall(TAG.sub(' ', b))
                first = TAG.sub(' ', b).strip()[:1]
                if (nxt and nxt[0] in nostart and TAG.sub(' ', b).strip().startswith(nxt[0])) or first in nostart:
                    findings.append(dict(it, rule='LB-1', found=TAG.sub(' ', b).strip()[:20],
                                         fix='Check: line starts with a postposition, auxiliary or punctuation; move the break one word earlier unless it is a deliberate stacked headline',
                                         decision='', note=''))
                if re.search(r'\d\s*$', TAG.sub(' ', a)) and re.match(r'\s*(लाख|करोड़|हज़ार|सौ|km|किलोमीटर|%|°|साल|मिनट|घंटे|प्रति)', TAG.sub(' ', b)):
                    findings.append(dict(it, rule='LB-2', found=TAG.sub(' ', a).strip()[-12:] + ' / ' + TAG.sub(' ', b).strip()[:12],
                                         fix='A number is split from its unit or scale word; keep them on one line',
                                         decision='', note=''))
        if it['layer'] == 'voice':
            for v in lex.get('voice_only', []):
                w = unicodedata.normalize('NFC', v['screen'])
                if DEV.search(w) and re.search(r'(?<![\u0900-\u097F])' + re.escape(w) + r'(?![\u0900-\u097F])', plain):
                    findings.append(dict(it, rule='VO-1', found=w, fix=f"voice text: {v['voice']} ({v['why']})",
                                         decision=v.get('decision', ''), note=''))
    # subtitles mirror the voice word for word, except digits and the Latin brand
    import difflib
    pairs = {}
    for it in items:
        if it['file'] == 'script.json' and it['layer'] in ('voice', 'cap'):
            pairs.setdefault(it['loc'].rsplit('.', 1)[0], {})[it['layer']] = it
    tok = lambda x: re.findall(r'[\u0900-\u0963\u0966-\u097FA-Za-z0-9.%₹~–-]+', untag(x))
    for key, pr in pairs.items():
        if 'voice' not in pr or 'cap' not in pr:
            continue
        a, b = tok(pr['voice']['text']), tok(pr['cap']['text'])
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=a, b=b, autojunk=False).get_opcodes():
            if op == 'equal':
                continue
            A, B = ' '.join(a[i1:i2]), ' '.join(b[j1:j2])
            if re.search(r'[0-9]|nerdlogic', B):
                continue
            findings.append(dict(pr['cap'], rule='CV-1', found=f'voice "{A}" / screen "{B}"',
                                 fix='Subtitle differs from the voice; make them match unless the difference is deliberate (initials, Latin acronym)',
                                 decision='', note=''))
    return findings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('reel_dir')
    ap.add_argument('--lexicon', default=str(Path(__file__).resolve().parent.parent / 'docs' / 'devanagari-lexicon.json'))
    ap.add_argument('--json')
    a = ap.parse_args()
    lex = load_lexicon(a.lexicon)
    items = collect(a.reel_dir)
    f = lint(items, lex)
    if a.json:
        with open(a.json, 'w', encoding='utf-8') as fh:
            json.dump(f, fh, ensure_ascii=False, indent=1)
    print(f'{a.reel_dir}: {len(items)} Devanagari strings, {len(f)} findings')
    for x in f:
        d = f" [{x['decision']}]" if x['decision'] else ''
        print(f"  {x['rule']}{d} {x['file']}:{x['loc']} ({x['layer']}) '{x['found']}' -> {x['fix']}")


if __name__ == '__main__':
    main()
