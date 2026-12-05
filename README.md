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
python engine.py
Enter your path: D:\Downloads
Do you want dry run(Y/N): y
```
Files are moved into `<your folder>/_organized/<Category>/`.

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

## How it works
1. **Validator** checks the path exists and is readable.
2. **Planner** scans files and decides each destination (nothing moves yet).
3. **Executor** previews the plan (dry run) or moves the files and writes an undo log.

## Roadmap
- [x] Configurable rules (`rules.json`)
- [ ] Auto-organize on a schedule