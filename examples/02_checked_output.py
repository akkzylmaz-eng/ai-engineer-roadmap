"""Never let a model's reply into your program unchecked.

These are four replies to the same request. All four look fine in a chat
window. Only one of them is safe to save to a database.
"""
import json

CATEGORIES = {"billing", "delivery", "other"}

REPLIES = [
    '{"category": "billing", "urgent": true}',
    'Sure! Here is the JSON:\n{"category": "billing", "urgent": true}',
    '{"category": "payments", "urgent": true}',
    '{"category": "delivery", "urgent": "no"}',
]


def parse_ticket(text):
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        raise ValueError("not JSON") from None
    if not isinstance(data, dict):
        raise ValueError("not an object")
    if data.get("category") not in CATEGORIES:
        raise ValueError(f"unknown category {data.get('category')!r}")
    # "no" is a non-empty string, so `if ticket["urgent"]` would be true.
    if not isinstance(data.get("urgent"), bool):
        raise ValueError(f"urgent must be true or false, got {data.get('urgent')!r}")
    return data


if __name__ == "__main__":
    for number, reply in enumerate(REPLIES, 1):
        try:
            print(f"{number}. ok      ", parse_ticket(reply))
        except ValueError as error:
            print(f"{number}. rejected", error)
