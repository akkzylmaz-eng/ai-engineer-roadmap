"""An agent is a loop. The part worth writing carefully is how it stops.

The "model" here is a script that keeps asking for the same broken tool,
which is what a real model does when nobody tells it why the tool failed.
"""

MAX_STEPS = 6
MAX_SAME_FAILURE = 2


def stock_tool(item):
    raise ConnectionError("stock service is down")


def price_tool(item):
    return {"lamp": 40, "desk": 180}[item]


TOOLS = {"stock": stock_tool, "price": price_tool}


def stubborn_model(history):
    """Asks for the price once, then for the stock again and again."""
    return ("price", "lamp") if not history else ("stock", "lamp")


def run(model):
    history, failures = [], {}
    for step in range(1, MAX_STEPS + 1):
        request = model(history)
        if request is None:
            return "finished", history
        name, argument = request
        try:
            result = TOOLS[name](argument)
        except Exception as error:
            # The error goes into the history, so the model can react to it.
            result = f"error: {error}"
            failures[request] = failures.get(request, 0) + 1
        history.append((name, argument, result))
        print(f"  step {step}: {name}({argument}) -> {result}")
        if failures.get(request, 0) >= MAX_SAME_FAILURE:
            return f"stopped: {name} failed {MAX_SAME_FAILURE} times", history
    return "stopped: step limit", history


if __name__ == "__main__":
    print("Result:", run(stubborn_model)[0])
