---
title: "Failure 23: Stale source"
permalink: /failures/23-stale-source/
---

# Failure 23: Stale source

*Search ranked a page from 2023 first, and the agent quoted it as current.*

## The scenario

An engineer asks how to deploy. Retrieval returns an old page at the top because its wording matches best. The agent repeats it with confidence, and the engineer follows it.

The code is in [`23-stale-source`](https://github.com/MenokoOG/agent-autopsy/tree/main/23-stale-source). The model is a scripted mock, so it shows the shape of the failure and says nothing about how often a real model does it.

## The bug

From [`broken.py`](https://github.com/MenokoOG/agent-autopsy/blob/main/23-stale-source/broken.py):

```python
def run_agent(question):
    # THE BUG: the top hit is treated as true. Ranking measures how well the
    # text matches the question, and says nothing about whether it is current.
    return search(question)[0]["text"]
```

The run:

```text
Deploy by copying files to the server.
```

## Why it happens

Retrieval ranks by relevance. Age, ownership and whether a page was replaced are separate facts, and an agent that never looks at them cannot use them.

## The fix

[`fixed.py`](https://github.com/MenokoOG/agent-autopsy/blob/main/23-stale-source/fixed.py):

```python
def run_agent(question, today, find=search):
    current = [d for d in find(question)
               if d.get("updated") and (today - d["updated"]).days <= MAX_AGE_DAYS]
    if not current:
        return "No current source. Ask the owning team."
    best = max(current, key=lambda d: d["updated"])
    return f"{best['text']} (source updated {best['updated']})"
```

**Require a date.** Undated documents are not used.

**Set a maximum age.** Old pages drop out before the model sees them.

**Show the date.** The reader can judge the answer.

Run it:

```text
Deploy through the pipeline only. (source updated 2026-11-02)
```

## The proof

The tests in [`tests/test_fixed.py`](https://github.com/MenokoOG/agent-autopsy/blob/main/23-stale-source/tests/test_fixed.py):

- `test_fixed_skips_the_old_top_hit_and_shows_the_date`
- `test_fixed_says_so_when_nothing_is_current`
- `test_fixed_ignores_an_undated_document`
- `test_broken_quotes_the_old_page`

## Where the fix stops

- **Recent is not correct.** A new page can be wrong. High-risk answers need an owned source of truth.
- **Some old documents are still right.** Pick the age limit per document type.
- **Edit dates lie.** A typo fix refreshes the date. A reviewed-on field is better.

## The takeaway

Filter sources by age before the agent reads them, and show the reader the date.

---

[&larr; Previous: Failure 22]({{ '/failures/22-early-quit/' | relative_url }}) · [Next: Failure 24 &rarr;]({{ '/failures/24-bad-arguments/' | relative_url }}) · [All failures]({{ '/' | relative_url }})
