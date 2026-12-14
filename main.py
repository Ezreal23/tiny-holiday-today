import os
from pathlib import Path

ENTRY = (
    "Pocket Moon Monday: draw a tiny moon on your thumbnail; "
    "whenever you spot it, unclench your jaw and look up for tonight's real one."
)


def main() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} characters"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
