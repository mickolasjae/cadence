#!/usr/bin/env python3
"""Same cadence fingerprint, run across several books, printed side by side."""
import re, sys, statistics

def normalize(raw, gutenberg=False):
    if gutenberg:
        # drop PG AU header/footer boilerplate
        raw = re.sub(r'^.*?(?:THE END|\*\s*END\s*\*)', lambda m: m.group(0), raw, flags=re.S)
        i = raw.find('Project Gutenberg')
        if i != -1:
            j = raw.find('\n\n', raw.find('\n', i))
            # crude: cut first 40 lines of boilerplate
            raw = '\n'.join(raw.split('\n')[40:])
        raw = re.split(r'This site is full of FREE ebooks|THE END\s*$', raw)[0]
    # join hard-wrapped lines inside paragraphs
    paras = re.split(r'\n\s*\n', raw)
    out = []
    for p in paras:
        p = ' '.join(l.strip() for l in p.split('\n')).strip()
        if not p: continue
        if p.startswith('#'): continue
        if p == '---': continue
        # skip all-caps headings / chapter markers / short numerics
        letters = [c for c in p if c.isalpha()]
        if letters and sum(c.isupper() for c in letters) / len(letters) > 0.7 and len(p.split()) < 12:
            continue
        if re.fullmatch(r'(Chapter|CHAPTER|Part|PART|BOOK|Book)\s+[IVXLC\d]+\.?', p): continue
        if len(p.split()) < 3: continue
        out.append(p)
    return out

SENT = re.compile(r'(?<=[.!?])["\']?\s+(?=[A-Z"\'*])')

def fingerprint(paras):
    sents = [s.strip() for p in paras for s in SENT.split(p) if s.strip()]
    lens = [len(s.split()) for s in sents]
    n = len(sents)
    longs = [s for s in sents if len(s.split()) >= 20]
    trail = [s for s in sents
             if re.search(r'^[^,]{20,},\s+(?!and\b|but\b|so\b|or\b|then\b|nor\b|yet\b|who\b|which\b)\w', s)]
    body = ' '.join(paras)
    abstract = re.compile(r'\b(control|power|trust|hope|fear|grief|silence|truth|freedom|memory|'
                          r'love|change|choice|meaning|something|everything|nothing|anything)\b', re.I)
    closers = [SENT.split(p)[-1].strip() for p in paras]
    aphor = [c for c in closers if abstract.search(c) and '"' not in c]
    wc = sum(lens)
    per10k = lambda x: x / wc * 10000
    return {
        'words':            wc,
        'sentences':        n,
        'mean len':         statistics.mean(lens),
        'stdev len':        statistics.pstdev(lens),
        '% <=5 words':      sum(1 for x in lens if x <= 5) / n * 100,
        '% >=36 words':     sum(1 for x in lens if x >= 36) / n * 100,
        '% trailing-elab':  len(trail) / n * 100,
        'commas/long sent': statistics.mean([s.count(',') for s in longs]) if longs else 0,
        '% longs w/ 3+ commas': sum(1 for s in longs if s.count(',') >= 3) / len(longs) * 100 if longs else 0,
        'semicolons /10k':  per10k(body.count(';')),
        '% paras w/ dialogue': sum(1 for p in paras if '"' in p) / len(paras) * 100,
        '% paras end abstract': len(aphor) / len(paras) * 100,
        'mean words/para':  statistics.mean([len(p.split()) for p in paras]),
        '% paras >150w':    sum(1 for p in paras if len(p.split()) > 150) / len(paras) * 100,
    }

books = []
for spec in sys.argv[1:]:
    label, path = spec.split('=', 1)
    raw = open(path, errors='ignore').read()
    books.append((label, fingerprint(normalize(raw, gutenberg=path.endswith('.txt')))))

keys = list(books[0][1].keys())
w = max(len(k) for k in keys) + 2
hdr = ' ' * w + ''.join(f'{lbl:>16}' for lbl, _ in books)
print(hdr); print('-' * len(hdr))
for k in keys:
    row = f'{k:<{w}}'
    for _, f in books:
        v = f[k]
        row += f'{v:>16,.0f}' if v >= 1000 or k in ('words', 'sentences') else f'{v:>16.1f}'
    print(row)
