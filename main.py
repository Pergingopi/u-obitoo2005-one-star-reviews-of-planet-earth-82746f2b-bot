"""One-Star Reviews of Planet Earth — entry writer.

A tiny program with one job: put a single one-line, one-star review of
Planet Earth into ``entry.txt`` inside the output directory (``/output``
unless another directory is passed on the command line).

Only the Python 3.13 standard library is used. The writer never deletes
the output directory or anything inside it; it only creates the one
entry file, and it marks that file world-readable so a grader running
as another user can read it.
"""

import sys
from pathlib import Path

# The review itself: one line, 153 characters, no trailing newline.
REVIEW_TEXT = (
    "One star. Beautiful views, terrible management: the heating is "
    "broken, the basement floods every spring, and the landlord hasn't "
    "answered in 2,000 years."
)

DEFAULT_DIR = Path("/output")
ENTRY_NAME = "entry.txt"


class ReviewWriter:
    """Resolves the destination and writes the review line to it."""

    def __init__(self, argv):
        self.directory = self._pick_directory(argv)

    @staticmethod
    def _pick_directory(argv):
        """First argument wins as the output directory; else /output."""
        if len(argv) > 1:
            return Path(argv[1])
        return DEFAULT_DIR

    @property
    def destination(self):
        """Full path of the entry file."""
        return self.directory / ENTRY_NAME

    def run(self):
        """Create the directory if needed, then write the review."""
        self.directory.mkdir(parents=True, exist_ok=True)
        target = self.destination
        target.write_text(REVIEW_TEXT, encoding="utf-8", newline="")
        target.chmod(0o644)
        return 0


def main(argv):
    """Entry point: build the writer from argv and run it."""
    return ReviewWriter(argv).run()


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
