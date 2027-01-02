# Дослідження вбудованих констант Python: значення та тип
constants = [
    ("True", True),
    ("False", False),
    ("None", None),
    ("Ellipsis", Ellipsis),
    ("__debug__", __debug__),
]

print("Студент: Юра Занкович, група: КН-31")
print("Значення та типи вбудованих констант Python:\n")
for name, value in constants:
    print(f"{name}: значення = {value!r}, тип = {type(value)}")
