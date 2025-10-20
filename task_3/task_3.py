import sys
from pathlib import Path
from colorama import Fore, Style, init

init(autoreset=True)


def print_directory_structure(path: Path, indent: int = 0):
    for item in sorted(path.iterdir()):
        prefix = " " * indent + "┣━ "
        if item.is_dir():
            print(f"{prefix}{Fore.CYAN}{item.name}{Style.RESET_ALL}")
            print_directory_structure(item, indent + 4) #recursive
        else:
            print(f"{prefix}{Fore.GREEN}{item.name}{Style.RESET_ALL}")


def main():
    if len(sys.argv) < 2:
        print(Fore.RED + "Помилка: потрібно вказати шлях до директорії.\n"
              "Приклад: python hw03.py /шлях/до/директорії")
        sys.exit(1)

    dir_path = Path(sys.argv[1])

    if not dir_path.exists():
        print(Fore.RED + f"Error: path '{dir_path}' does not exist")
        sys.exit(1)
    if not dir_path.is_dir():
        print(Fore.RED + f"Error: path '{dir_path}' is not a directory")
        sys.exit(1)

    # Виводимо структуру
    print(Fore.YELLOW + f"Directory structure: {dir_path}\n" + Style.RESET_ALL)
    print_directory_structure(dir_path)


if __name__ == "__main__":
    main()

# Run: python3 -m venv venv
# To activate: source venv/bin/activate
# Install colorama : pip install colorama
# Execute from goit-pycore-hw-04: python task_3/task_3.py .