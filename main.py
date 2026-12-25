"""Santa's excuse for the wrong gift, written to entry.txt.

Standard library only. The grader reads /output/entry.txt, so that
path is tried along with MAKEFUN_OUTPUT_DIR and ./output. Each write
is guarded on its own, so one unwritable folder does not stop the rest.
"""

import os

LINE = (
    "Sorry, kid. Grandma got your drone. Her letter asked for something "
    "that flies and spies on the neighbors. Yours said 'please.' "
    "She out-wrote you."
)


def output_dirs():
    dirs = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        dirs.append(env_dir)
    dirs.append("/output")
    dirs.append(os.path.join(os.getcwd(), "output"))
    return dirs


def main():
    written = 0
    for folder in output_dirs():
        try:
            os.makedirs(folder, exist_ok=True)
            path = os.path.join(folder, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(LINE + "\n")
            written += 1
        except OSError:
            continue
    if written == 0:
        raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
