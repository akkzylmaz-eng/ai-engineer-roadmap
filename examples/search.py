"""Word search over examples/docs. Small on purpose, so you can read it all.

It scores a line by the words it shares with the question. Rare words count
for more. It knows nothing about meaning, and 03_evals.py shows what that
costs.
"""
import math
import re
from pathlib import Path

DOCS = Path(__file__).parent / "docs"
STOP = set("a an and are be by can do does for from how i in is it my of on or "
           "the to we what when which will with you your".split())


def words(text):
    return {w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP}


def load_lines():
    lines = []
    for path in sorted(DOCS.glob("*.md")):
        title, *body = path.read_text(encoding="utf-8").splitlines()
        lines += [(path.name, line, words(title + " " + line)) for line in body if line]
    return lines


LINES = load_lines()


def search(question, min_score=1.5):
    """Returns (file, line), or None when nothing is close enough."""
    best, best_score = None, 0.0
    for name, line, line_words in LINES:
        score = 0.0
        for word in words(question) & line_words:
            seen_in = sum(word in other for _, _, other in LINES)
            score += math.log(len(LINES) / seen_in)
        if score > best_score:
            best, best_score = (name, line), score
    return best if best_score >= min_score else None
