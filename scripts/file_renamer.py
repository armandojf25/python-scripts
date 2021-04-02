"""Batch rename files with patterns."""
import os
import re
import argparse

def rename_files(directory, pattern, replacement, dry_run=False):
    count = 0
    for filename in sorted(os.listdir(directory)):
        new_name = re.sub(pattern, replacement, filename)
        if new_name != filename:
            old_path = os.path.join(directory, filename)
            new_path = os.path.join(directory, new_name)
            if dry_run:
                print(f"  {filename} -> {new_name}")
            else:
                os.rename(old_path, new_path)
                print(f"  Renamed: {filename} -> {new_name}")
            count += 1
    print(f"\n{'Would rename' if dry_run else 'Renamed'} {count} files")

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('directory')
    parser.add_argument('--pattern', required=True)
    parser.add_argument('--replace', required=True)
    parser.add_argument('--dry-run', action='store_true')
    args = parser.parse_args()
    rename_files(args.directory, args.pattern, args.replace, args.dry_run)
