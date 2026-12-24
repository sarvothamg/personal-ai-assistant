"""Standalone fictional offline personal lab."""
from datetime import date
def daily_plan(tasks, today, budget_minutes):
    """Prioritize pending tasks within a time budget, no fabricated completion."""
    if type(budget_minutes) is not int or budget_minutes<0: raise ValueError("invalid budget")
    today=date.fromisoformat(today)
    pending=[t for t in tasks if t["status"]=="pending"]
    if any(type(t["minutes"]) is not int or t["minutes"]<1 or type(t["priority"]) is not int for t in pending):
        raise ValueError("invalid task duration or priority")
    pending.sort(key=lambda t:(date.fromisoformat(t["due"])>today, t["priority"],t["due"],t["id"]))
    chosen=[]; deferred=[]; remaining=budget_minutes
    for task in pending:
        if task["minutes"]<=remaining:
            chosen.append(dict(task)); remaining-=task["minutes"]
        else: deferred.append(dict(task))
    return {"selected":chosen,"deferred":deferred,"minutes_remaining":remaining}
