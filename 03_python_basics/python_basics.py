# Базові типи даних
student = "Юра Занкович"
course = 3
avg_score = 4.6
is_active = True

topics = ["списки", "словники", "цикли", "функції"]
grades = {"Python": 5, "Мережі": 4, "БД": 5}

print("Студент:", student, "| курс:", course, "| середній бал:", avg_score)
print("Активний:", is_active)

# Цикл і умова
for topic in topics:
    print(f"- Вивчаю тему: {topic}")

print("\nОцінки за предметами:")
for subject, mark in grades.items():
    label = "відмінно" if mark == 5 else "добре"
    print(f"  {subject}: {mark} ({label})")

# Обробка помилки ділення на нуль
for divisor in [2, 0]:
    try:
        value = 20 / divisor
        print(f"20 / {divisor} = {value}")
    except ZeroDivisionError:
        print("Помилка: ділити на нуль не можна")

# Робота з файлом
note_path = "note_yurii.txt"
with open(note_path, "w", encoding="utf-8") as f:
    f.write("Юра Занкович, КН-31\n")
    f.write("Нотатка для лабораторної роботи Основи Python.\n")

with open(note_path, "r", encoding="utf-8") as f:
    print("\nВміст файлу:")
    print(f.read().strip())

# Lambda-функція
square = lambda x: x * x
numbers = [2, 4, 6]
print("\nКвадрати чисел:", [square(n) for n in numbers])
