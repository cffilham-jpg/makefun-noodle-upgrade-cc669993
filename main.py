"""Write the soft-egg and chili-crisp noodle upgrade as an exact UTF-8 entry."""

import os
from pathlib import Path
import tempfile


ENTRY = "Drop a soft egg and chili crisp into the broth; the yolk turns packet soup into silk."


def write_entry(directory: Path) -> None:
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


def main() -> None:
    if (
        not ENTRY.strip()
        or len(ENTRY.splitlines()) != 1
        or "\n" in ENTRY
        or "\r" in ENTRY
        or len(ENTRY) > 180
    ):
        raise ValueError("The entry must be non-blank, single-line, and at most 180 characters.")

    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured is not None:
        write_entry(Path(configured))
        return

    for directory in (Path("/output"), Path("./out")):
        try:
            write_entry(directory)
        except OSError:
            continue
        return

    write_entry(Path(tempfile.mkdtemp(prefix="makefun-noodle-")))


if __name__ == "__main__":
    main()
