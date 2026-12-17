"""A model call that survives a bad day.

The fake provider fails the way real ones do: it is rate limited, then it
times out, then it answers. A bad request is different, because sending it
again can never help.
"""
import random
import time


class RateLimited(Exception): ...
class BadRequest(Exception): ...


def fake_provider(replies):
    """Returns a function that plays back a list of replies and errors."""
    queue = iter(replies)

    def call(prompt):
        reply = next(queue)
        if isinstance(reply, Exception):
            raise reply
        return reply

    return call


def call_with_retry(call, prompt, attempts=4, base_delay=0.1):
    for attempt in range(1, attempts + 1):
        try:
            return call(prompt)
        except (RateLimited, TimeoutError) as error:
            if attempt == attempts:
                raise
            # Double the wait each time. The random part stops a hundred
            # clients from all coming back in the same second.
            delay = base_delay * 2 ** (attempt - 1) * random.uniform(0.5, 1.5)
            print(f"  attempt {attempt}: {type(error).__name__}, waiting")
            time.sleep(delay)


if __name__ == "__main__":
    print("Temporary errors:")
    flaky = fake_provider([RateLimited(), TimeoutError(), "Paris"])
    print("  answer:", call_with_retry(flaky, "Capital of France?"))

    print("Bad request:")
    broken = fake_provider([BadRequest("prompt is too long")])
    try:
        call_with_retry(broken, "...")
    except BadRequest as error:
        print("  stopped at once:", error)
