import argparse, time, sys
from pathlib import Path
from validators import validation as vld
from engine import run_file_organizer as rfg
from validators import ValidationError

PARTIAL_EXTENSIONS = {".crdownload", ".part", ".tmp"}

class watcher:
    def __init__(self, path, interval=10) -> None:
        self.path = path
        self.interval = interval
    
    def pending_files(self, folder)-> list:
        self.result = []
        for f in Path(folder).iterdir():
            if not f.name.startswith(".") and f.suffix.lower() not in PARTIAL_EXTENSIONS and f.is_file():
                self.result.append(f)
        return self.result
    
    def watch(self):
        self.path_ = vld(self.path).cleaner()
        try:
            while True:
                self.files = self.pending_files(self.path_)
                if self.files:
                    config_ = {"path": Path(self.path_), "dry_run" : False, "recursive" : False}
                    obj = rfg(config_)
                    print(f"Files moved: {obj['files_moved']}")
                time.sleep(self.interval)
        except KeyboardInterrupt:
            print("Stopped.")

    def watch_once(self):
        self.path_ = vld(self.path).cleaner()
        self.files = self.pending_files(self.path_)
        if self.files:
            config_ = {"path": self.path_, "dry_run" : False, "recursive" : False}
            rfg(config_)
            
def run_watch(args):
    try:
       wtch = watcher(args.path, args.interval)
       wtch.watch()
    except ValidationError as e:
        print(e)
        sys.exit(1)

if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Watcher")
    p.add_argument("path", help="Folder to keep organizing")
    p.add_argument("--interval", type=int , default=10,  help="Time interval between runs")
    a=p.parse_args()
    try:
        run_watch(a)
    except ValidationError as e:
        print(e)
