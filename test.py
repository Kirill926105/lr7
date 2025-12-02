print("=" * 50)
print("ТЕСТ ПАКЕТА COLLISION")
print("=" * 50)

# Проверка 1: Импорт
try:
    from collision import isCorrectRect
    print("Импорт успешен!")
except ImportError as e:
    print(f"Ошибка импорта: {e}")
    exit(1)

# Проверка 2: Работа функции
test1 = [(-3.4, 1), (9.2, 10)]
test2 = [(-7, 9), (3, 6)]

result1 = isCorrectRect(test1)
result2 = isCorrectRect(test2)

print(f"\nТест 1: {test1}")
print(f"Ожидается: True")
print(f"Получено:  {result1}")
print(f"Верно" if result1 == True else "Неверно")

print(f"\nТест 2: {test2}")
print(f"Ожидается: False")
print(f"Получено:  {result2}")
print(f"Верно" if result2 == False else "Неверно")

print("\n" + "=" * 50)
print("ТЕСТ ЗАВЕРШЕН")
print("=" * 50)