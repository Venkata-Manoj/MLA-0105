import os
from collections import deque

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "outputs")
os.makedirs(OUTPUT_DIR, exist_ok=True)

WORLD = [
    "S.#..",
    ".#.#.",
    ".#...",
    "...#.",
    "#..#G",
]
SIZE = 5
START = (0, 0)
GOAL = (4, 4)

DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def is_wall(row, col):
    return WORLD[row][col] == "#"

def neighbours(cell):
    row, col = cell
    result = []
    for dr, dc in DIRECTIONS:
        nr, nc = row + dr, col + dc
        if 0 <= nr < SIZE and 0 <= nc < SIZE:
            result.append((nr, nc))
    return result


known = {}

def observe(cell):
    known[cell] = "free"
    for nb in neighbours(cell):
        if nb not in known: 
            known[nb] = "wall" if is_wall(*nb) else "free"


def plan(start, goal):
    queue = deque([start])
    parent = {start: None}

    while queue:
        cell = queue.popleft()

        if cell == goal:
            path = []
            while cell is not None:
                path.append(cell)
                cell = parent[cell]
            path.reverse()
            return path

        for nb in neighbours(cell):
            if nb not in parent and known.get(nb) != "wall":
                parent[nb] = cell
                queue.append(nb)

    return None

current = START
observe(current)
travelled = [current]
replans = 0
log = []

while current != GOAL:
    path = plan(current, GOAL)

    if path is None or len(path) < 2:
        log.append("Agent is stuck at {} with its current knowledge.".format(current))
        break

    nxt = path[1]
    current = nxt
    travelled.append(current)
    path = path[1:]     
    observe(current)      
    log.append("Move to {}".format(current))

    if current == GOAL:
        break

    blocked = False
    for cell in path:
        if known.get(cell) == "wall":
            blocked = True
            break

    if blocked:
        replans += 1
        log.append("New wall seen on the planned route. Replanning from {}...".format(current))
        path = plan(current, GOAL)

map_lines = ["Agent's final known map:"]
for row in range(SIZE):
    line = ""
    for col in range(SIZE):
        cell = (row, col)
        if cell not in known:
            line += "?"
        elif known[cell] == "wall":
            line += "#"
        else:
            line += "."
    map_lines.append(line)
map_lines.append("(. = known free, # = known wall, ? = never seen)")

lines = ["Experiment 7: Agent in a Partially Observable Grid"]
lines.append("=" * 52)
lines.append("Grid size = {}x{}, Start = {}, Goal = {}".format(SIZE, SIZE, START, GOAL))
lines.append("")
lines.append("Agent log:")
for entry in log:
    lines.append("  " + entry)
lines.append("")
lines.append("Cells travelled ({} steps):".format(len(travelled) - 1))
lines.append("  " + " -> ".join(str(c) for c in travelled))
lines.append("Times the agent saw a new wall and replanned: {}".format(replans))
lines.append("")
lines.extend(map_lines)

result = "\n".join(lines)
print(result)

with open(os.path.join(OUTPUT_DIR, "experiment7_output.txt"), "w") as file:
    file.write(result + "\n")
