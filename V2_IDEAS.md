# V2 Ideas (not for V1)

V1 stays standard-library only: no AI, no database, no GUI.
Park ideas here so they don't distract from finishing V1.

## Interface
- Tauri-based desktop interface to replace `menu.py`
- Core engine stays callable as `engine.run(task, config)`: plain data in, plain result dict out

## Rust
- Option A: run the Python engine as a sidecar process that Tauri calls (less work)
- Option B: rewrite the core in Rust (much more work, only as a deliberate later version)

## API-key input and multiple domains
- Let the user enter an API key in the interface to use AI features across multiple domains
- Store keys in the OS keychain, never in config files, logs, or the history file
- Keep AI as optional automations behind the engine's task dictionary, not in the core

## Known limitations to note in the README
- On Windows, `shutil.move` of a locked (open) file copies then fails to delete: a copy may be left at the destination and the original stays, while the error is recorded

## Later cleanups
- `.env` can never match (dotfile has no suffix); `.key` and `.pub` are ambiguous
- Check the extension dict for duplicate keys
- Use one shared `File_Classifier` instance
- Switch the test destination to real folders (Pictures, Videos...) via `dest_location`
- Count conflicts per item instead of per loop pass
