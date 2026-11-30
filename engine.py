from validators import validation
from automations.file_organizer import Planner, Executor


# config = {"path": , "dry_run" : True, "recursive" : False}
def run_file_organizer(config):
        cleaned_path = validation(config["path"]).cleaner()
        sc = Planner(cleaned_path, config["recursive"])
        ex = Executor(sc.plan, sc.skipped, sc.files_)
        if config["dry_run"]:
            ex.dry_run()
        else:
            ex.run()
        return ex.get_result()


if __name__ == "__main__":
    path = str(input("Enter your path: "))
    config_ = {"path": path, "dry_run" : False, "recursive" : False}
    run_file_organizer(config_)