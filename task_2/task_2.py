def get_cats_info(path):
    cats = []
    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                try:
                    id, name, age = line.split(',')
                    cat_info = {
                        "id": id,
                        "name": name,
                        "age": age
                    }
                    cats.append(cat_info)
                except ValueError:
                    print(f"Wrong format: {line}")
                    continue
        return cats

    except FileNotFoundError:
        print(f"File not found: {path}")
        return []
    except Exception as e:
        print(f"There was an exception: {e}")
        return []

cats_info1 = get_cats_info("cats_file.txt")
print(f"Right input, output: {cats_info1}\n")

cats_info2 = get_cats_info("../task_1/wrong_file.txt")
print(f"Wrong file content, output: {cats_info2}\n")

cats_info3 = get_cats_info("does_not_exist.txt")
print(f"No such file, output: {cats_info3}\n")
