"""A test set, a score, and the failures printed where you can read them.

Run it, change min_score in search.py, run it again. That loop is most of
what "evaluation" means in practice.
"""
from search import search

# (question, words the right line must contain). None means the documents do
# not answer it, so the right behaviour is to find nothing.
CASES = [
    ("How many days do I have to return an item?", "30 days"),
    ("When does the refund reach my card?", "5 business days"),
    ("Can I get a refund for sale items?", "not refunded"),
    ("How much does standard shipping cost?", "4 euros"),
    ("Which countries do you ship to?", "EU countries"),
    ("How long is the warranty on electronics?", "2 year"),
    ("My phone fell in the pool, will you fix it?", "Water damage"),
    ("How do I send something back?", "30 days"),
    ("Do you sell gift cards?", None),
    ("What are your opening hours?", None),
]


def run():
    failures = []
    for question, expected in CASES:
        found = search(question)
        correct = found is None if expected is None else bool(found and expected in found[1])
        if not correct:
            failures.append((question, expected, found))
    return len(CASES) - len(failures), failures


if __name__ == "__main__":
    score, failures = run()
    print(f"score: {score}/{len(CASES)}")
    for question, expected, found in failures:
        print(f"\n  question: {question}")
        print(f"  expected: {expected or 'nothing'}")
        print(f"  got:      {found[1] if found else 'nothing'}")
