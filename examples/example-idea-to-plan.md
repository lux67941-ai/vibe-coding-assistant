# Worked example: idea to plan

## Idea

> Build a tiny CLI that takes a text file and prints the 5 most frequent words.

## Clarified scope

- User: someone with a text file on disk.
- Input: one text file path.
- Output: the 5 most frequent words, with counts, printed to the terminal.
- Out of scope: PDF files, web pages, stop-word lists, and charts.

## Plan

1. Read the file and split it into words, lowercased, ignoring punctuation.
2. Count the words and sort by frequency.
3. Print the top 5 with counts.
4. Handle a missing file with a clear error message.
5. Test with a small sample file and an empty file.

## Code outline

```python
# wordcount.py
import collections
import pathlib
import sys

def top_words(path, n=5):
    text = pathlib.Path(path).read_text(encoding="utf-8").lower()
    words = [w.strip(".,!?;:\"'()[]") for w in text.split()]
    words = [w for w in words if w]
    return collections.Counter(words).most_common(n)

if __name__ == "__main__":
    for word, count in top_words(sys.argv[1]):
        print(f"{word}: {count}")
```

## Test checklist

- [ ] Run on a sample file with known repeated words, and check the top 5 match by hand.
- [ ] Run on an empty file, and check it prints nothing instead of crashing.
- [ ] Run with a missing file, and check it shows a clear error.
- [ ] Still untested: very large files, and non-UTF-8 files.
