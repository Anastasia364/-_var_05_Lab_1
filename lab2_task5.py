# вводимо числа
nums = input("Введіть числа через пробіл: ").split()

# перевіримо, що всі – цілі
for x in nums:
    if not x.lstrip("-").isdigit():
        raise ValueError("Помилка: всі елементи мають бути цілими!")

nums = list(map(int, nums))

m = int(input("Введіть кількість рядків m: "))
n = int(input("Введіть кількість стовпців n: "))

if len(nums) != m * n:
    raise ValueError("Кількість чисел не відповідає розміру матриці!")

# формування [m][n]
matrix = [nums[i*n:(i+1)*n] for i in range(m)]

print("Початкова матриця:")
for row in matrix:
    print(row)

# відображення по горизонталі
flipped = matrix[::-1]

print("Матриця після відображення відносно горизонтальної осі:")
for row in flipped:
    print(row)
