# File.IO

A safe, undoable file organizer written in Python. Point it at a folder and it sorts files into category folders (Images, Documents, Code, ...) after showing you a dry-run preview.

## Features
- **Dry run by default**: preview the plan before anything moves
- **Undo**: every live run writes a JSON log, so you can reverse it
- **Collision safe**: files with the same name are renamed, never overwritten
- **Recursive mode**: optionally include subfolders
- **Tested**: pytest suite covering dry run, real run, undo, collisions and bad paths

## Project structure
```
File.IO/
├── engine.py                  # entry point
├── validators.py              # path validation + custom errors
├── undo.py                    # reverses a run from its log
├── automations/
│   └── file_organizer.py      # Planner, Executor, categories
├── tests/                     # pytest tests
└── sample_folder/             # sample files to try it on
```

## Usage
```
python engine.py path                        -> dry run (preview only, nothing moves)
python engine.py path --recursive            -> dry run, include subfolders
python engine.py path --apply                -> really move the files
python engine.py path --recursive --apply    -> really move, include subfolders
python engine.py --help                                -> show all options
```
Files are moved into `<your folder>/_organized/<Category>/`.

## Watch a folder 
```
python watch.py path --interval 10  -> Arranges a whole folder for you 
```
Files are moved into `<your folder>/_organized/<Category>/`. 

> [!WARNING]
This command will really move files, so try it on sample folder first.

## Undo a run
Each live run saves a log in `automations/logs/`.
```
python undo.py automations/logs/Undo_20261204_153927.json
```

## Run the tests
```
pip install pytest
pytest -v
```

## Run at startup
- This is to enable watch.py for a specific folder.
1. Press `Win + R` then type `taskshd.msc` press Enter.
2. In the right panel, click on `Create Basic Task`.
3. Fill in the wizard:
    ```
    Name: File.IO Watcher
    Trigger: When I log in
    Action: "Start a program"
    Program/script: Your python path example -> C:\Users\AppData\Local\Python\pythoncore-3.14-64\python.exe
    Add Arguments: "...\File_Automation\watch.py" 
                    "...\File_Automation\sample_folder" --interval 10
    Start in: The folder path you want to run in
    ```

## Rules.json
- format for the dictionary containing every extension type and its category.
```
    {
        "extensions" :{
            suffix : category
        }
    }
```

## How it works
1. **Validator** checks the path exists and is readable.
2. **Planner** scans files and decides each destination (nothing moves yet).
3. **Executor** previews the plan (dry run) or moves the files and writes an undo log.
4. **Rules** has all the category and extensions recorded in it.

## Roadmap
- [x] Configurable rules (`rules.json`)
- [x] Command-line flags (`--recursive`, `--apply`)
- [x] Watch mode (auto-organize while running)
- [x] Run at startup (Windows Task Scheduler)
- [x] `undo.py --last` to reverse the most recent run without typing the log name
- [ ] Duplicate detection (same content, different name)
- [ ] Package as a one-file `.exe` with PyInstaller