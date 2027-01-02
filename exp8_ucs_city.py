import os
import heapq

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "outputs")
os.makedirs(OUTPUT_DIR, exist_ok=True)

roads = {
    "A": {"B": 4, "C": 2},
    "B": {"D": 5, "E": 10},
    "C": {"E": 3},
    "D": {"F": 11},
    "E": {"D": 4, "F": 6},
    "F": {},
}

START = "A"
GOAL = "F"


def ucs(start, goal):
    queue = [(0, start, [start])]
    best_cost = {start: 0}  
    expand_order = []

    while queue:
        cost, city, path = heapq.heappop(queue)

        if cost > best_cost.get(city, float("inf")):
            continue

        expand_order.append((city, cost))

        if city == goal:
            return path, cost, expand_order

        for neighbour, road_cost in roads[city].items():
            new_cost = cost + road_cost
            if new_cost < best_cost.get(neighbour, float("inf")):
                best_cost[neighbour] = new_cost
                heapq.heappush(queue, (new_cost, neighbour, path + [neighbour]))

    return None, None, expand_order


path, total_cost, expand_order = ucs(START, GOAL)

lines = ["Experiment 8: Uniform Cost Search Minimum-Cost Route", "=" * 54]
lines.append("Weighted roads: " + str(roads))
lines.append("Start = {}, Goal = {}".format(START, GOAL))
lines.append("")

lines.append("Cities expanded in cost order:")
for city, cost in expand_order:
    lines.append("  {} (cost {})".format(city, cost))
lines.append("")

if path:
    lines.append("Minimum-cost route: " + " -> ".join(path))
    lines.append("Total cost: {}".format(total_cost))
else:
    lines.append("No route found from {} to {}.".format(START, GOAL))

result = "\n".join(lines)
print(result)

with open(os.path.join(OUTPUT_DIR, "experiment8_output.txt"), "w") as file:
    file.write(result + "\n")
