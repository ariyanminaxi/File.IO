from argparse import ArgumentParser
import argparse
from ast import arguments
import hashlib
from pathlib import Path
from automations.file_organizer import Scanner as sc


def file_hash(path):
    hasher = hashlib.sha256()
    with open (path, 'rb') as f:
        while chunk := f.read(65536):
            hasher.update(chunk)
    return hasher.hexdigest()

def find_duplicates(folder, recursive=False):
    files_ = sc(folder, recursive).files
    files_.sort(key=lambda x: Path(x).stat().st_size)
    group_by_size = {}
    for file in files_:
        key = Path(file).stat().st_size
        group_by_size.setdefault(key, []).append((file))
    group_by_hash = {}
    for key_ in group_by_size.keys():
        if len(group_by_size[key_]) > 1:
            for f in group_by_size[key_]:
                hashkey =  file_hash(f)
                group_by_hash.setdefault(hashkey, []).append(f)
    return group_by_hash


if __name__ == "__main__":
    p = argparse.ArgumentParser(desc="duplicate finder")
    p.add_argument("path", help= "Path to folder")
    p.add_argument("--recursive", action="store_true", help= "Recursion allowed or not")
    a = p.parse_args()
    result = find_duplicates(a.path, a.recursive)
    