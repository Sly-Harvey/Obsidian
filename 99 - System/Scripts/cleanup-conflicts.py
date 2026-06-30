#!/usr/bin/env python3

from pathlib import Path
import re
import shutil

VAULT = Path("../../").resolve()
REVIEW_DIR = VAULT / "_conflicts_to_review"

# Matches:
# Note.sync-conflict-20260502-145001-ACQNHJD.md
# Note.sync-conflict-20260502-145001-ACQNHJD
pattern = re.compile(
    r"^(?P<base>.+?)\.sync-conflict-\d{8}-\d{6}-[A-Za-z0-9]+(?P<suffix>(?:\..+)?)$"
)

DRY_RUN = True  # Change to False after checking the output

conflict_files = [
    p for p in VAULT.rglob("*")
    if p.is_file() and "sync-conflict" in p.name
]

print(f"Found {len(conflict_files)} conflict files.")
print(f"Dry run: {DRY_RUN}")
print()

rename_count = 0
review_count = 0
skip_count = 0

for path in conflict_files:
    match = pattern.match(path.name)

    if not match:
        print(f"SKIP, name did not match expected pattern: {path}")
        skip_count += 1
        continue

    original_name = match.group("base") + match.group("suffix")
    original_path = path.with_name(original_name)

    if not original_path.exists():
        print(f"RENAME:\n  {path}\n  -> {original_path}\n")
        rename_count += 1

        if not DRY_RUN:
            path.rename(original_path)

    else:
        relative = path.relative_to(VAULT)
        review_path = REVIEW_DIR / relative

        print(f"ORIGINAL EXISTS, MOVE TO REVIEW:\n  {path}\n  -> {review_path}\n")
        review_count += 1

        if not DRY_RUN:
            review_path.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(path), str(review_path))

print("Summary:")
print(f"  To rename: {rename_count}")
print(f"  To move to review: {review_count}")
print(f"  Skipped: {skip_count}")
