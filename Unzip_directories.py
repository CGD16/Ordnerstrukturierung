import os
import zipfile

def unzip_stuff(node):
    for file in os.listdir(node):
        if file.endswith(".zip"):
            with zipfile.ZipFile(os.path.join(node, file), "r") as zip_ref:
                new_file_name = file.replace('.zip', '')
                zip_ref.extractall(os.path.join(node, new_file_name))
                print(new_file_name)
        # os.rmdir(os.path.join(node, file)) # ZipFiles sollen entfernt werden
    print('Fertig')

print(unzip_stuff('C:/Users/ChangGeng/OneDrive/Desktop/FAU/Module/Semester 04/Digital Humanities 1 - Sprache und Text/UnZip_Tests'))
