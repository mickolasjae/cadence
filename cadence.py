#!/usr/bin/env python3
"""Cadence diagnostic: measures the rhythm fingerprint that reads as AI."""
import re, sys, statistics
from collections import Counter

txt = open(sys.argv[1]).read()
# strip headings, scene breaks, front matter
body = "\n".join(l for l in txt.split("\n") if not l.startswith("#") and l.strip() != "---")
paras = [p.strip() for p in body.split("\n\n") if p.strip()]

sent_re = re.compile(r'(?<=[.!?])\s+(?=[A-Z"\'*])')
sents = []
for p in paras:
    sents.extend(s.strip() for s in sent_re.split(p) if s.strip())

lens = [len(s.split()) for s in sents]

print(f"paragraphs        {len(paras)}")
print(f"sentences         {len(sents)}")
print(f"words             {sum(lens)}")
print(f"mean sent len     {statistics.mean(lens):.1f} words")
print(f"median            {statistics.median(lens)}")
print(f"stdev             {statistics.pstdev(lens):.1f}   <- burstiness; human lit fiction ~10-14")
print()

buckets = Counter()
for n in lens:
    if n <= 5:    buckets["1-5    (punch)"] += 1
    elif n <= 10: buckets["6-10   (short)"] += 1
    elif n <= 20: buckets["11-20  (normal)"] += 1
    elif n <= 35: buckets["21-35  (long)"] += 1
    elif n <= 55: buckets["36-55  (very long)"] += 1
    else:         buckets["56+    (runaway)"] += 1
print("SENTENCE LENGTH DISTRIBUTION")
for k in ["1-5    (punch)","6-10   (short)","11-20  (normal)","21-35  (long)","36-55  (very long)","56+    (runaway)"]:
    c = buckets.get(k, 0)
    print(f"  {k}  {c:5d}  {c/len(sents)*100:5.1f}%  {'#'*int(c/len(sents)*60)}")
print()

# --- AI tells ---
def count(pat, flags=re.I):
    return len(re.findall(pat, body, flags))

tells = {
    "tricolon (a, b, and c lists)":      count(r'\b\w+ing\b,\s+\w+,\s+and\s+\w+|\b\w+,\s+\w+,\s+and\s+\w+ed\b'),
    "3+ comma-series in one sentence":   sum(1 for s in sents if s.count(",") >= 3),
    "'not X, but Y'":                    count(r'\bnot\s+[^,.;]{2,40},\s*but\b'),
    "'isn't/wasn't ... it's/it was'":    count(r"\b(isn't|wasn't|aren't|weren't)\b[^.!?]{2,60}[.;]\s*(It's|It was|They're|They were)\b", 0),
    "'X, not Y' inversion":              count(r',\s*not\s+\w+[,.]'),
    "'something closer to / something like'": count(r'\bsomething (closer to|like|else|rarer|about)\b'),
    "'and none of it / all of it'":      count(r'\b(and )?(none|all) of it\b'),
    "'the way a/the ...'":               count(r'\bthe way (a|the|it|they|he|she)\b'),
    "'what had begun/started as'":       count(r'\bwhat (had )?(begun|started) as\b'),
    "'more than X, it was Y'":           count(r'\bmore than\s+[^,.]{2,40},\s*(it|he|she|they)\b'),
    "em dash":                           count(r'—'),
    "semicolon":                         count(r';'),
    "sentence-initial 'And'":            sum(1 for s in sents if s.startswith("And ")),
    "sentence-initial 'But'":            sum(1 for s in sents if s.startswith("But ")),
    "sentence-initial 'It was'":         sum(1 for s in sents if s.startswith("It was")),
}
print("AI CADENCE TELLS  (raw counts across manuscript)")
for k, v in sorted(tells.items(), key=lambda x: -x[1]):
    print(f"  {v:5d}  {k}")
print()

# paragraph shape
plens = [len(sent_re.split(p)) for p in paras]
pw = [len(p.split()) for p in paras]
print(f"PARAGRAPH SHAPE")
print(f"  mean sentences/para  {statistics.mean(plens):.1f}")
print(f"  mean words/para      {statistics.mean(pw):.0f}")
print(f"  stdev words/para     {statistics.pstdev(pw):.0f}")
print(f"  paras under 25 words {sum(1 for n in pw if n < 25)}  ({sum(1 for n in pw if n < 25)/len(pw)*100:.0f}%)  <- breathing room")
print(f"  paras over 150 words {sum(1 for n in pw if n > 150)}  ({sum(1 for n in pw if n > 150)/len(pw)*100:.0f}%)  <- slabs")
print()

# dialogue ratio
dlg = sum(1 for s in sents if '"' in s)
print(f"  sentences containing dialogue  {dlg}  ({dlg/len(sents)*100:.0f}%)")
