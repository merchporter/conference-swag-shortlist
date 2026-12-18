# Shortlist conference giveaways without collecting apparel sizes

A conference team needs 80 giveaways sent to one US office. The event lead has $600 before tax and no attendee size list. The original idea is a tote. What if that choice exceeds the budget?

[MerchPorter](https://merchporter.com/) can return an ordered set of candidates with reasons, budget gaps and blockers. This script gives the event lead a shortlist and explains which idea would need a decision.

## Try this with an agent

> Look for one-size giveaways for 80 guests at ZIP 10001. Limit the plan to $600 delivered before tax. Keep the original tote in the comparison and ask before switching products.

## How it works

Use [product recommendations](https://merchporter.com/docs#recommendations) with the `conference-swag` template. The [workflow API](https://merchporter.com/v1/workflows/openapi.json) takes a group budget in integer cents.

- Set `sizing` to `one-size` and `priority` to `value`. This is a constraint on the result, even when the service also returns blocked options for comparison.
- Check `requiresSizes`, `blockers` and the total on each candidate. Preserve the service's ordering among the remaining options.
- For an actual event include the required arrival date. This sample intentionally has no deadline. Ask the venue when it can receive parcels.

## Run the example

Python 3.10 or later, standard library only. From the repository directory run the following commands.

```sh
python example.py
python test_example.py
```

The recorded estimate for stickers was $287.30. The tote came to $771.30, a $171.30 gap. A sticker is a change to the event plan. Present it for review and leave the tote selection alone. Live prices and availability can change.

## Reproduce the request

Run `python example.py --live` to send the fixed example below to `merchporter.com`. The default run reads `fixtures.json` offline. The live example requires no API key and makes no purchase.

```text
POST /v1/workflows/recommendations
{
  "template": "conference-swag",
  "people": 80,
  "zip": "10001",
  "delivery": "office",
  "sizing": "one-size",
  "priority": "value",
  "budgetCents": 60000
}
```

The [conference planning guide](https://merchporter.com/guides/conference-swag-bags) covers packing. If attendees will receive a follow-up package at home, compare [one drop with separate parcels](https://github.com/merchporter/welcome-kit-shipping) first.

---

Published by MerchPorter · Agent examples · 07 / 10 · API sample checked December 18, 2026. Offline data is illustrative.
