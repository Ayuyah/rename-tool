import os
import sys
import argparse
from pathlib import Path

def get_new_name(filename, args, index):
    stem = Path(filename).stem
    ext = Path(filename).suffix

    # change extension if requested
    if args.ext and args.new_ext:
        if ext.lower() == f".{args.ext.lower()}":
            ext = f".{args.new_ext}"

    # find and replace in filename
    if args.find and args.replace is not None:
        stem = stem.replace(args.find, args.replace)

    # add prefix
    if args.prefix:
        if args.number:
            stem = f"{args.prefix}_{index:03d}"
        else:
            stem = f"{args.prefix}_{stem}"
    elif args.number:
        stem = f"{stem}_{index:03d}"

    return stem + ext

def main():
    parser = argparse.ArgumentParser(description="Bulk rename files in a folder")
    parser.add_argument("--folder",   required=True,  help="Path to the folder")
    parser.add_argument("--prefix",   help="Add a prefix to every filename")
    parser.add_argument("--find",     help="Text to find in filenames")
    parser.add_argument("--replace",  help="Text to replace with")
    parser.add_argument("--ext",      help="Only target files with this extension (without dot)")
    parser.add_argument("--new-ext",  help="Replace extension with this one (without dot)")
    parser.add_argument("--number",   action="store_true", help="Add sequential numbers")
    parser.add_argument("--dry-run",  action="store_true", help="Preview changes without renaming")
    args = parser.parse_args()

    folder = Path(args.folder)

    if not folder.exists() or not folder.is_dir():
        print(f"Error: '{folder}' is not a valid folder.")
        sys.exit(1)

    files = sorted([f for f in folder.iterdir() if f.is_file()])

    if not files:
        print("No files found in that folder.")
        sys.exit(0)

    print(f"\n{'PREVIEW' if args.dry_run else 'RENAMING'} — {len(files)} files in {folder}\n")

    changes = []
    for i, file in enumerate(files, start=1):
        new_name = get_new_name(file.name, args, i)
        new_path = folder / new_name
        changes.append((file, new_path))
        arrow = "→"
        print(f"  {file.name:40} {arrow}  {new_name}")

    if args.dry_run:
        print(f"\nDry run complete. No files were changed.")
        print(f"Run without --dry-run to apply these changes.")
        return

    print(f"\nRename {len(changes)} files? (y/n): ", end="")
    confirm = input().strip().lower()

    if confirm != "y":
        print("Cancelled.")
        return

    for old_path, new_path in changes:
        old_path.rename(new_path)

    print(f"\nDone. {len(changes)} files renamed.")

if __name__ == "__main__":
    main()
