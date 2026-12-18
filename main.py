import os
from pathlib import Path

EXCUSE = (
    "Dr. Patel charged me $140 at 7:40 to confirm the lump I panicked "
    "over was Biscuit's nipple, so Dana ran my 9 a.m. standup "
    "while Biscuit sulked in his carrier."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
