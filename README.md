# cadence

Three small Python scripts that measure the sentence-shape fingerprint which
reads as machine-written, and compare any draft against books you choose.

No dependencies. No model. No API key. It is regular expressions and statistics,
which turns out to be enough.

```
python3 compare.py "DRAFT=manuscript.md" \
                   "GATSBY=corpus/gatsby.txt" \
                   "HEMINGWAY=corpus/hemingway_sun.txt"
```

## Why this exists

I wrote a novel and got suspicious that my prose had a fingerprint I could not
hear. Not that a machine wrote it, but that I had absorbed the rhythms of the
things I read all day and was reproducing them without noticing.

So I stopped guessing and measured. The result was more specific and more
humbling than I expected: I had a tic I had never consciously noticed, and it
occurred about five times more often in my draft than in any of the four
published novels I compared against.

The tic was **antithesis**. Stating what a thing is not, immediately before
stating what it is.

> It wasn't anger. It was something quieter.
>
> The room didn't feel empty. It felt abandoned.

Once you see it you cannot stop seeing it. It is everywhere in generated text,
because it is a cheap way to manufacture the *feeling* of precision: the shape
of a distinction being drawn, with no actual distinction drawn. It reads as
thoughtful and costs nothing to produce.

My draft ran it at **27.4 occurrences per 10,000 words.** The four comparison
novels ran between **2.9 and 5.8.**

I spent weeks cutting it.

## What it measures

### `cadence.py` - the aggregate fingerprint

```
python3 cadence.py manuscript.md
```

Sentence length distribution, burstiness, and a list of specific tells with
counts. The important argument this tool encodes: **sentence length is not the
disease.** Mean length can sit anywhere from Hemingway's 9.9 to Grisham's 18.0
and still read completely human. What must not repeat is the internal *shape*.

### `compare.py` - your draft against real books

```
python3 compare.py "DRAFT=manuscript.md" "A=corpus/a.txt" "B=corpus/b.txt"
```

Prints one column per book. The four rows that carry most of the signal:

| Metric | Human band | What it catches |
|---|---|---|
| % trailing-elaboration | 8 to 32 | clause, comma, abstract restatement. The core tell. |
| commas per long sentence | 1.2 to 2.2 | comma-chain padding |
| % long sentences with 3+ commas | 15 to 35 | identical internal architecture |
| semicolons per 10k words | 3 to 17 | the loudest single tic |

Read it as a band, not a target. You are checking whether you fall outside the
range published fiction occupies. You are not trying to converge on any one
author, and if you did converge on one you would have a different problem.

### `tics.py` - the individual sentences, with line numbers

```
python3 tics.py "chapters/*.md"
python3 tics.py --only antithesis chapters/03.md
```

This is the one you actually edit against. `cadence.py` tells you something is
wrong in aggregate; `tics.py` prints `chapters/03.md:187` and the sentence, so
you can go and fix it. Run, fix, run again.

Five detectors:

| Name | Finds | Published fiction runs at |
|---|---|---|
| `antithesis` | "It didn't do X. It did Y." | 2.9 to 5.8 per 10k |
| `notbut` | "not X, but Y" inside one sentence | 1.2 to 10.3 per 10k |
| `abstract` | paragraph ending on a bare abstract noun | 3.4 to 7.8% of paragraphs |
| `fancytag` | dialogue verbs that are not "said" | fewer than 10 in a novel |
| `filter` | "she felt / saw / watched / noticed" | under 45 per 10k |

## What the numbers did on a real book

One 55,795 word manuscript, measured before the rewrite and after:

| Metric | Before | After | Published band |
|---|---|---|---|
| antithesis per 10k | 27.4 | **11.8** | 2.9 to 5.8 |
| not-but per 10k | 4.5 | 4.5 | 1.2 to 10.3 |
| filter words per 10k | 47 | **42.1** | under 45 |
| paragraphs ending abstract | 11.0% | **4.3%** | 3.4 to 7.8 |
| non-"said" dialogue tags | 26 | **5** | under 10 |

Four of five metrics moved into the band. **Antithesis did not.** It fell by 57%
and is still roughly double the top of the published range.

I am leaving that number in this README rather than quietly rerunning until it
looked better, because it is the most useful thing here: the tic was so deep in
how I construct a sentence that measuring it, naming it, and spending weeks
hunting it only got me half way. That is what an unconscious habit actually
costs to remove.

## What it cannot see

This matters more than the feature list.

These tools measure **shape**. They cannot tell you whether a scene works,
whether a character is consistent, or whether the sentence you just "fixed" is
now worse. I broke prose I liked chasing a number, more than once, and had to
put it back.

Specific failure modes, all of which I hit:

- **Deliberate repetition reads as a tic.** A voice built on antithesis is a
  legitimate voice. The detector cannot tell craft from habit, and the fix for a
  high score is sometimes to keep it.
- **Short corpus samples lie.** A 3,500 word extract reports punctuation rates
  that are nothing like the book it came from.
- **The abstract-noun detector is a blunt instrument.** It flags a closed list of
  nouns at paragraph end. Plenty of hits are fine sentences.
- **Optimising toward a band is itself a way to sound generated.** The goal is to
  notice your defaults, not to hit a target. A draft tuned until every metric
  sits mid-band would be its own kind of dead.

Use it as a smoke detector. It tells you where to look. It has no opinion worth
having about what you find.

## Corpus

No book text ships with this repo. See `corpus/README.md` for how to build your
own comparison set and why the copyrighted ones stay on your machine.

## The book

The novel these were built for is *Hemolink*, a near-future science fiction
story about a blood implant that broadcasts emotion as a public signal. Which is
a book about a system reading something in you that you cannot perceive
yourself, and being right, and being right is exactly what makes it dangerous.

I did not notice until well after I had written both that I had built a small
version of the thing and pointed it at my own voice. It made the writing better.
It also made me uneasy. Both are true, and the gap between them is the whole
book.

## License

MIT.
