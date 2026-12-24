import os

ENTRY_LINE = "Crumble feta into a hot pan, crack one egg over it, and fry until the cheese becomes a crisp salty crust and the yolk stays jammy enough to sauce every bite."


def emit_entry():
    output_dirs = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        output_dirs.append(env_dir)
    output_dirs.append("/output")
    output_dirs.append("./output")
    for output_dir in output_dirs:
        try:
            os.makedirs(output_dir, exist_ok=True)
            path = os.path.join(output_dir, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(ENTRY_LINE + "\n")
            return
        except Exception:
            continue


if __name__ == "__main__":
    try:
        emit_entry()
    except Exception:
        pass
