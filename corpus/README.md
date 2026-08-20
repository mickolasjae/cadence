# Corpus

**No book text ships with this repo, deliberately.** Most of what you would want
to compare against is still in copyright, and a repo full of other people's
novels is both illegal and rude. You bring your own comparison set.

`.gitignore` excludes `corpus/*.txt`, so anything you drop here stays local.

## What makes a good comparison book

Pick books whose prose you would be happy to be mistaken for, in roughly your
genre and register. Four is plenty. You want the *band* between them, not a
single target, because the useful reading is "am I outside the range published
fiction occupies," not "am I close to Hemingway."

Length matters. Under about 20,000 words the punctuation rates get noisy and the
comparison stops meaning anything.

## Getting public domain text

These are US public domain and available from Project Gutenberg as plain text:

    curl -o corpus/gatsby.txt        https://www.gutenberg.org/files/64317/64317-0.txt
    curl -o corpus/hemingway_sun.txt https://www.gutenberg.org/cache/epub/67138/pg67138.txt

Verify the URLs, Gutenberg reorganises. Search gutenberg.org for the title and
take the "Plain Text UTF-8" link.

`compare.py` does a crude job of stripping Gutenberg header and footer
boilerplate. Check the word count it reports looks right for the book before you
trust any other number.

## Books still in copyright

If you want to compare against something modern, get the text legally: a
purchased ebook you convert for personal use, or the sample chapters publishers
post themselves. Keep it local. Do not commit it, and do not redistribute it.

Be aware that a short sample skews the punctuation metrics. A 3,500 word extract
of chapter openings will report an unrepresentatively high comma rate, because
chapter openings are not typical prose. The tool cannot tell the difference, so
you have to.
