def sort_data_alph(file_path):

    data_from_file = []

    with open(file_path, "r", encoding="utf-8") as f:

        for line in f:
            data_from_file.append(line.strip())

    data_from_file.sort()

    with open(file_path, "w", encoding="utf-8") as f:
        for elemnts in data_from_file:
            f.write(elemnts + "\n")
             

sort_data_alph(r"data\todo.txt")


