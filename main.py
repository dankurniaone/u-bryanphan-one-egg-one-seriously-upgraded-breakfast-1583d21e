import os

ENTRY = (
    "Fry one egg until its edges turn crisp and lacy, splash a teaspoon of "
    "sweet soy around it so it bubbles into dark caramel, then spoon that "
    "salty-sweet sauce over the jammy yolk."
)


def write_entry():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(os.path.join(env_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join(".", "output", "entry.txt"))
    for path in targets:
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(ENTRY)
        except OSError:
            pass


if __name__ == "__main__":
    write_entry()
