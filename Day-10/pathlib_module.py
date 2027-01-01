from pathlib import Path

current_path = Path.cwd()

print("Current Path:", current_path)

file_path = Path("student.txt")

print("File Exists:", file_path.exists())

if file_path.exists():
    print("File Name:", file_path.name)
    print("File Extension:", file_path.suffix)

    from pathlib import Path

folder = Path("MyProjects")

folder.mkdir(exist_ok=True)

print("Folder created successfully!")