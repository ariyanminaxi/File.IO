from validators import validation
from automations.file_organizer import Planner, Executor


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
    path = str(input("Enter your path: "))
    dry_run = str(input("Do you want dry run(Y/N): ")).lower()
    config_ = {"path": path, "dry_run" : True if dry_run == "y" else False, "recursive" : False}
    print(run_file_organizer(config_))