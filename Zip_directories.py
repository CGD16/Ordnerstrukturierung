import os
import zipfile


def zip_directories(node):
    for item in os.listdir(node):
        item_path = os.path.join(node, item)

        # Überprüfe, ob es sich um ein Verzeichnis handelt
        if os.path.isdir(item_path):
            if not item.endswith(".zip"):
                # Verzeichnis in eine Zip-Datei komprimieren
                zip_filename = f"{item}.zip"
                with zipfile.ZipFile(os.path.join(node, zip_filename), "w", zipfile.ZIP_DEFLATED) as zip_ref:
                    for root, dirs, files in os.walk(item_path):
                        for file in files:
                            file_path = os.path.join(root, file)
                            relative_path = os.path.relpath(file_path, item_path)
                            zip_ref.write(file_path, arcname=os.path.join(item, relative_path))
                print(f"Verzeichnis '{item}' wurde zu '{zip_filename}' komprimiert")


    print('Fertig')

# bis Ordner vor zip
print(zip_directories('C:/Users/ChangGeng/OneDrive/Desktop/FAU/Module/Semester 04/Digital Humanities 1 - Sprache und Text/UnZip_Tests'))