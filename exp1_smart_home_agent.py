import os

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "outputs")
os.makedirs(OUTPUT_DIR, exist_ok=True)

def decide_action(sensor):
    """Return the best action for the current sensor reading."""
    if sensor["humidity"] > 70:
        return "Turn ON the dehumidifier"
    if not sensor["motion"]:
        return "Turn OFF lights and fans (no one is home)"
    if sensor["temperature"] > 30:
        return "Turn ON the air conditioner"
    if sensor["temperature"] < 18:
        return "Turn ON the heater"
    if sensor["light"] < 300:
        return "Turn ON the lights"
    return "Keep everything as it is"

readings = [
    {"time": "07:00", "temperature": 22, "humidity": 50, "light": 150, "motion": True},
    {"time": "09:00", "temperature": 26, "humidity": 45, "light": 600, "motion": False},
    {"time": "13:00", "temperature": 34, "humidity": 55, "light": 800, "motion": True},
    {"time": "17:00", "temperature": 28, "humidity": 78, "light": 500, "motion": True},
    {"time": "21:00", "temperature": 16, "humidity": 60, "light": 200, "motion": True},
    {"time": "23:30", "temperature": 24, "humidity": 50, "light": 50, "motion": False},
]

lines = ["Experiment 1: Smart Home Intelligent Agent", "=" * 48]

for reading in readings:
    action = decide_action(reading)
    lines.append(
        "Time {}: temp={}C, humidity={}%, light={}lx, motion={}".format(
            reading["time"],
            reading["temperature"],
            reading["humidity"],
            reading["light"],
            reading["motion"],
        )
    )
    lines.append("   Action -> " + action)

result = "\n".join(lines)
print(result)

with open(os.path.join(OUTPUT_DIR, "experiment1_output.txt"), "w") as file:
    file.write(result + "\n")
