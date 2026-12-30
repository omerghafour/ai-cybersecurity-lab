"""Synthetic events in chronological order, times in seconds."""
from collections import defaultdict, deque

def detect(events):
    failures = defaultdict(deque)
    for second, account, outcome in events:
        history = failures[account]
        while history and second - history[0] > 300:
            history.popleft()
        if outcome == "failure":
            history.append(second)
        elif outcome == "success":
            if len(history) >= 5:
                yield account, second, list(history)
            history.clear()

if __name__ == "__main__":
    events = [(0,"sam","failure"), (10,"lee","failure"), (20,"lee","success"),
              (30,"sam","failure"), (60,"sam","failure"), (90,"sam","failure"),
              (120,"sam","failure"), (150,"sam","success")]
    print("## Synthetic login review")
    for account, second, evidence in detect(events):
        print(f"- Review **{account}** — success at {second}s after failures at {evidence} seconds.")
