# One dish, one trick, no garnish wasted.
from pathlib import Path

dish = "Mom's lu rou fan"
steps = [
    "fry shallots until they're one breath from burnt",
    "simmer pork in that oil till glossy",
    "serve it over rice that steams your glasses",
]
line = f"{dish}: {steps[0]}, {steps[1]}, and {steps[2]}."

target = Path("/output") / "entry.txt"
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(line + "\n", encoding="utf-8")
