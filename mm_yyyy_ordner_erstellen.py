import os

# nicht \ --> /
# C:\Users\ChangGeng\OneDrive\Desktop\FAU\Module\Etnik --> FALSCH
# --> siehe root2 --> RICHTIG  
root2 = "C:/Users/ChangGeng/OneDrive/Desktop/FAU/Module/Etnik"

def make_directories(root, begin_month="November", end_month="November", begin_year=2023, end_year=2025):

    months_list = ["Januar", "Februar", "März", "April",
                   "Mai", "Juni", "Juli", "August",
                   "September", "Oktober", "November", "Dezember"]

    current_year = begin_year
    current_month_index = months_list.index(begin_month)

    while current_year <= end_year:
        while current_month_index < len(months_list):
            folder_name = f"{months_list[current_month_index]} {current_year}"
            path = os.path.join(root, folder_name)
            os.makedirs(path, exist_ok=True)
            print(f"Directory '{folder_name}' created")
            if current_month_index == months_list.index(end_month) and current_year == end_year:
                return
            current_month_index += 1

        current_month_index = 0
        current_year += 1


make_directories(root2, "November", "Mai", 2023, 2024)