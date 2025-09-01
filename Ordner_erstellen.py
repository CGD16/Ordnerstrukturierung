import os

# achte auf / zum Trennen (nicht \ nutzen)
# root = "C:\Users\ChangGeng\OneDrive\Desktop\FAU\Module\Semester 04\Knowledge Discovery in Databases\Knowledge Discovery in Databases SS2022\Exercise Materials\Exercise Sheets" geht nicht
root2 = "C:/Users/ChangGeng/OneDrive/Desktop/FAU/Module/Semester 06/Artificial Intelligence II/Übungen"

def make_direct(root, new_node, von=0, bis=20):
    for i in range(von, bis+1):
        if i < 10:
            zahl = "0" + str(i)
            node = zahl + " - " + new_node
            path = os.path.join(root, node)
            os.makedirs(path)
            print(i, "Directory '%s' created" %new_node)

        else:
            node = str(i) + " - " + new_node
            path = os.path.join(root, node)
            os.makedirs(path)
            print(i, "Directory '%s' created" %new_node)


# erstelle Ordner "Lecture Slides"
# make_direct(root1, "Lecture", 1, 11)
make_direct(root2, "Exercise", 1, 11)

