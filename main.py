"""Santa explains the mix-up in one line."""

import os
from pathlib import Path

LINE = (
    "Ho ho ho, sorry, kiddo: the elves read 'drone' in your crayon "
    "handwriting as 'throne', so please enjoy your very small kingdom."
)


def candidate_dirs():
    seen = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        seen.append(Path(env_dir))
    seen.append(Path("/output"))
    seen.append(Path("output"))
    return seen


def main():
    for folder in candidate_dirs():
        try:
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
        except OSError:
            continue


if __name__ == "__main__":
    main()
