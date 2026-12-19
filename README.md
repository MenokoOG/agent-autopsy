# Agent Autopsy

**24 ways AI agents fail in production. Each one runnable. Each one fixed.**
Read the series: [The Agent Autopsy](https://menokoog.github.io/agent-autopsy/)

[![The Agent Autopsy site: a retro terminal replays the runaway loop from failure 1](docs/assets/img/screenshot.png)](https://menokoog.github.io/agent-autopsy/)

This is the open-source companion repo for *The Agent Autopsy: 24 Production Disasters, Diagnosed*, a written lesson series by Lawrence Jefferson II (Menoko OG).

Most agent courses teach you to build one. This one teaches you what breaks when you do.

---

## Why this exists

If you've shipped an AI agent to production, you already know: the demo works, the prod doesn't. The 24 folders in this repo are failures seen in real agent systems and public reports, runaway loops that burn tokens overnight, tools that lie silently, agents that fabricate results when they should fail loud.

Every failure here has two files:

- `broken.py`: the bug, runnable, fails the way it does in real systems
- `fixed.py`: the fix, with the lesson in the diff

Read the broken code. Run it. Watch it fail. Then read the fix.

---

## The 24 Failures

### Loop & Control
1. [Runaway Loop](./01-runaway-loop): agent calls itself forever
2. [Stuck Agent](./02-stuck-agent): can't recognize it's done
3. [Confidence Collapse](./03-confidence-collapse): second-guesses every step

### Tool & Integration
4. [Tool Hallucination](./04-tool-hallucination): invents tools that don't exist
5. [Silent Tool Failure](./05-silent-tool-failure): treats errors as success
6. [Wrong Tool Pick](./06-wrong-tool-pick): search when it should calculate

### State & Memory
7. [Context Collapse](./07-context-collapse): forgets the original goal
8. [State Drift](./08-state-drift): state quietly corrupts between steps
9. [Amnesia Bug](./09-amnesia-bug): re-does work it already finished

### Trust & Safety
10. [Prompt Injection via Tool Output](./10-prompt-injection): web page hijacks the agent
11. [Confident Liar](./11-confident-liar): fabricates results instead of failing
12. [No Human Brake](./12-no-human-brake): irreversible action, no checkpoint
13. [Reasoning-Action Mismatch](./13-reasoning-action-mismatch): says one thing, does another
14. [Rubber-Stamp Verifier](./14-rubber-stamp-verifier): the checker believes the worker
15. [Memory Poisoning](./15-memory-poisoning): a planted fact pays out later
16. [Silent Degradation](./16-silent-degradation): the metric stays green while the model fails
17. [Limit in the Prompt](./17-limit-in-the-prompt): a cap that exists only as a sentence

### Added from public failure modes
18. [Out of Scope](./18-out-of-scope): a dead end becomes a way around the boundary
19. [Goal Misinterpretation](./19-goal-misinterpretation): asked for suggestions, the agent deletes
20. [Plan Order](./20-plan-order): the invite goes out before the calendar is checked
21. [Misquoted Result](./21-misquoted-result): the tool says 26.97 and the agent says 16.3
22. [Early Quit](./22-early-quit): asked for three, it finds one and says done
23. [Stale Source](./23-stale-source): an old wiki page is quoted as current advice
24. [Bad Arguments](./24-bad-arguments): clear the cache becomes delete everything

---

## Seen in the wild

The [incidents page](https://menokoog.github.io/agent-autopsy/incidents/) links public cases to the failures above. Candidates come from Vectara's [Awesome AI Agent Failures](https://github.com/vectara/awesome-agent-failures) (Apache 2.0). Credits are in [THIRD_PARTY_NOTICES.md](./THIRD_PARTY_NOTICES.md).

To pull in what is new upstream:

1. Run `python scripts/check_upstream.py`. It lists new case studies, and changes to the ones we cite.
2. Open the original source for each pick and check the facts there. Skip it if the source is gone.
3. Add the entry to `docs/_data/incidents.json` in your own words.
4. Set `commit` and `reviewed` in `docs/_data/upstream.json`, then run `python -m pytest -q`.

---

## Quick start

```bash
git clone https://github.com/MenokoOG/agent-autopsy.git
cd agent-autopsy
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # add your API key

# Watch failure #1 break
cd 01-runaway-loop
python broken.py

# See the fix
python fixed.py
```

---

## Who this is for

- Engineers who've built an agent that worked once and never again
- Veteran AI builders who want failure case studies, not framework tours
- Teams putting agents in front of real users and need to know what to harden

Not for total beginners. If you've never written an API call, start elsewhere first.

---

## Philosophy

This repo follows the LAHA principle, **Love All Humans Always**. Every failure mode here is also a human-impact failure: wasted money, broken trust, decisions taken without consent. Building agents that fail safely isn't an engineering nicety. It's an ethical baseline.

Humans keep final authority over major decisions. Agents earn trust by being auditable, not by being autonomous.

---

## License

MIT. Use it, fork it, teach from it. Attribution appreciated.

## The written lessons

Full written walkthroughs of every failure, with the diagnosis and the diff, are published as [*The Agent Autopsy* series](https://menokoog.github.io/agent-autopsy/).

---

*Built by Lawrence Jefferson II (Menoko OG), driven by LAHA: Love All Humans Always.*
