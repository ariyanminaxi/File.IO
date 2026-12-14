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
├── watch.py                   # watch over a particular folder
├── rules.json                 # Contains the full dict of categories and extensions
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
> This command will really move files, so try it on sample folder first.

## Undo a run
Each live run saves a log in `automations/logs/`.
```
python undo.py automations/logs/Undo.json  -> Undo that particular task
python undo.py --last   -> Undo the last task
```

## Run the tests
```
pip install pytest
pytest -v
```

## Find duplicates
```
python duplicates.py path                   -> runs the duplicate.py on folder
python duplicates.py path --recursive       -> sets recursive flag to true
```

- It only reports and not actual deletes anything

## Run at startup
- This is to enable watch.py for a specific folder.
1. Press `Win + R` then type `taskschd.msc` press Enter.
2. In the right panel, click on `Create Basic Task`.
3. Fill in the wizard:
    ```
    Name: File.IO Watcher
    Trigger: When I log in
    Action: "Start a program"
    Program/script: Your python path example -> C:\Users\AppData\Local\Python\pythoncore-3.14-64\pythonw.exe
    Add Arguments: "...\File_Automation\watch.py" "...\File_Automation\sample_folder" --interval 10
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

## Example

Before (a messy folder):
```
my_folder/
│   .gitignore
│   backup.tar.gz
│   data.xyz
│   movie.mp4
│   notes.txt
│   photo.jpg
│   README
│   report.pdf
```

Run it:
```
python engine.py my_folder --apply
```

After:
```
my_folder/
│   .gitignore
└───_organized
    ├───Archives
    │       backup.tar.gz
    ├───Documents
    │       notes.txt
    │       report.pdf
    ├───Images
    │       photo.jpg
    ├───Others
    │       data.xyz
    │       README
    └───Videos
            movie.mp4
```

If a file with the same name already exists in the destination, the new one is renamed instead of overwriting it, for example `notes_3f9c1b.txt`. Reverse any run with `python undo.py --last`.

## Ideas for later
- Move duplicates into a `_duplicates` folder, with undo
- Settings file for user options (watch interval, extra skipped extensions)
- Date-based sorting (`2026/12/`)

## Download
No Python needed. Grab the latest Windows build from the
[Releases page](https://github.com/ariyanminaxi/File.IO/releases/latest).

1. Download `fileio.exe` from the latest release.
2. Open PowerShell in the folder where you saved it.
3. Run it:
```
.\fileio.exe --help
.\fileio.exe organize "D:\Downloads"            # dry run (safe)
.\fileio.exe organize "D:\Downloads" --apply    # really move files
.\fileio.exe undo --last                        # reverse the last run
```

> [!NOTE]
> Windows SmartScreen may warn about an unrecognized app because the file is not code-signed. Choose "More info", then "Run anyway" if you trust it.