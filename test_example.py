"""Check the recorded example and a changed buyer condition. No network access."""

from example import sample, summarize


def test_example():
    data = sample()
    out = summarize(data)
    assert out["shortlist"][0]["product"] == "stickers"
    assert "tote" in out["blocked"]
    assert summarize(data, budget=1000)["next"] == "revise brief"
    for item in data[0]["candidates"]:
        item["requiresSizes"] = True
    assert summarize(data)["shortlist"] == []


if __name__ == "__main__":
    test_example()
    print("Checks passed.")
