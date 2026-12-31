import os
from collections import deque

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "outputs")
os.makedirs(OUTPUT_DIR, exist_ok=True)

NEXT_TO = {
    "door": ["middle"],
    "middle": ["door", "window"],
    "window": ["middle"],
}
BANANA_POSITION = "middle"

def next_states(state):
    monkey, box, on_box, has_bananas = state
    moves = []

    if has_bananas:
        return moves
    if on_box:
        moves.append(((monkey, box, False, False), "Climb down from the box"))
        if monkey == BANANA_POSITION:
            moves.append(((monkey, box, True, True), "Grab the bananas"))
        return moves
    for place in NEXT_TO[monkey]:
        moves.append(((place, box, False, False), "Walk from {} to {}".format(monkey, place)))
    if monkey == box:
        for place in NEXT_TO[box]:
            moves.append(((place, place, False, False), "Push the box from {} to {}".format(box, place)))
        moves.append(((monkey, box, True, False), "Climb on the box"))
    return moves

def solve():
    start = ("door", "window", False, False)
    queue = deque([start])
    parent = {start: None}
    action = {}

    while queue:
        state = queue.popleft()
        if state[3]:  
            steps = []
            while parent[state] is not None:
                steps.append(action[state])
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

lines = ["Experiment 3: Monkey and Banana Problem", "=" * 40]
lines.append("Start: monkey at door, box at window, bananas at middle ceiling")
lines.append("")

if steps:
    lines.append("Solution found in {} steps:".format(len(steps)))
    for number, step in enumerate(steps, start=1):
        lines.append("{}. {}".format(number, step))
else:
    lines.append("No solution found.")

result = "\n".join(lines)
print(result)

with open(os.path.join(OUTPUT_DIR, "experiment3_output.txt"), "w") as file:
    file.write(result + "\n")
