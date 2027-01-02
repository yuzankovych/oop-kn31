from datetime import datetime

student_name = "Юра Занкович"
group = "КН-31"
favorite_city = "Львів"
now = datetime.now()

print(f"{student_name}, група {group}")
print(f"Почав вивчати Python у місті {favorite_city}.")
print(f"Дата запуску програми: {now.strftime('%Y-%m-%d %H:%M')}")
