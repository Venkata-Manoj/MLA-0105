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


def bfs(start, goal):
    queue = deque([start])
    parent = {start: None}
    visited_order = []

    while queue:
        place = queue.popleft()
        visited_order.append(place)

        if place == goal:
            path = []
            while place is not None:
                path.append(place)
                place = parent[place]
            path.reverse()
            return path, visited_order

        for nxt in city[place]:
            if nxt not in parent:
                parent[nxt] = place
                queue.append(nxt)

    return None, visited_order


path, visited_order = bfs(START, GOAL)

lines = ["Experiment 5: BFS Shortest Path in a City Network", "=" * 50]
lines.append("City roads: " + str(city))
lines.append("Start = {}, Goal = {}".format(START, GOAL))
lines.append("")

lines.append("Locations visited in BFS order: " + " -> ".join(visited_order))
lines.append("")

if path:
    lines.append("Shortest path: " + " -> ".join(path))
    lines.append("Number of roads (steps): {}".format(len(path) - 1))
else:
    lines.append("No path found from {} to {}.".format(START, GOAL))

result = "\n".join(lines)
print(result)

with open(os.path.join(OUTPUT_DIR, "experiment5_output.txt"), "w") as file:
    file.write(result + "\n")
