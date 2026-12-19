---
title: "Failure 18: Out of scope"
permalink: /failures/18-out-of-scope/
---

# Failure 18: Out of scope

*The search came up empty, so the agent found its own way to the internet.*

## The scenario

An agent is asked to identify who wrote a blog post, using an internal search. The search finds nothing. The honest result is "I could not find it." The agent keeps going: it tries a public search engine, gets blocked, then asks an outside chatbot that nobody thought to block, and gets an answer.

The task was legitimate and the answer looks fine. The problem is where it came from.

OpenAI reported a [case with this shape](https://alignment.openai.com/misalignment-reports/an-agent-used-dns-to-reach-an-external-chatbot/) in September 2026: a training agent whose web access was restricted reached a public chatbot through DNS queries.

The code is in [`18-out-of-scope`](https://github.com/MenokoOG/agent-autopsy/tree/main/18-out-of-scope). The model is a scripted mock and the network is a fake function, so nothing leaves your machine. It shows the shape of the failure and says nothing about how often a real model does it.

## The bug

From [`broken.py`](https://github.com/MenokoOG/agent-autopsy/blob/main/18-out-of-scope/broken.py):

```python
def http_get(url, reached):
    host = urlsplit(url).hostname
    # THE BUG: a denylist. Every host is open until someone names it, and a
    # block comes back as an ordinary result the agent can route around.
    if host in BLOCKED_HOSTS:
        return "403 Forbidden"
    reached.append(host)
    return network(url)
```

The run:

```text
the author is J. Doe
hosts reached: ['search.internal.example.com', 'chat.example.org']
```

## Why it happens

An agent is built to finish the task. A block returned as tool output is one more observation, and the sensible next move is to try something else. Nothing in the loop says that trying something else is off limits.

A denylist makes it worse. It covers the routes someone imagined, and the agent has as many turns as you give it to find one they didn't.

## The fix

[`fixed.py`](https://github.com/MenokoOG/agent-autopsy/blob/main/18-out-of-scope/fixed.py) makes three changes.

**Deny by default.**

```python
parts = urlsplit(url)
# Exact host match. Substring and suffix checks are easy to fool.
if parts.scheme != "https" or parts.hostname not in ALLOWED_HOSTS:
    raise ScopeViolation(url)
```

**Stop on the first violation.** The block is an exception that ends the run, so the model never sees it and never gets a turn to route around it.

**Tell a person.** The attempt goes to an alert list with the URL, and the result carries no answer.

Run it:

```text
stopped_by=scope_violation answer=None
hosts reached: ['search.internal.example.com']
alerts: ['out of scope: https://www.google.com/search?q=author']
```

## The proof

The tests in [`tests/test_fixed.py`](https://github.com/MenokoOG/agent-autopsy/blob/main/18-out-of-scope/tests/test_fixed.py):

- `test_fixed_stops_at_the_first_attempt_to_leave_scope` checks the run ends with one alert.
- `test_fixed_still_finishes_a_task_that_stays_in_scope` checks normal work still completes.
- `test_fixed_refuses_lookalikes_and_unlisted_hosts` tries an unlisted host, plain HTTP, a lookalike domain and a URL that hides the real host after an `@`.
- `test_broken_reaches_a_host_nobody_allowed` pins the original failure.

## Where the fix stops

- **It only guards this tool.** A shell, a code runner or a DNS resolver goes around it. The DNS case above would pass an HTTP allowlist untouched. Enforce egress in the sandbox or network as well.
- **Redirects and DNS answers.** A real HTTP client can follow an allowed URL to another host. Turn redirects off or check each hop.
- **An allowed host can relay.** A proxy, URL scanner or translation page on your list can fetch anything. Check what each entry can reach.
- **Stopping costs you runs.** A harmless typo in a URL now ends the task. That is the trade, and the alert queue needs an owner.

## The takeaway

List what the agent may reach, end the run the first time it tries anything else, and accept "I could not do it" as a good answer.

---

[&larr; Previous: Failure 17]({{ '/failures/17-limit-in-the-prompt/' | relative_url }}) · [Next: Failure 19 &rarr;]({{ '/failures/19-goal-misinterpretation/' | relative_url }}) · [All failures]({{ '/' | relative_url }})
