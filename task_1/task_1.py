def total_salary(path):
    try:
        total = 0
        count = 0
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                # Remove whitespaces and /n
                line = line.strip()
                if not line:
                    continue  # Skip and move to the next one
                try:
                    name, salary_str = line.split(',')
                    salary = float(salary_str)
                    total += salary
                    count += 1
                except ValueError:
                    print(f"Wrong string format: {line}")
                    continue
        
        if count == 0:
            return (0, 0)
        
        average = total / count
        return (total, average)
    
    except FileNotFoundError:
        print(f"File was not found: {path}")
        return (0, 0)
    except Exception as e:
        print(f"There was an exception: {e}")
        return (0, 0)

total1, average1 = total_salary("salary_file.txt")
print(f"Right input\nTotal salary: {total1}, Average salary: {average1}\n")

total2, average2 = total_salary("wrong_file.txt")
print(f"Wrong file content\nTotal salary: {total2}, Average salary: {average2}\n")

total3, average3 = total_salary("does_not_exist.txt")
print(f"No such file\nTotal salary: {total3}, Average salary: {average3}\n")
