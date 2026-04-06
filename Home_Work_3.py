import os


folder_path = "./"
output_file = "result.txt"
file_names = [f for f in os.listdir(folder_path) 
              if f.endswith(".txt") and f != output_file]
files_data = []

for name in file_names:
    file_path = os.path.join(folder_path, name)
    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    line_count = len(lines)
    files_data.append((name, line_count, lines))

files_data.sort(key=lambda x: x[1])

with open(output_file, "w", encoding="utf-8") as out_f:
    for name, count, lines in files_data:
        out_f.write(name + "\n")
        out_f.write(str(count) + "\n")
        out_f.writelines(lines)
print(f"Файлы объединены в {output_file}, отсортированы по количеству строк.")