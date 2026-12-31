import os
from collections import deque

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "outputs")
os.makedirs(OUTPUT_DIR, exist_ok=True)

JUG_A = 4
JUG_B = 3
GOAL = 2


def next_states(state):
    """Return a list of (next_state, action_name) pairs."""
    a, b = state
    pour_a_to_b = min(a, JUG_B - b)
    pour_b_to_a = min(b, JUG_A - a)

    return [
        ((JUG_A, b), "Fill Jug A to 4 gallons"),
        ((a, JUG_B), "Fill Jug B to 3 gallons"),
        ((0, b), "Empty Jug A"),
        ((a, 0), "Empty Jug B"),
        ((a - pour_a_to_b, b + pour_a_to_b), "Pour Jug A into Jug B"),
        ((a + pour_b_to_a, b - pour_b_to_a), "Pour Jug B into Jug A"),
    ]


def is_goal(state):
    a, b = state
    return a == GOAL or b == GOAL

def solve():
    start = (0, 0)
    queue = deque([start])
    parent = {start: None}
    action = {}

    while queue:
        state = queue.popleft()
        if is_goal(state):
            steps = []
            while parent[state] is not None:
                steps.append(action[state] + " -> state " + str(state))
                state = parent[state]
            steps.reverse()
            return steps

        for nxt, move in next_states(state):
            if nxt not in parent: 
                parent[nxt] = state
                action[nxt] = move
                queue.append(nxt)

    return []

steps = solve()

lines = ["Experiment 2: Water Jug Problem", "=" * 34]
lines.append("Jug A capacity = 4 gallons, Jug B capacity = 3 gallons, Goal = 2 gallons")
lines.append("")

if steps:
    lines.append("Solution found in {} steps:".format(len(steps)))
    lines.append("Start state (0, 0)")
    for number, step in enumerate(steps, start=1):
        lines.append("{}. {}".format(number, step))
else:
    lines.append("No solution found.")

result = "\n".join(lines)
print(result)

with open(os.path.join(OUTPUT_DIR, "experiment2_output.txt"), "w") as file:
    file.write(result + "\n")
