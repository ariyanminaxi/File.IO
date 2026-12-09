import argparse as ag
import shutil, json
from pathlib import Path


def undo(log_path):
    with open(log_path) as f:
        moves = json.load(f)
    for m in reversed(moves):
        shutil.move(m["dst"], m["src"])
    return len(moves)

def newest_log():
    path=Path(__file__).parent / "automations" / "logs" 
    return max(path.glob("Undo_*.json"), key= lambda p : p.stat().st_mtime, default=None)

if __name__ == "__main__":
    
    p = ag.ArgumentParser(description="Undo files")
    p.add_argument("path", nargs="?", help="Takes the path and undos that particular log")
    p.add_argument("--last", action="store_true" , help= "Undoes newest log")
    arg = p.parse_args()
    try:
        if arg.last:
            path = newest_log()
            if path is not None:
                print("No. of files undone:", undo(path))
            else:
                print("No log available")
        elif arg.path:
            print("No. of files undone:", undo(arg.path))
        else:
            print("Enter a path to undo log.")
    except FileNotFoundError:
        print("Log file not found.")