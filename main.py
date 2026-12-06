"""Entry point for One Emoji for the Market Today."""

from __future__ import annotations

import os
from pathlib import Path

EMOJI = "\U0001FAE0"  # melting face
MAX_CHARS = 280


def main() -> None:
    os.umask(0o022)
    text = EMOJI.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"Emoji length out of range: {len(text)}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    if not output_dir.exists():
        output_dir.mkdir(parents=True, exist_ok=True)
        os.chmod(output_dir, 0o755)
    tmp_path = output_dir / ".entry.txt.tmp"
    out_path = output_dir / "entry.txt"
    tmp_path.write_text(text, encoding="utf-8")
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, out_path)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
