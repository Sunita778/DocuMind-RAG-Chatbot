import os
from pathlib import Path
import logging

logging.basicConfig(
    level = logging.INFO,
    format = "[%(asctime)s: %(levelname)s]: %(message)s"
)

# while True:
#     project_name = input("Enter your project name: ")
#     if project_name !='':
#         break

# logging.info(f"Creating project by name: {project_name}")

list_of_files = [
    # ".github/workflows/.gitkeep",
    # ".github/workflows/main.yaml",
   # f"src/{project_name}/__init__.py",
    "__init__.py",
    "src/__init__.py",
    "src/data_loader.py",
    "src/vector_store.py",
    "src/search.py",
    "src/generator.py",
    "src/logger.py",
    "src/exceptions.py",
    "README.md",
    "requirements.txt",
    "app.py",
    "main.py",
    ".env"
]
        
for filepath in list_of_files:
    filepath = Path(filepath)
    filedir, filename = os.path.split(filepath)
    if filedir !="":
        os.makedirs(filedir, exist_ok=True)
        logging.info(f"Creating a new directory at : {filedir} for file: {filename}")
    if (not os.path.exists(filepath)) or (os.path.getsize(filepath) == 0):
        with open(filepath, "w") as f:
            pass
            logging.info(f"Creating a new file: {filename} for path: {filepath}")
    else:
        logging.info(f"file is already present at: {filepath}")