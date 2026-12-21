import os

# What the fridge grumbles at 2 AM, under 139 characters.
LINE = "Every night you stare into me like I hid a better life behind the leftovers."
assert len(LINE) <= 139, "line too long"

def write_entry():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")

if __name__ == "__main__":
    write_entry()
