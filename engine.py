from ast import arg
from validators import validation
from automations.file_organizer import Planner, Executor
import argparse

# config = {"path": , "dry_run" : True, "recursive" : False}
def run_file_organizer(config):
    cleaned_path = validation(config.get("path")).cleaner()
    sc = Planner(cleaned_path, config.get("recursive", False))
    ex = Executor(sc.plan, sc.skipped, sc.files_)
    if config.get("dry_run", True):
        ex.dry_run()
    else:
        ex.run()
    return ex.get_result()


if __name__ == "__main__":
    p= argparse.ArgumentParser(description="File Organizer")
    p.add_argument("path" , help="Folder to organize")
    p.add_argument("--recursive", action="store_true", help="Include subfolders")
    p.add_argument("--apply", action="store_true", help="If true then it will run it if False it will dry run ")
    a=p.parse_args()
    config_ = {"path": a.path, "dry_run" : not a.apply, "recursive" : a.recursive}
    try:
        print(run_file_organizer(config_))
    except Exception as e:
        print(e)