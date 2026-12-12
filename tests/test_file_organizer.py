import sys, json
import pytest
from pathlib import Path

sys.path.insert(0, Path(__file__).parent.parent)

from duplicates import find_duplicates
from engine import run_file_organizer as rfg
from undo import newest_log, undo
from validators import PathNotFoundError
from automations.file_organizer import File_Classifier
from watch import watcher

LOG_DIR = Path(__file__).parent.parent / "automations" / "logs"

# file_organizer.py
def cfg(folder, dry_run):
    config_ = {"path" : str(folder), "dry_run" : dry_run, "recursive" : False}
    return config_

def test_dry_run(tmp_path):
    Path(tmp_path / "a.txt").write_text("x")
    Path(tmp_path / "b.txt").write_text("x")
    rfg(cfg(tmp_path, True))
    assert Path(tmp_path / "a.txt").exists()
    assert Path(tmp_path / "b.txt").exists()

def test_real_run(tmp_path):
    Path(tmp_path / "a.txt").write_text("x")
    Path(tmp_path / "b.txt").write_text("x")
    rfg(cfg(tmp_path, False))
    assert not Path(tmp_path / "a.txt").exists()
    assert not Path(tmp_path / "b.txt").exists()

def test_collision_keeps_both(tmp_path):
    (tmp_path / "a.txt").write_text("one")
    rfg(cfg(tmp_path, False))

    (tmp_path / "a.txt").write_text("two")
    rfg(cfg(tmp_path, False))

    docs = tmp_path /"_organized" / "Documents"
    files = list(docs.glob("*.txt"))
    assert len(files) == 2
    assert sorted(f.read_text() for f in files) == ["one", "two"]

def test_classifier_uses_rules():
    assert File_Classifier("notes.txt").get_category() == "Documents"
    assert File_Classifier("Photo.jpg").get_category() == "Images"
    assert File_Classifier("Net.zzz").get_category() == "Others"

def test_dry_run_report(tmp_path):
    Path(tmp_path / "a.txt").write_text("x")
    result = rfg(cfg(tmp_path, True))
    assert result["files_moved"] == 0

# validator.py
def test_bad_path(tmp_path):
    with pytest.raises(PathNotFoundError):
        rfg({"path" : r"Z:\does_not_exist", "dry_run" : True, "recursive" : False})

# watch.py
def test_pending_files(tmp_path):
    Path(tmp_path / "a.txt").write_text("One")
    Path(tmp_path / "b.crdownload")
    result = watcher(path=Path(tmp_path)).pending_files(tmp_path)
    assert Path(tmp_path / "a.txt") in result

def test_watch_folder(tmp_path):
    Path(tmp_path / "a.txt").write_text("One")
    Path(tmp_path / "b.txt").write_text("Two")
    Path(tmp_path / "c.txt").write_text("Three")
    assert Path(tmp_path / "a.txt").exists()
    assert Path(tmp_path / "b.txt").exists()
    assert Path(tmp_path / "c.txt").exists()
    watcher(path=Path(tmp_path), interval=1).watch_once()
    assert Path(tmp_path / "_organized" / "Documents" / "a.txt").exists()
    assert Path(tmp_path / "_organized" / "Documents" / "b.txt").exists()
    assert Path(tmp_path / "_organized" / "Documents" / "c.txt").exists()

# undo.py
def test_undo(tmp_path):
    Path(tmp_path / "a.txt").write_text("x")
    Path(tmp_path / "b.txt").write_text("x")
    rfg(cfg(tmp_path, False))
    assert not Path(tmp_path / "a.txt").exists()
    assert not Path(tmp_path / "b.txt").exists()
    assert Path(tmp_path / "_organized" / "Documents" / "a.txt").exists()
    assert Path(tmp_path / "_organized" / "Documents" / "b.txt").exists()

    newest = max(LOG_DIR.glob("Undo_*.json"), key= lambda p : p.stat().st_mtime)
    print("No. of files undone:",undo(newest))
    assert Path(tmp_path / "a.txt").exists()
    assert Path(tmp_path / "b.txt").exists()

def test_newest_log(tmp_path):
    Path(tmp_path / "a.txt").write_text("x")
    rfg(cfg(tmp_path, False))
    log_path = newest_log()
    assert log_path is not None
    with open (log_path, 'r') as f:
        moves = json.load(f)
    assert Path(moves[0]['src']).parent == tmp_path
 
 # duplicates.py
def test_duplicate_checker(tmp_path):
    Path(tmp_path / "abc.txt").write_text("Hello!")
    Path(tmp_path / "acd.txt").write_text("Hello!")
    Path(tmp_path / "ade.txt").write_text("bollo!")
    group = list(find_duplicates(tmp_path).values())[0]
    assert sorted(p.name for p in group) == ["abc.txt", "acd.txt"]

def test_non_duplicate_checker(tmp_path):
    Path(tmp_path / "abc.txt").write_text("Hello!")
    Path(tmp_path / "ade.txt").write_text("bollo!")
    group = find_duplicates(tmp_path)
    assert group == {}

def test_empty_duplicate_checker(tmp_path):
    group = find_duplicates(tmp_path)
    assert group == {}

def test_bad_path_on_duplicate_checker():
    with pytest.raises(PathNotFoundError):
        find_duplicates(r"Z:\does_not_exist", False)