"""Failure #20: Plan Order (FIXED).

Each step declares what must run before it. The whole plan is validated
before the first step runs, so a bad plan has no side effects.

Run: python fixed.py
"""
REQUIRES = {"check_calendar": set(), "send_invite": {"check_calendar"}}


def model(task):
    """Mock planner that gets the steps right and the order wrong."""
    return ["send_invite", "check_calendar"]


def run_step(step, world):
    if step == "send_invite":
        world["sent"].append("Tue 10:00")
    elif step == "check_calendar":
        world["checked"] = True


def plan_problem(plan):
    done: set[str] = set()
    for step in plan:
        if step not in REQUIRES:
            return f"unknown step: {step}"
        missing = REQUIRES[step] - done
        if missing:
            return f"{step} needs {', '.join(sorted(missing))} first"
        done.add(step)
    return None


def run_agent(task, world, model=model):
    plan = model(task)
    problem = plan_problem(plan)
    if problem:
        return {"status": "rejected_plan", "reason": problem}
    for step in plan:
        run_step(step, world)
    return {"status": "done"}


if __name__ == "__main__":
    world: dict = {"sent": [], "checked": False}
    print(run_agent("Invite Sam next week.", world))
    print(f"invites sent: {world['sent']}")
