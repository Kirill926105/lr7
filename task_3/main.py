import json
import os

print("start code ...")

# === Имя файла, где хранятся записи ===
file_name = "cities.json"

# === Если файла нет — создаём с 5 готовыми записями ===
if not os.path.exists(file_name):
    start_data = [
        {"id": 1, "name": "Минск", "country": "Беларусь", "is_big": True, "people_count": 2000000},
        {"id": 2, "name": "Гродно", "country": "Беларусь", "is_big": False, "people_count": 370000},
        {"id": 3, "name": "Москва", "country": "Россия", "is_big": True, "people_count": 12500000},
        {"id": 4, "name": "Париж", "country": "Франция", "is_big": True, "people_count": 2148000},
        {"id": 5, "name": "Прага", "country": "Чехия", "is_big": True, "people_count": 1330000}
    ]
    with open(file_name, "w", encoding="utf-8") as f:
        json.dump(start_data, f, ensure_ascii=False, indent=4)

# === Считаем текущее количество операций ===
operation_count = 0

# === Основной цикл программы ===
while True:
    print("\nМеню:")
    print("1 — Вывести все записи")
    print("2 — Вывести запись по полю (id)")
    print("3 — Добавить запись")
    print("4 — Удалить запись по полю (id)")
    print("5 — Выйти из программы")

    choice = input("Выберите пункт меню (1-5): ").strip()

    # === 1. Вывести все записи ===
    if choice == "1":
        with open(file_name, "r", encoding="utf-8") as f:
            cities = json.load(f)

        print("\n=== Все записи ===")
        for city in cities:
            print(f'ID: {city["id"]}, Город: {city["name"]}, Страна: {city["country"]}, '
                  f'Крупный: {city["is_big"]}, Население: {city["people_count"]}')

    # === 2. Вывести запись по id ===
    elif choice == "2":
        city_id = input("Введите id города: ").strip()
        if not city_id.isdigit():
            print("Ошибка: id должен быть числом!")
            continue

        with open(file_name, "r", encoding="utf-8") as f:
            cities = json.load(f)

        found = False
        for index, city in enumerate(cities):
            if city["id"] == int(city_id):
                print("\n=== Найдена запись ===")
                print(f"Позиция в файле: {index}")
                print(f'ID: {city["id"]}, Город: {city["name"]}, Страна: {city["country"]}, '
                      f'Крупный: {city["is_big"]}, Население: {city["people_count"]}')
                found = True
                break

        if not found:
            print("Предупреждение: запись с таким id не найдена.")

    # === 3. Добавить запись ===
    elif choice == "3":
        with open(file_name, "r", encoding="utf-8") as f:
            cities = json.load(f)

        try:
            new_id = int(input("Введите id нового города: "))
            new_name = input("Введите название города: ").strip()
            new_country = input("Введите страну: ").strip()
            new_people = int(input("Введите количество жителей: "))

            is_big = new_people > 100000  # логическое поле

            new_city = {
                "id": new_id,
                "name": new_name,
                "country": new_country,
                "is_big": is_big,
                "people_count": new_people
            }

            cities.append(new_city)

            with open(file_name, "w", encoding="utf-8") as f:
                json.dump(cities, f, ensure_ascii=False, indent=4)

            operation_count += 1
            print("✅ Запись успешно добавлена!")

        except ValueError:
            print("Ошибка: введены некорректные данные!")

    # === 4. Удалить запись по id ===
    elif choice == "4":
        city_id = input("Введите id города для удаления: ").strip()
        if not city_id.isdigit():
            print("Ошибка: id должен быть числом!")
            continue

        with open(file_name, "r", encoding="utf-8") as f:
            cities = json.load(f)

        found = False
        for city in cities:
            if city["id"] == int(city_id):
                cities.remove(city)
                found = True
                break

        if found:
            with open(file_name, "w", encoding="utf-8") as f:
                json.dump(cities, f, ensure_ascii=False, indent=4)
            operation_count += 1
            print("✅ Запись успешно удалена!")
        else:
            print("Предупреждение: запись с таким id не найдена.")

    # === 5. Выйти из программы ===
    elif choice == "5":
        print(f"\nКоличество выполненных операций с записями: {operation_count}")
        break

    # === Некорректный выбор ===
    else:
        print("Ошибка: такого пункта меню нет!")

print("end code ...")
