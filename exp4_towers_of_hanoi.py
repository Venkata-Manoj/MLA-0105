import os

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "outputs")
os.makedirs(OUTPUT_DIR, exist_ok=True)

NUMBER_OF_DISKS = 3
lines = []


def hanoi(number, source, target, helper, pegs, moves):
    if number == 1:
        move_disk(source, target, pegs, moves)
        return
    hanoi(number - 1, source, helper, target, pegs, moves)
    move_disk(source, target, pegs, moves)
    hanoi(number - 1, helper, target, source, pegs, moves)

def move_disk(source, target, pegs, moves):
    disk = pegs[source].pop()
    if pegs[target] and pegs[target][-1] < disk:
        raise ValueError("Invalid move: big disk on small disk")
    pegs[target].append(disk)
    moves.append("Move disk {} from {} to {}".format(disk, source, target))

pegs = {"A": list(range(NUMBER_OF_DISKS, 0, -1)), "B": [], "C": []}
moves = []

lines.append("Experiment 4: Towers of Hanoi")
lines.append("=" * 31)
lines.append("Disks = {}, Towers = A, B, C".format(NUMBER_OF_DISKS))
lines.append("Start: A={}, B={}, C={}".format(pegs["A"], pegs["B"], pegs["C"]))
lines.append("")

hanoi(NUMBER_OF_DISKS, "A", "C", "B", pegs, moves)

lines.append("Moves ({} total):".format(len(moves)))
for number, move in enumerate(moves, start=1):
    lines.append("{}. {}".format(number, move))

lines.append("")
lines.append("Final state: A={}, B={}, C={}".format(pegs["A"], pegs["B"], pegs["C"]))

result = "\n".join(lines)
print(result)

with open(os.path.join(OUTPUT_DIR, "experiment4_output.txt"), "w") as file:
    file.write(result + "\n")
