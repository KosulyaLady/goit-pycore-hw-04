def parse_input(user_input: str):
    """Розбирає введений рядок на команду та аргументи."""
    if not user_input.strip():
        return "", []
    cmd, *args = user_input.split()
    return cmd.strip().lower(), args


def add_contact(args: list[str], contacts: dict) -> str:
    """add [name] [phone] — додає контакт."""
    if len(args) < 2:
        print("Щоб додати новий контакт, введи наступне:")
        name = input("  → Ім’я: ").strip()
        phone = input("  → Номер телефону (тільки цифри, без +): ").strip()
    else:
        name, phone = args

    if not phone.isdigit():
        return " Номер телефону має містити лише цифри."

    if name in contacts:
        return f" Контакт '{name}' вже існує. Використай 'change' для оновлення."
    contacts[name] = phone
    return f" Контакт '{name}' додано з номером {phone}."


def change_contact(args: list[str], contacts: dict) -> str:
    """change [name] [phone] — змінює номер."""
    if len(args) < 2:
        print("Щоб змінити номер, введи:")
        name = input("  → Ім’я: ").strip()
        phone = input("  → Новий номер телефону: ").strip()
    else:
        name, phone = args

    if name not in contacts:
        return f" Контакт '{name}' не знайдено. Спочатку додай його командою 'add'."
    contacts[name] = phone
    return f" Контакт '{name}' оновлено з новим номером {phone}."


def show_phone(args: list[str], contacts: dict) -> str:
    """phone [name] — показує номер."""
    if not args:
        name = input("Введи ім’я контакту: ").strip()
    else:
        name = args[0]

    if name not in contacts:
        return f" Контакт '{name}' не знайдено."
    return f" {name}: {contacts[name]}"


def show_all(contacts: dict) -> str:
    """all — показує всі контакти."""
    if not contacts:
        return " У тебе ще немає збережених контактів."
    result = " Усі контакти:\n"
    for name, phone in contacts.items():
        result += f"  • {name}: {phone}\n"
    return result.strip()


def help_message() -> str:
    """help — показує підказку з командами."""
    return (
        "\n Команди, які я розумію:\n"
        "  hello                       → Привітатись\n"
        "  add [ім’я] [номер]           → Додати новий контакт\n"
        "  change [ім’я] [новий номер]  → Змінити існуючий номер\n"
        "  phone [ім’я]                 → Показати номер контакту\n"
        "  all                          → Показати всі збережені контакти\n"
        "  help                         → Показати цю підказку\n"
        "  exit / close                 → Вийти з програми\n"
        "\n Приклад:\n"
        "  add Olga 380974300702\n"
        "  phone Olga\n"
        "  change Olga 380501112233\n"
    )


def main():
    """Основна функція — цикл CLI-бота."""
    contacts: dict[str, str] = {}
    print(" Привіт! Я твій асистент-бот.")
    print("Можу допомогти з контактами — додати, змінити, показати або видалити.")
    print(" Напиши 'hello', щоб почати спілкування, або введи 'help', щоб побачити всі команди.")

    while True:
        user_input = input("\nВведи команду: ").strip()
        command, args = parse_input(user_input)

        if command in ("close", "exit"):
            print(" До зустрічі! Гарного дня!")
            break
        elif command == "hello":
            print("Привіт! Чим можу допомогти?")
            print("Мої можливості: add, change, phone, all, help, exit")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all(contacts))
        elif command == "help":
            print(help_message())
        else:
            print(" Невідома команда. Напиши 'help', щоб побачити список можливих дій.")


if __name__ == "__main__":
    main()
