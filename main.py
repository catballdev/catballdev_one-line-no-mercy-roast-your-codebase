"""Entry runner for the One Line, No Mercy: Roast Your Codebase submission.

Reads ``line.txt`` relative to this script and writes its exact bytes to
``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR`` (defaulting to ``/output``).
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the target output directory from ``MAKEFUN_OUTPUT_DIR`` or ``/output``."""
    # Treat an unset or empty environment variable identically as the default.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy ``line.txt`` into ``entry.txt`` deterministically with mode 0644."""
    # Anchor to __file__ because the grader invokes this script from another cwd.
    source_path = Path(__file__).resolve().parent / "line.txt"
    entry_bytes = source_path.read_bytes()

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "entry.txt"
    # Write raw bytes directly so UTF-8 and the trailing newline stay byte-exact.
    output_path.write_bytes(entry_bytes)
    # Ensure the output file is world-readable inside the container/output mount.
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
