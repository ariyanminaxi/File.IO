from validators import ValidationError, validation
from automations.file_organizer import Planner, Executor
import argparse, sys

# config = {"path": , "dry_run" : True, "recursive" : False}
def run_file_organizer(config):
    cleaned_path = validation(config.get("path")).cleaner()
    sc = Planner(cleaned_path, config.get("recursive", False))
    ex = Executor(sc.plan, sc.skipped, sc.files_)
    if config.get("dry_run", True):
        ex.dry_run()
    else:
        ex.run()
    files_moved = len(sc.files_)
    return ex.get_result()

def run_engine(args):
    config_ = {"path": args.path, "dry_run" : not args.apply, "recursive" : args.recursive}
    try:
        print(run_file_organizer(config_))
    except ValidationError as e:
        print(e)
        sys.exit(1)
    
if __name__ == "__main__":
    p= argparse.ArgumentParser(description="File Organizer")
    p.add_argument("path" , help="Folder to organize")
    p.add_argument("--recursive", action="store_true", help="Include subfolders")
    p.add_argument("--apply", action="store_true", help="If true then it will run it if False it will dry run ")
    a=p.parse_args()
    # USAGE (run from the project root):
    #
    #   python engine.py "D:\Downloads"                        -> dry run (preview only, nothing moves)
    #   python engine.py "D:\Downloads" --recursive            -> dry run, include subfolders
    #   python engine.py "D:\Downloads" --apply                -> really move the files
    #   python engine.py "D:\Downloads" --recursive --apply    -> really move, include subfolders
    #   python engine.py --help                                -> show all options
    #
    # Tips:
    #   - Put the path in quotes if it has spaces.
    #   - Without --apply it is always a dry run, so it is safe by default.
    #   - To undo a run: python undo.py automations/logs/<log file>.json
    config_ = {"path": a.path, "dry_run" : not a.apply, "recursive" : a.recursive}
    try:
        print(run_file_organizer(config_))
    except ValidationError as e:
        print(e)