from pathlib import Path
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
        self.e =ValidationError

    def cleaner(self) -> None:
        self.path = self.path.strip(" '\"")
        if not self.path:
            raise FileNotFoundError(f"Path not found: {self.path}")
    
    def Validation(self) -> Path:
        self.path = Path(self.path)
        if not self.path.exists():
            raise self.e.PathNotFoundError(f"Path does not exist")
        if not self.path.is_dir():
            raise self.e.NotAFolderError(f"{self.path} is not a folder")
        return self.path

if __name__ == "__main__":
    path = str(input("Enter your path: "))
    mn = validation(path)
    mn.cleaner()
    print(mn.Validation())
