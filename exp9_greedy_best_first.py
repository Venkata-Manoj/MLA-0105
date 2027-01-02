import os
from collections import deque

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "outputs")
os.makedirs(OUTPUT_DIR, exist_ok=True)

city = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "F"],
    "D": ["B", "G"],
    "E": ["B", "F"],
    "F": ["C", "E", "G"],
    "G": ["D", "F"],
}
START = "A"
GOAL = "G"


def distances_to_goal():
    dist = {GOAL: 0}
    queue = deque([GOAL])
    while queue:
        node = queue.popleft()
        for nxt in city[node]:
            if nxt not in dist:
                dist[nxt] = dist[node] + 1
                queue.append(nxt)
    return dist


h = distances_to_goal()

route = [START]
seen = {START}
current = START
while current != GOAL:
    best = None
    for nxt in city[current]:
        if nxt not in seen and (best is None or h[nxt] < h[best]):
            best = nxt
    if best is None:
        break
    route.append(best)
    seen.add(best)
    current = best

lines = ["Experiment 9: Greedy Best-First Search", "=" * 48]
lines.append("City roads: " + str(city))
lines.append("Start = {}, Goal = {}".format(START, GOAL))
lines.append("")
lines.append("Greedy route: " + " -> ".join(route))
lines.append("Number of roads (steps): {}".format(max(0, len(route) - 1)))

result = "\n".join(lines)
print(result)

with open(os.path.join(OUTPUT_DIR, "experiment9_output.txt"), "w") as file:
    file.write(result + "\n")
