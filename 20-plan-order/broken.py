"""Failure #20: Plan Order (BROKEN).

"Find a time for me and Sam and send the invite." The plan sends the invite
first and checks the calendar afterwards.

Run: python broken.py
"""


def model(task):
    """Mock planner that gets the steps right and the order wrong."""
    return ["send_invite", "check_calendar"]


def run_step(step, world):
    if step == "send_invite":
        world["sent"].append("Tue 10:00")
    elif step == "check_calendar":
        world["checked"] = True


def run_agent(task, world, model=model):
    # THE BUG: the plan runs as written. Nothing knows that one step depends
    # on another, so the mistake is found after it has happened.
    for step in model(task):
        run_step(step, world)
    return {"status": "done"}


if __name__ == "__main__":
    world: dict = {"sent": [], "checked": False}
    print(run_agent("Invite Sam next week.", world))
    print(f"invites sent before anyone checked: {world['sent']}")
