import argparse, sys
from duplicates import run_duplicates
from engine import run_engine
from undo import run_undo
from validators import ValidationError
from watch import run_watch


if __name__ == "__main__":
    parse = argparse.ArgumentParser(description="File.IO caller")
    sub = parse.add_subparsers(dest="command", required=True)

    # engine.py
    main = sub.add_parser("organize", help="Run the main pipeline to organize your files into a folder")
    main.add_argument("path", help="Path to the folder to arrange")
    main.add_argument("--recursive", action="store_true", help="Include sub folders")
    main.add_argument("--apply", action="store_true", help="Actually moves the file using this flag")
    main.set_defaults(func= run_engine)

    # undo.py
    undos = sub.add_parser("undo", help="Undo any logged run")
    undos.add_argument("path", nargs="?", help="To undo a particular logged run")
    undos.add_argument("--last", action="store_true", help="To undo the last logged run")
    undos.set_defaults(func=run_undo)

    # duplicate.py
    dupes = sub.add_parser("dupes", help="Finds the duplicate data containing files")
    dupes.add_argument("path", help="Finds the duplicate files or contents")
    dupes.add_argument("--recursive", action="store_true", help="Include sub folders")
    dupes.set_defaults(func=run_duplicates)
    
    # watch.py
    see = sub.add_parser("watch", help="Watch over a folder to execute continuous monitored runs")
    see.add_argument("path", help="Path to the folder")
    see.add_argument("--interval", type=int, default=10, help="Time interval between runs")
    see.set_defaults(func=run_watch)

    args = parse.parse_args()
    try:
        args.func(args)
    except ValidationError as e:
        print(e)
        sys.exit(1)