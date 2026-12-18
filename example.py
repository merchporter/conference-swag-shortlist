"""Shortlist conference giveaways without collecting apparel sizes."""

import argparse
import json
from pathlib import Path
from urllib.request import Request, urlopen

REQUESTS = [
    [
        "/v1/workflows/recommendations",
        {
            "template": "conference-swag",
            "people": 80,
            "zip": "10001",
            "delivery": "office",
            "sizing": "one-size",
            "priority": "value",
            "budgetCents": 60000
        }
    ]
]


def summarize(responses, budget=60000):
    result, = responses
    if result["currency"] != "USD" or result["taxIncluded"] is not False:
        raise ValueError("Expected US pre-tax planning amounts")
    choices, excluded = [], {}
    for option in result["candidates"]:
        sku = option["product"]
        cents = option["totalCents"]
        reasons = list(option["blockers"])
        if option["requiresSizes"] is not False:
            reasons.append("Size collection required")
        if type(cents) is not int or cents < 0 or cents > budget:
            reasons.append("Check group budget")
        if reasons:
            excluded[sku] = reasons
        else:
            choices.append({"product": sku, "total_cents": cents})
    return {"original": result["original"], "shortlist": choices,
            "blocked": excluded, "next": "buyer review" if choices else "revise brief"}


def fetch(path, body):
    """Call a fixed public planning route, without sending local files."""
    payload = None if body is None else json.dumps(body).encode("utf-8")
    headers = {"Accept": "application/json, text/event-stream",
               "User-Agent": "MerchPorter-Examples/1.0"}
    if body is not None:
        headers["Content-Type"] = "application/json"
    request = Request("https://merchporter.com" + path, data=payload, headers=headers)
    with urlopen(request, timeout=25) as response:
        return json.load(response)


def sample():
    return json.loads(Path(__file__).with_name("fixtures.json").read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="use the fixed public example")
    args = parser.parse_args()
    try:
        data = [fetch(path, payload) for path, payload in REQUESTS] if args.live else sample()
        answer = summarize(data)
    except (ValueError, TypeError, OSError, KeyError, IndexError) as exc:
        parser.exit(1, f"Cannot evaluate the planning response ({type(exc).__name__}). Check the API schema or use the offline example.\n")
    print(json.dumps(answer, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
