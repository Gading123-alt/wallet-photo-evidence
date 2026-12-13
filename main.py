import os
from pathlib import Path

ENTRY = (
    "★☆☆☆☆ He sat on me through his ex's wedding, then opened me at the "
    "bar at 1:40 a.m. to prove he was over her — so I showed the bartender her folded photo, "
    "still facing his only $20."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
