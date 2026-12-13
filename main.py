import os
from pathlib import Path

ENTRY = (
    "★☆☆☆☆ At 2:13 a.m. he bought a $89 'emergency' sword for a game "
    "he deleted in March, then asked me for rent money like I hadn't "
    "watched — I held the receipt, not the rent."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
