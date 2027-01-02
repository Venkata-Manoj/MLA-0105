import os
import heapq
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


def astar(start, goal):
    open_list = [(h[start], start)]
    g_score = {start: 0}
    parent = {start: None}
    while open_list:
        f, node = heapq.heappop(open_list)
        if node == goal:
            path = []
            while node is not None:
                path.append(node)
                node = parent[node]
            path.reverse()
            return path
        for nxt in city[node]:
            tentative = g_score[node] + 1
            if tentative < g_score.get(nxt, float("inf")):
                g_score[nxt] = tentative
                parent[nxt] = node
                heapq.heappush(open_list, (tentative + h[nxt], nxt))
    return None


path = astar(START, GOAL)

lines = ["Experiment 10: A* Search", "=" * 40]
lines.append("City roads: " + str(city))
lines.append("Start = {}, Goal = {}".format(START, GOAL))
lines.append("")
if path:
    lines.append("A* route: " + " -> ".join(path))
    lines.append("Number of roads (steps): {}".format(len(path) - 1))
else:
    lines.append("No path found from {} to {}.".format(START, GOAL))

result = "\n".join(lines)
print(result)

with open(os.path.join(OUTPUT_DIR, "experiment10_output.txt"), "w") as file:
    file.write(result + "\n")
