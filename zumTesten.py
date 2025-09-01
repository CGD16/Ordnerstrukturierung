from pdfminer.high_level import extract_text
import pandas as pd

pdf_path = "C:/Users/ChangGeng/OneDrive/Desktop/FAU/Module/Semester 04/Informationsvisualisierung/PDF - Learning Units/03 - Learning Units/StudOn_ Module 3_1 Networks - A Gentle Introduction.pdf"

data = []
for line in open(r'./Dateien/file_names.txt'):
    line = line.strip()
    extracted_text = extract_text(line)
    data.append({'path': line, 'Text': extracted_text})
    print(extract_text(line))

df = pd.DataFrame(data)
df.to_json(r'./Dateien/allFiles.json', orient='records', lines=True)


