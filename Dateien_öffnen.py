import os
import subprocess
import sys

def open_pdfs(base_path):
    """
    Durchsucht rekursiv base_path nach PDF-Dateien und öffnet sie mit dem Standardprogramm.
    """
    for root, _, files in os.walk(base_path):
        for file in files:
            if not file.lower().endswith("-with-solutions.pdf"):
            # if file.lower().endswith("-with-solutions.pdf"):
            # if file.lower().endswith(".pdf"):
                pdf_path = os.path.join(root, file)
                print(f"Öffne: {pdf_path}")

                # OS-spezifisch öffnen
                if sys.platform.startswith("darwin"):   # macOS
                    subprocess.run(["open", pdf_path])
                elif os.name == "nt":                  # Windows
                    os.startfile(pdf_path)  # type: ignore
                elif os.name == "posix":               # Linux
                    subprocess.run(["xdg-open", pdf_path])
                else:
                    print(f"Kann Datei nicht öffnen: {pdf_path}")

if __name__ == "__main__":
    open_pdfs("C:/Users/ChangGeng/OneDrive/Desktop/FAU/Module/Semester 08/Artificial Intelligence II/Artificial Intelligence II neu/Exams")

    """
    pfad = input("Bitte Basis-Pfad eingeben: ").strip()
    if os.path.isdir(pfad):
        open_pdfs(pfad)
    else:
        print("Ungültiger Pfad.")
    """
    # C:\Users\ChangGeng\OneDrive\Desktop\FAU\Module\Semester 08\Artificial Intelligence II\Artificial Intelligence II neu\Exams