from pathlib import Path
import sys

class ValidationError(Exception):
    pass
class PathNotFoundError(ValidationError):
    pass
class NotAFolderError(ValidationError):
    pass
class NotReadableError(ValidationError):
    pass

class validation:
    def __init__(self, path) -> None:
        self.path=str(path).strip()

    def cleaner(self) -> Path:
        self.path = self.path.strip(" '\"")
        if not self.path:
            raise PathNotFoundError(f"No path was entered.")
        return Path(self.Validation())
    
    def Validation(self) -> Path:
        self.path = Path(self.path)
        if not self.path.exists():
            raise PathNotFoundError(f"{self.path} does not exist.")
        if not self.path.is_dir():
            raise NotAFolderError(f"{self.path} is not a folder path.")
        try:
            next(self.path.iterdir(), None)
        except PermissionError:
            raise NotReadableError(f"{self.path} not accessible.")
        return Path(self.path)

if __name__ == "__main__":
    path = str(input("Enter your path: "))
    mn = validation(path)
    try:
        mn.cleaner()
        print(mn.Validation())
    except ValidationError as e:
        print(e)
        sys.exit(1)
