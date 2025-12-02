# Лабораторная работа №9 - Кульбицкий (Вариант 5)

import json
import os

# Переменные
FILE = "cities.json"     # Имя файла для хранения данных
operations = 0           # Счётчик выполненных операций

# Функция 1: Загрузка данных
def load():
    """Загружает все данные из JSON файла в программу"""
    try:
        # Открываем файл для чтения
        with open(FILE, "r", encoding="utf-8") as f:
            return json.load(f)  # Преобразуем JSON в список Python
    except:
        # Если файла нет или он поврежден - возвращаем пустой список
        return []

# Функция 2: Сохранение данных
def save(data):
    """Сохраняет данные из программы в JSON файл"""
    with open(FILE, "w", encoding="utf-8") as f:
        # Преобразуем список Python в JSON и записываем в файл
        json.dump(data, f, ensure_ascii=False, indent=2)

# Функция 3: Создание начального файла
def init_file():
    """Создает файл с 5 городами, если он не существует"""
    if not os.path.exists(FILE):  # Проверяем, есть ли файл
        print("Файла нет - создаю...")
        data = [
            {"id": 1, "name": "Минск", "country": "Беларусь", "is_big": True, "people_count": 2000000},
            {"id": 2, "name": "Гродно", "country": "Беларусь", "is_big": False, "people_count": 370000},
            {"id": 3, "name": "Москва", "country": "Россия", "is_big": True, "people_count": 12500000},
            {"id": 4, "name": "Париж", "country": "Франция", "is_big": True, "people_count": 2148000},
            {"id": 5, "name": "Прага", "country": "Чехия", "is_big": True, "people_count": 1330000}
        ]
        save(data)  # Сохраняем начальные данные
    else:
        print("Файл уже существует - пропускаю создание")

# Функция 4: Показать меню
def show_menu():
    """Выводит меню программы и получает выбор пользователя"""
    print("\nМеню программы:")
    print("1. Все записи")          # Пункт 1
    print("2. Найти по ID")         # Пункт 2
    print("3. Добавить")            # Пункт 3
    print("4. Удалить по ID")       # Пункт 4
    print("5. Выход")               # Пункт 5
    return input("Выберите: ")      # Возвращаем выбор пользователя

# Функция 5: Показать все города
def show_all():
    """Выводит на экран все города из базы данных"""
    cities = load()  # Загружаем данные
    
    if not cities:  # Если список пустой
        print("\nНет записей!")
        return
    
    print("\nСписок городов:")
    # Перебираем все города и выводим информацию
    for city in cities:
        big = "Да" if city["is_big"] else "Нет"  # Преобразуем True/False в Да/Нет
        print(f"ID: {city['id']}, Город: {city['name']}, Страна: {city['country']}, "
              f"Крупный: {big}, Население: {city['people_count']}")

# Функция 6: Найти по ID
def find_by_id():
    """Ищет город по ID и показывает его данные"""
    cities = load()  # Загружаем данные
    
    try:
        # Пытаемся преобразовать ввод в число
        city_id = int(input("\nВведите ID города: "))
    except:
        # Если не получилось - выводим ошибку
        print("Ошибка! ID должен быть числом.")
        return
    
    # Ищем город с нужным ID
    for i, city in enumerate(cities):
        if city["id"] == city_id:
            # Если нашли - выводим информацию
            print(f"\nНайдено на позиции {i}:")
            print(f"ID: {city['id']}")
            print(f"Город: {city['name']}")
            print(f"Страна: {city['country']}")
            print(f"Население: {city['people_count']}")
            return  # Выходим из функции
    
    # Если не нашли
    print("Город не найден!")

# Функция 7: Добавить город
def add_city():
    """Добавляет новый город в базу данных"""
    global operations  # Используем глобальную переменную для подсчёта операций
    cities = load()    # Загружаем текущие данные
    
    print("\nДобавление города:")
    
    try:
        # Шаг 1: Ввод ID
        new_id = int(input("ID: "))
        
        # Проверяем, нет ли уже города с таким ID
        for city in cities:
            if city["id"] == new_id:
                print("Город с таким ID уже существует!")
                return  # Выходим если ID занят
        
        # Шаг 2: Ввод остальных данных
        name = input("Название: ")
        country = input("Страна: ")
        people = int(input("Население: "))
        
        # Шаг 3: Автоматическое определение is_big
        # Если население > 100000 - город крупный
        is_big = people > 100000
        
        # Шаг 4: Создаём словарь с новым городом
        new_city = {
            "id": new_id,
            "name": name,
            "country": country,
            "is_big": is_big,
            "people_count": people
        }
        
        # Шаг 5: Добавляем и сохраняем
        cities.append(new_city)      # Добавляем в список
        save(cities)                 # Сохраняем в файл
        operations += 1              # Увеличиваем счётчик операций
        
        print(f"Город '{name}' добавлен!")
        
    except:
        # Если где-то ошибка ввода
        print("Ошибка ввода данных!")

# Функция 8: Удалить город
def delete_city():
    """Удаляет город из базы данных по ID"""
    global operations  # Используем глобальную переменную
    cities = load()    # Загружаем данные
    
    try:
        # Получаем ID для удаления
        city_id = int(input("\nВведите ID для удаления: "))
    except:
        print("Ошибка! ID должен быть числом.")
        return
    
    # Ищем город с нужным ID
    for i, city in enumerate(cities):
        if city["id"] == city_id:
            # Удаляем город из списка
            deleted = cities.pop(i)
            save(cities)            # Сохраняем изменения
            operations += 1         # Увеличиваем счётчик
            print(f"Город '{deleted['name']}' удалён!")
            return  # Выходим из функции
    
    # Если не нашли
    print("Город не найден!")

# Функция 9: Главная функция
def main():
    """Основная функция, которая управляет всей программой"""
    print("Программа 'Города'")
    init_file()  # Создаём файл если его нет
    
    # Бесконечный цикл меню
    while True:
        choice = show_menu()  # Показываем меню и получаем выбор
        
        # Обрабатываем выбор пользователя
        if choice == "1":
            show_all()        # Показать все города
        elif choice == "2":
            find_by_id()      # Найти по ID
        elif choice == "3":
            add_city()        # Добавить город
        elif choice == "4":
            delete_city()     # Удалить город
        elif choice == "5":
            # Выход из программы
            print(f"\nВсего операций: {operations}")
            print("Выход...")
            break  # Выходим из цикла
        else:
            # Неправильный ввод
            print("Неверный выбор!")

# Запуск программы
if __name__ == "__main__":
    main()  # Запускаем главную функцию