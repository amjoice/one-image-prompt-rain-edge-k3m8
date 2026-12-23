import os
from pathlib import Path

ENTRY = (
    "[subject] where it belongs, candid 35mm photo, eye level, "
    "grey morning light, rain beading on the nearest edge\n"
    "rain beading on nearest edge"
)

assert len(ENTRY) <= 140, len(ENTRY)
assert ENTRY.count("\n") == 1


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
