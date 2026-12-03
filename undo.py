import sys, shutil, json

def undo(log_path):
    with open(log_path) as f:
        moves = json.load(f)

    for m in reversed(moves):
        shutil.move(m["dst"], m["src"])
    return len(moves)

if __name__ == "__main__":
    print("No. of files undone:", undo(sys.argv[1]))