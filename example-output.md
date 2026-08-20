# Example output

Real output from the manuscript these tools were built for. Numbers only, no
book text, so the copyrighted comparison titles are safe to name here.

## `compare.py`

```
                                BEFORE           AFTER          ORWELL       HEMINGWAY          GATSBY         GRISHAM
----------------------------------------------------------------------------------------------------------------------
words                           45,187          55,636         103,201          70,339          48,260           3,499
sentences                        6,890           5,600           6,626           7,091           3,466             194
mean len                           6.6             9.9            15.6             9.9            13.9            18.0
stdev len                          4.6             8.4            11.7             8.9            11.1            11.3
% <=5 words                       53.5            38.6            13.8            34.2            24.4             8.2
% >=36 words                       0.0             1.7             5.7             2.0             5.8             7.7
% trailing-elab                    9.2            15.6            23.1             8.0            14.9            32.0
commas/long sent                   2.1             2.0             2.2             2.0             1.2             2.1
% longs w/ 3+ commas              31.1            30.5            33.3            27.9            15.1            35.4
semicolons /10k                    0.7             3.1            16.8             3.4            12.2             5.7
% paras w/ dialogue                0.0            29.6             1.9             0.0            64.8             2.5
% paras end abstract               8.9            10.2             7.8             3.7             3.4             7.6
mean words/para                    8.9            25.7            81.5            22.6            31.8            44.3
% paras >150w                      0.0             0.0            18.0             2.0             1.1             2.5
```

Two things to notice, both of which are the tool being honest about its limits.

**The BEFORE column is partly an artifact.** Mean sentence length of 6.6 with
53.5% of sentences at five words or under is not a writing style, it is a
hard-wrapped source file being mis-split into sentences. Real signal and
formatting noise arrive in the same column and the tool cannot separate them.
Check that word count and mean length look plausible before trusting any row.

**Grisham's column is 3,499 words**, a set of publisher-posted chapter openings
rather than a novel. Its 32.0% trailing-elaboration and 18.0 mean length are
what chapter openings do, not what the book does. A short sample does not
average out, it distorts. This is why `corpus/README.md` sets a 20,000 word floor.

The genuinely useful reading here is the AFTER column sitting inside the range
the four published books describe on most rows, and the range being wide. Gatsby
and Hemingway disagree with each other about commas per long sentence by nearly
a factor of two. There is no single correct value for any of these.

## `tics.py`

```
===== TOTALS =====
  filter     235
  antithesis  66
  notbut      25
  abstract    24
  fancytag     5
```

Across 55,795 words, so per 10,000 words:

```
  filter      42.1     target under 45      PASS
  antithesis  11.8     human 2.9 to 5.8     FAIL, still roughly double
  notbut       4.5     human 1.2 to 10.3    PASS
  abstract     4.3     human 3.4 to 7.8     PASS
  fancytag     0.9     target under 1.8     PASS
```

Individual hits print with file and line number so you can edit against them:

```
  notbut  chapters/12.md:385  And this time, when it came, it would arrive not
                              as something clean but as something human.
```

That particular sentence stayed in. It is the last line of the book and the
construction is doing deliberate work. A failing metric is information, not an
instruction.
