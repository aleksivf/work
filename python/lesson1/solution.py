import random

default_size = 100

print("Введите число")
try :
    numbers_total = int(input())
except Exception as a:
        print(f"Вы ввели неверное число, использую {default_size} по умолчанию")
        numbers_total = default_size
print(f"Элементов всего {numbers_total}\n")

numbers = []
integers = []
for i in range(numbers_total):
    numbers.append(int(random.random()*50)*2)
    integers.append(random.randint(1, 100)-50)

print(numbers)
print(integers)
