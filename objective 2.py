# Проста програма: зчитати назви розділів, відсортувати, прибрати дублікати і показати результат

def main():
    n_raw = input("Введіть кількість розділів (ціле число від 1 до 20): ").strip()
    # перевіряємо, чи це число
    try:
        n_float = float(n_raw)
    except ValueError:
        print("Помилка: введено не число.")
        return

    # перевіряємо дробове
    if not n_float.is_integer():
        print("Помилка: потрібно ввести ціле число (не дробове).")
        return

    n = int(n_float)
    if n <= 0 or n > 20:
        print("Помилка: число має бути від 1 до 20.")
        return

    print("Оберіть метод сортування:")
    print("  1 - за зростанням (A→Z, нечутливо до регістру)")
    print("  2 - за спаданням (Z→A, нечутливо до регістру)")
    print("  3 - за довжиною назви (короткі→довгі), при рівній довжині — алфавітно")
    method = input("Ваш вибір (1/2/3): ").strip()
    if method not in ("1", "2", "3"):
        print("Помилка: вибір має бути 1, 2 або 3.")
        return

    sections = []
    for i in range(1, n + 1):
        # повторюємо запит, якщо користувач намагається ввести пусту назву
        while True:
            name = input(f"Назва розділу {i}: ").strip()
            if name == "":
                print("Назва не може бути порожньою — введіть ще раз.")
            else:
                sections.append(name)
                break

    # сортування за вибором
    if method == "1":
        sections.sort(key=lambda s: s.lower())
    elif method == "2":
        sections.sort(key=lambda s: s.lower(), reverse=True)
    else:  # method == "3"
        sections.sort(key=lambda s: (len(s), s.lower()))

    # видаляємо дублікати (нечутливо до регістру), зберігаючи першу появу
    seen = set()
    unique = []
    for s in sections:
        k = s.lower()
        if k not in seen:
            unique.append(s)
            seen.add(k)

    # виводимо результат
    print("\nРезультат (після сортування і видалення дублікатів):")
    for idx, name in enumerate(unique, start=1):
        print(f"{idx}. {name}")

if __name__ == "__main__":
    main()
