"""Write the typing-dots one-liner to entry.txt."""

import os
from pathlib import Path

# The missed bus stop is the cost; the deleted truth is the reprieve.
LINE = (
    "I skipped my bus stop staring at those dots, then they vanished "
    "— she'd typed the truth, read it back, and granted me a stay of "
    "execution."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
