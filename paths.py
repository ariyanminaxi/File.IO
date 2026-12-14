from pathlib import Path
import sys



if getattr(sys, "frozen", False):
    RULES_PATH = Path(sys._MEIPASS) / "rules.json"
else:
    RULES_PATH = Path(__file__).parent / "rules.json"
LOG_DIR = Path(__file__).home() / ".fileio" / "logs"

if __name__ == "__main__":
    print(f"{RULES_PATH} \n {LOG_DIR}")