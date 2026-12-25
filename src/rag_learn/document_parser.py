import os
from glob import glob
from pathlib import Path, PurePath

base_dir = Path(os.getenv('BASE_DIR', 'knowledge-base'))

document_list = {}
def list_all_folder(base_dir=base_dir):
    pattern = str(base_dir / "*" / "")
    for each_folder in sorted(glob(pattern)):
        folder = each_folder[0] if isinstance(each_folder, list) else each_folder
        folder_path = Path(folder)

        if folder_path.is_dir():
            document_type = PurePath(folder.replace("\\", "/")).name
            document_list[folder_path] = document_type
    return document_list
    
if __name__ == '__main__':   
    value_dict = list_all_folder(base_dir=base_dir)
    for key,value in value_dict.items():
        print(str(key / "*.md"))
        print(glob(str(key / "**" / "*.md"), recursive=True))