import os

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


def dfs_explore(start):
    visited = []

    def visit(place):
        visited.append(place)        
        for nxt in city[place]:
            if nxt not in visited:   
                visit(nxt)

    visit(start)
    return visited


def dfs_path(start, goal):
    stack = [(start, [start])]
    visited = []

    while stack:
        place, path = stack.pop()    

        if place in visited:
            continue
        visited.append(place)

        if place == goal:
            return path, visited

        for nxt in reversed(city[place]):
            if nxt not in visited:
                stack.append((nxt, path + [nxt]))

    return None, visited


visit_order = dfs_explore(START)
path, search_order = dfs_path(START, GOAL)

lines = ["Experiment 6: DFS Exploration of a Network", "=" * 42]
lines.append("Connected locations (DFS visit order): " + " -> ".join(visit_order))
lines.append("")

lines.append("DFS search order for goal {}: {}".format(GOAL, " -> ".join(search_order)))
lines.append("")

if path:
    lines.append("Path found by DFS: " + " -> ".join(path))
    lines.append("Number of roads on this path: {}".format(len(path) - 1))
    lines.append("Note: DFS does not always find the shortest path. BFS gives the shortest path.")
else:
    lines.append("No path found from {} to {}.".format(START, GOAL))

result = "\n".join(lines)
print(result)

with open(os.path.join(OUTPUT_DIR, "experiment6_output.txt"), "w") as file:
    file.write(result + "\n")
