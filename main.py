import os

# What the fridge grumbles at 2 AM, at most 139 characters.
LINE = "It's 2 AM: stop staring, take the cheese, and close me before I start charging rent for the light."
assert len(LINE) <= 139, len(LINE)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
