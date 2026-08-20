"""Locate the constructions that read as machine-written, with file:line.

cadence.py measures shape in aggregate. This finds the individual sentences so
they can be edited by hand. Run it, fix what it prints, run it again.

    python3 tools/tics.py rebuild/*.md
    python3 tools/tics.py --only antithesis rebuild/03-juno.md

The targets, and the rate published fiction actually runs at:

  antithesis   "It didn't do X. It did Y."      draft 27.4/10k, human 2.9-5.8
  notbut       "not X, but Y" inside a sentence  draft 4.5/10k,  human 1.2-10.3
  abstract     paragraph ends on a bare abstract draft 11.0%,    human 3.4-7.8
  fancytag     dialogue verb that is not "said"  draft 26 total,  target <10
  filter       "she felt/saw/watched/noticed"    draft 47/10k,    target <45

Deliberate use is fine and some of it is the book's voice, especially in the
Phantom chapters. The goal is the human band, not zero.
"""
import re, sys, glob

NEG = re.compile(r"\b(didn'?t|wasn'?t|isn'?t|weren'?t|couldn'?t|wouldn'?t|hadn'?t|"
                 r"hasn'?t|doesn'?t|don'?t|never|nothing|nobody|no longer|not)\b", re.I)
FANCY = re.compile(r'"\s*[,.?!]?\s*(?:\w+\s+){0,2}\b(hissed|barked|snapped|growled|'
                   r'murmured|muttered|whispered|breathed|exclaimed|declared|'
                   r'insisted|offered|added|countered|replied|retorted|urged|'
                   r'pleaded|demanded|observed|noted|admitted|conceded)\b', re.I)
FILTER = re.compile(r"\b(felt|saw|watched|noticed|realized|seemed|began to|started to)\b", re.I)
ABSTRACT = re.compile(r"\b(silence|stillness|absence|presence|distance|memory|meaning|"
                      r"possibility|permanence|resonance|dissonance|harmony|clarity|"
                      r"certainty|truth|grief|hope|fear|love|loss|proof|choice|"
                      r"weight|shape|cost|answer|question|beginning|end)\.?$", re.I)

def sentences(p):
    """Yield (line_no, sentence). Keeps line numbers usable for editing."""
    out = []
    for ln, raw in enumerate(open(p, encoding='utf-8', errors='replace'), 1):
        s = raw.strip()
        if not s or s.startswith(('#', '```', '*', '>', '|')):
            continue
        for sent in re.split(r'(?<=[.!?])\s+', s):
            if sent.strip():
                out.append((ln, sent.strip()))
    return out

def paragraphs(p):
    for ln, raw in enumerate(open(p, encoding='utf-8', errors='replace'), 1):
        s = raw.strip()
        if s and not s.startswith(('#', '```', '*', '>', '|')):
            yield ln, s

def head(s, n=2):
    return ' '.join(re.sub(r'^[""\'“]', '', s).split()[:n]).lower().strip('",.')

def find(path, only=None):
    hits = []
    S = sentences(path)
    for (l1, a), (l2, b) in zip(S, S[1:]):
        if NEG.search(a) and not NEG.search(b) and head(a, 1) == head(b, 1) and len(head(a, 1)) > 1:
            hits.append(('antithesis', l1, f"{a}  ||  {b}"))
    for ln, s in S:
        if re.search(r"\bnot\b[^.!?]{1,60}?,?\s+but\b", s, re.I):
            hits.append(('notbut', ln, s))
        if FANCY.search(s):
            hits.append(('fancytag', ln, s))
        f = FILTER.findall(s)
        if f:
            hits.append(('filter', ln, f"[{','.join(f)}] {s}"))
    for ln, para in paragraphs(path):
        tail = re.split(r'(?<=[.!?])\s+', para)[-1]
        if ABSTRACT.search(tail.rstrip()) and len(tail.split()) <= 9:
            hits.append(('abstract', ln, tail))
    if only:
        hits = [h for h in hits if h[0] == only]
    return hits

if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    only = None
    if '--only' in sys.argv:
        only = sys.argv[sys.argv.index('--only') + 1]
        args = [a for a in args if a != only]
    files = [f for a in args for f in sorted(glob.glob(a))]
    totals = {}
    for path in files:
        hits = find(path, only)
        if not hits:
            continue
        print(f"\n===== {path}  ({len(hits)} hits) =====")
        for kind, ln, txt in sorted(hits, key=lambda h: (h[0], h[1])):
            totals[kind] = totals.get(kind, 0) + 1
            print(f"  {kind:<10} {path}:{ln}  {txt[:150]}")
    print("\n===== TOTALS =====")
    for k, v in sorted(totals.items(), key=lambda x: -x[1]):
        print(f"  {k:<10} {v}")
