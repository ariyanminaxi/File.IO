from pathlib import Path




RULES_PATH = Path(__file__).parent / "rules.json"
LOG_DIR = Path(__file__).home() / ".fileio" / "logs"

if __name__ == "__main__":
    print(f"{RULES_PATH} \n {LOG_DIR}")