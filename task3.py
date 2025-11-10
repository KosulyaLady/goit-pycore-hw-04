import sys
from pathlib import Path
from colorama import Fore, init

# авто-скидання кольорів
init(autoreset=True)


def main():
    """
    Якщо шлях передано як аргумент — використовуємо його (вимога ДЗ).
    Якщо ні — делікатно працюємо з поточною текою (зручно для `Current File`).
    """
    if len(sys.argv) >= 2:
        path_obj = Path(sys.argv[1])
    else:
        print(Fore.YELLOW + " Шлях не вказано. Використовую поточну директорію.\n")
        path_obj = Path.cwd()

    # валідація шляху
    if not path_obj.exists():
        exit_with_error("No such directory")
    if not path_obj.is_dir():
        exit_with_error("Path not for directory")

    # аналіз і вивід
    structure = build_structure(path_obj)
    print(Fore.CYAN + f"📂 Структура директорії: {path_obj}\n")
    output_structure(structure)


def build_structure(path: Path) -> dict:
    """
    Повертає словник:
      { "folder": {...}, "file.txt": False, ... }
    """
    result: dict[str, dict | bool] = {}

    try:
        items = sorted(path.iterdir(), key=lambda p: (not p.is_dir(), p.name.lower()))
    except PermissionError:
        # якщо немає доступу — показати як порожню теку
        return result

    for item in items:
        if item.is_dir():
            inside = build_structure(item)  # рекурсія
        else:
            inside = False
        result[item.name] = inside

    return result


def output_structure(structure: dict, indent: str = "") -> None:
    for name, content in structure.items():
        prefixed = indent + name
        if isinstance(content, dict):
            print_dir(prefixed)
            output_structure(content, indent + "    ")
        else:
            print_file(prefixed)


def print_dir(name: str) -> None:
    print(Fore.BLUE + name + "/")


def print_file(name: str) -> None:
    print(Fore.GREEN + name)


def exit_with_error(msg: str) -> None:
    print(Fore.RED + "Error: " + msg)
    sys.exit(1)


if __name__ == "__main__":
    main()
