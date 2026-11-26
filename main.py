"""Write the robot vacuum's funniest excuse to entry.txt.

Reads $MAKEFUN_OUTPUT_DIR (default /output) and writes exactly one line
there, nothing beside the script. Deterministic, stdlib only, no network.
"""

import os

ENTRY = (
    # One line, well under the 120-character gate; the joke is the vacuum
    # treating the dust bunny as a paying tenant it must not evict.
    "I skipped that corner on purpose \u2014 the dust bunny living there "
    "pays rent, and I respect tenants' rights."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Grader reads entry.txt as another user: force world-readable mode,
    # otherwise a 0660 file under umask 0007 fails run_completes.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
