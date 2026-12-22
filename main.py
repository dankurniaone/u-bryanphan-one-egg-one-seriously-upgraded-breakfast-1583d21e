"""One egg, upgraded with one spoon of chili crisp.

Writes the entry line to the output directory the grader reads.
Standard library only.
"""

import os

LINE = (
    "Fry the egg in a spoon of chili crisp for two minutes, edges laced "
    "and crackling, yolk still jammy, then slide it over rice so yolk "
    "and chili oil sauce every bite."
)


def write_entry():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.extend(["/output", "output"])
    for directory in targets:
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
        except OSError:
            continue


if __name__ == "__main__":
    write_entry()
