from pathlib import Path
import uuid
import shutil, json
from datetime import datetime
#File Detector 
Extension_types ={
    # Images
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".gif": "Images",
    ".bmp": "Images",
    ".webp": "Images",
    ".svg": "Images",
    ".ico": "Images",
    ".tiff": "Images",
    ".tif": "Images",
    ".heic": "Images",
    ".heif": "Images",
    ".raw": "Images",
    ".psd": "Images",
    ".ai": "Images",

    # Videos
    ".mp4": "Videos",
    ".mkv": "Videos",
    ".mov": "Videos",
    ".avi": "Videos",
    ".wmv": "Videos",
    ".flv": "Videos",
    ".webm": "Videos",
    ".m4v": "Videos",
    ".mpeg": "Videos",
    ".mpg": "Videos",
    ".3gp": "Videos",

    # Audio
    ".mp3": "Audio",
    ".wav": "Audio",
    ".aac": "Audio",
    ".flac": "Audio",
    ".ogg": "Audio",
    ".m4a": "Audio",
    ".wma": "Audio",
    ".aiff": "Audio",
    ".opus": "Audio",
    ".mid": "Audio",
    ".midi": "Audio",

    # Documents
    ".pdf": "Documents",
    ".doc": "Documents",
    ".docx": "Documents",
    ".odt": "Documents",
    ".rtf": "Documents",
    ".txt": "Documents",
    ".tex": "Documents",
    ".md": "Documents",
    ".pages": "Documents",

    # Spreadsheets
    ".xls": "Spreadsheets",
    ".xlsx": "Spreadsheets",
    ".csv": "Spreadsheets",
    ".ods": "Spreadsheets",
    ".tsv": "Spreadsheets",
    ".numbers": "Spreadsheets",

    # Presentations
    ".ppt": "Presentations",
    ".pptx": "Presentations",
    ".odp": "Presentations",
    ".key": "Presentations",

    # Archives and compressed files
    ".zip": "Archives",
    ".rar": "Archives",
    ".7z": "Archives",
    ".tar": "Archives",
    ".gz": "Archives",
    ".bz2": "Archives",
    ".xz": "Archives",
    ".zst": "Archives",
    ".tgz": "Archives",
    ".iso": "Archives",

    # Programming and source code
    ".py": "Code",
    ".pyw": "Code",
    ".java": "Code",
    ".class": "Code",
    ".jar": "Code",
    ".c": "Code",
    ".h": "Code",
    ".cpp": "Code",
    ".hpp": "Code",
    ".cs": "Code",
    ".js": "Code",
    ".jsx": "Code",
    ".ts": "Code",
    ".tsx": "Code",
    ".html": "Code",
    ".css": "Code",
    ".scss": "Code",
    ".php": "Code",
    ".rb": "Code",
    ".go": "Code",
    ".rs": "Code",
    ".swift": "Code",
    ".kt": "Code",
    ".kts": "Code",
    ".dart": "Code",
    ".lua": "Code",
    ".pl": "Code",
    ".r": "Code",
    ".m": "Code",
    ".sh": "Code",
    ".bat": "Code",
    ".cmd": "Code",
    ".ps1": "Code",
    ".sql": "Code",
    ".ipynb": "Code",
    ".vue": "Code",
    ".svelte": "Code",

    # Configuration and structured data
    ".json": "Data",
    ".jsonl": "Data",
    ".xml": "Data",
    ".yaml": "Data",
    ".yml": "Data",
    ".toml": "Data",
    ".ini": "Data",
    ".cfg": "Data",
    ".conf": "Data",
    ".env": "Configuration",
    ".properties": "Configuration",

    # Executables and installers
    ".exe": "Applications",
    ".msi": "Applications",
    ".app": "Applications",
    ".apk": "Applications",
    ".aab": "Applications",
    ".deb": "Applications",
    ".rpm": "Applications",
    ".dmg": "Applications",
    ".appx": "Applications",
    ".msix": "Applications",

    # Fonts
    ".ttf": "Fonts",
    ".otf": "Fonts",
    ".woff": "Fonts",
    ".woff2": "Fonts",
    ".eot": "Fonts",

    # 3D models and design
    ".blend": "3D_Models",
    ".fbx": "3D_Models",
    ".obj": "3D_Models",
    ".stl": "3D_Models",
    ".gltf": "3D_Models",
    ".glb": "3D_Models",
    ".dae": "3D_Models",
    ".3ds": "3D_Models",
    ".max": "3D_Models",
    ".ma": "3D_Models",
    ".mb": "3D_Models",

    # Video editing and project files
    ".prproj": "Video_Projects",
    ".drp": "Video_Projects",
    ".aep": "Video_Projects",
    ".veg": "Video_Projects",

    # E-books
    ".epub": "Ebooks",
    ".mobi": "Ebooks",
    ".azw": "Ebooks",
    ".azw3": "Ebooks",

    # Disk images and backups
    ".vhd": "Disk_Images",
    ".vhdx": "Disk_Images",
    ".vmdk": "Disk_Images",
    ".vdi": "Disk_Images",
    ".bak": "Backups",
    ".backup": "Backups",
    ".old": "Backups",

    # Torrents
    ".torrent": "Torrents",

    # Log files
    ".log": "Logs",

    # Certificates and keys
    ".pem": "Certificates",
    ".crt": "Certificates",
    ".cer": "Certificates",
    ".pub": "Certificates",
    ".p12": "Certificates",
    ".pfx": "Certificates",
}
dest_location = {
    # Pictures
    "Images": "Pictures/FO_sample",

    # Videos
    "Videos": "Videos/FO_sample",
    "Video_Projects": "Videos/FO_sample/projects",

    # Music
    "Audio": "Music/FO_sample",

    # Documents
    "Documents": "Documents/FO_sample",
    "Spreadsheets": "Documents/FO_sample/spreadsheets",
    "Presentations": "Documents/FO_sample/presentations",
    "Certificates": "Documents/FO_sample/certificates",
    "Ebooks": "Documents/FO_sample/ebooks",

    # Downloads
    "Archives": "Downloads/FO_sample/archives",
    "Applications": "Downloads/FO_sample/applications",
    "Torrents": "Downloads/FO_sample/torrents",

    # Documents - Development
    "Code": "Documents/FO_sample/code",
    "Data": "Documents/FO_sample/data",
    "Configuration": "Documents/FO_sample/configuration",

    # Documents - Design
    "Fonts": "Documents/FO_sample/design/fonts",
    "3D_Models": "Documents/FO_sample/design/3d_models",

    # System
    "Disk_Images": "Documents/FO_sample/backups/disk_images",
    "Backups": "Documents/FO_sample/backups",
    "Logs": "Documents/FO_sample/logs",
    "Others": "Documents/Other_files"
}

class ItemPlan: # Planner calls this class to get the destianation path
    def __init__(self, source, cat, root) -> None:
        self.source = source
        self.category = cat
        self.dest_folder = Path(root) / "_organized" / self.category
        self.dest_file = Path(self.dest_folder / Path(self.source).name)
        self.conflict = Path(self.dest_file).exists()
        self.error_msg = None

    # To display the data the object holds
    def display(self) -> str:
        print("|-----{Item Data}-----}")
        print(f"Source : {self.source}")
        print(f"Category : {self.category}")
        print(f"Destination folder : {self.dest_folder}")
        print(f"Destination file : {self.dest_file}")
        print(f"Conflict : {self.conflict}")

class Planner: # Main class
    def __init__(self, path, recursive = False, root= None) -> None:
        self.path =Path(path)
        self.recursive = recursive
        if root == None:
            root = self.path if self.path.is_dir() else self.path.parent
        self.root=root
        self.Build_plan()

    def Build_plan(self) -> dict[ItemPlan]:
        self.plan = {}
        self.skipped = []
            # |----{Scanning for files to move}----|
        # We need to check if the path is a folder or a file
        if self.path.is_file(): # If the path contains only one file.
            self.files_ = [self.path]
        elif self.path.is_dir(): # If the path contains a folder dir
            self.obj = Scanner(self.path, self.recursive)
            self.files_ = self.obj.files
        else:
            raise FileNotFoundError(f"Path not found: {self.path}")

            # |----{Getting Category}----|
        # This separates between plan and skipped.
        for file in self.files_:
                if(self.check(file_path=file)):
                    self.plan[file]=ItemPlan(file,File_Classifier(file).get_category(), self.root)
                else:
                    self.skipped.append(file)
        return self.plan

    # Checks for any hidden folders 
    def check(self, file_path) -> bool:
        if Path(file_path).name.startswith("."):
            return False
        else:
            return True      

class File_Classifier: # Planner calls this for to get category info 
    def __init__(self, file_path):
        self.file_path = file_path
    def get_category(self):
        self.name = Path(self.file_path).name.lower()
        self.extension = Path(self.name).suffix  # Here remember basename will give the name of the file with extension and suffixes will give the extension but suffixes can't work with Path function
        return Extension_types.get(self.extension, "Others")
             
class Scanner: # Planner calls this to get every file in the folder and sub-folders
    def __init__(self, file_path, recursive=False):
        self.file_path = file_path
        self.recursive = recursive
        self.files = self.scan(self.file_path)
    
    #This is used to scan all the files inside a path/directory 
    def scan(self, file_path):
        files = []
        for file in Path(file_path).iterdir():
            if file.is_dir() and (not file.name.startswith(".")) and file.name != "_organized" and (self.recursive):
                files.extend(self.scan(file))
            elif file.is_file():
                files.append(file)
        return files

class Executor:
    def __init__(self, plan, skipped, count):
        self.plan = plan
        self.moved = []
        self.errors = []
        self.skp_files = skipped
        self.scanned = count
        self.count = 0
        self.dry_run_f = False

    #A dry run to check if it is working or not
    def dry_run(self):
        self.dry_run_f = True
        for Dpath in dict(self.plan).values():
            self.moved.append(self.check(Dpath.dest_file))
        print(f"No. of total conflicts found: {self.count}")
    
    #Live run to move files
    def run(self):
        move = []
        for Dpath in dict(self.plan).values():
            try:
                Dpath.dest_file = self.check(Dpath.dest_file)
                Path(Dpath.dest_folder).mkdir(parents=True, exist_ok=True)
                shutil.move(Dpath.source, Dpath.dest_file)
                move.append({"src": str(Dpath.source), "dst" : str(Dpath.dest_file)})
                self.moved.append(Dpath.dest_file)
            except OSError as e:
                Dpath.error_msg = e
                self.errors.append(Dpath)
        if move:
            log_dir = Path(__file__).parent / "logs"
            log_dir.mkdir(exist_ok=True)
            log = log_dir / f"Undo_{datetime.now():%Y%m%d_%H%M%S}.json"
            with open(log,"w") as f:
                json.dump(move, f, indent=2)
        print(f"No. of total conflicts found: {self.count}")
        print(f"No. of errors: {len(self.errors)}")
        print(f"Files moved: {len(self.moved)}")

    def check(self, path) -> Path:
        self.path=Path(path)
        while self.path.exists():
            self.path = self.path.with_stem(f"{self.path.stem}_{uuid.uuid4().hex[:6]}")
            self.count+=1
        return self.path
    
    def get_result(self):
        self.result = {
            "task": "File Organizing",
            "files_scanned": len(self.scanned),
            "files_moved": len(self.moved),
            "files_skipped": len(self.skp_files),
            "errors": len(self.errors),
            "dry_run": True if self.dry_run_f else False,
        }
        return self.result
        
if __name__ == "__main__":
    FP = str(input("Enter File path: "))
    sc = Planner(FP)
    ex = Executor(sc.plan, sc.skipped, sc.files_)
    ex.run()
    print("|-----{ Result }-----|")
    for k,v in ex.get_result().items():
        print(f"{k} : {v}")
    
    