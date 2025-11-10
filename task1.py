from pathlib import Path


def total_salary(path: str) -> tuple[int, float]:
    """
    Функція аналізує файл із зарплатами розробників і повертає:
    (загальна сума зарплат, середня зарплата)
    Формат файлу: Ім’я Прізвище,зарплата
    """

    file_path = Path(path)

    # якщо файл не існує
    if not file_path.exists() or not file_path.is_file():
        print(" Файл не знайдено.")
        return 0, 0.0

    total = 0  # сума всіх зарплат
    count = 0  # кількість розробників

    try:
        # читаємо файл за допомогою менеджера контексту
        with file_path.open(encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue  # пропускаємо порожні рядки

                try:
                    # розділяємо рядок за комою: "Ім'я,зарплата"
                    _, salary = line.split(",", maxsplit=1)
                    total += int(salary)
                    count += 1
                except ValueError:
                    # якщо рядок некоректний — пропускаємо його
                    print(f"⚠ Пропущено некоректний рядок: {line}")
                    continue

        # обчислюємо середню зарплату
        average = total / count if count > 0 else 0.0
        return total, average

    except Exception as e:
        print(f" Помилка при читанні файлу: {e}")
        return 0, 0.0


if __name__ == "__main__":
    # Приклад тестового файлу
    total, average = total_salary("salary_file.txt")
    print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average:.2f}")
