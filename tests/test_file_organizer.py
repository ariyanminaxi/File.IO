import sys
from pathlib import Path

sys.path.insert(0, Path(__file__).parent.parent)

from engine import run_file_organizer as rfg
from undo import undo

LOG_DIR = Path(__file__).parent.parent / "automations" / "logs"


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