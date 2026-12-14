import hashlib, argparse, sys
from pathlib import Path
from automations.file_organizer import Scanner as sc
from validators import validation as validate, ValidationError



def file_hash(path):
    hasher = hashlib.sha256()
    with open (path, 'rb') as f:
        while chunk := f.read(65536):
            hasher.update(chunk)
    return hasher.hexdigest()

def find_duplicates(folder, recursive=False):
    path = validate(folder).cleaner()
    files_ = sc(path, recursive).files
    group_by_size = {}
    for file in files_:
        key = Path(file).stat().st_size
        if key !=0:
            group_by_size.setdefault(key, []).append((file))
    group_by_hash = {}
    for key_ in group_by_size.keys():
        if len(group_by_size[key_]) > 1:
            for f in group_by_size[key_]:
                hashkey =  file_hash(f)
                group_by_hash.setdefault(hashkey, []).append(f)
    return {h : paths for h, paths in group_by_hash.items() if len(paths) > 1}

def run_duplicates(args):
    try:
        result = find_duplicates(args.path, args.recursive)
        if result:
            count=1
            for key in result.keys():
                print(f"Group-{count} ({len(result[key])} files):")
                for i in result[key]:
                    print(i)
                count+=1
        else:
            print("No duplicate found.")
    except ValidationError as e:
        print(e)
        sys.exit(1)

if __name__ == "__main__":
    p = argparse.ArgumentParser(description="duplicate finder")
    p.add_argument("path", help= "Path to folder")
    p.add_argument("--recursive", action="store_true", help= "Recursion is allowed")
    a = p.parse_args()
    try:
        result = find_duplicates(a.path, a.recursive)
        if result:
            count=1
            for key in result.keys():
                print(f"Group-{count} ({len(result[key])} files):")
                for i in result[key]:
                    print(i)
                count+=1
        else:
            print("No duplicate found.")
    except ValidationError as e:
        print(e)
    