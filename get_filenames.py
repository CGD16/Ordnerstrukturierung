import os

root = 'C:/Users/ChangGeng/OneDrive/Desktop'
# "C:/Users/ChangGeng/OneDrive/Desktop/FAU/Module/Semester 03/Konzeptionelle Modellierung"

def get_names(root):
    file_paths_list = []
    for file_or_dir in os.listdir(root):
        full_path = os.path.join(root, file_or_dir)
        if os.path.isfile(full_path) and ((file_or_dir.endswith('.pdf'))): # or file_or_dir.endswith('.py') or file_or_dir.endswith('.ipynb')
            full_path = full_path.replace(os.sep, '/')
            file_paths_list.append(full_path)
        elif os.path.isdir(full_path):
            full_path = full_path.replace(os.sep, '/')
            file_paths_list.extend(get_names(full_path))
    return file_paths_list


filename_list = get_names(root)

with open(r'./Dateien/file_names.txt', 'w')  as fp:
    for item in filename_list:
        fp.write("%s\n" % item)
    print('Done')



# hier werden die Pfade eingelesen und in einer Json - Datei gespeichert
filename_list = get_names(root)
print(filename_list)




