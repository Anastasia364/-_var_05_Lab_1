# вихідні дані (можна зробити вводом)
cars = {
    "AA1234BB": ["Toyota", "Коваль"],
    "BC5678CA": ["BMW", "Іванов"],
    "AE1111PP": ["Toyota", "Мельник"],
    "KA2222AK": ["Audi", "Шевченко"],
}

# пошук власника за номером
number = input("Введіть номер авто: ")

if number in cars:
    print(f"Власник авто {number}: {cars[number][1]}")
else:
    print("Авто з таким номером не знайдено.")

# статистика марок
brands = [info[0] for info in cars.values()]
unique_brands = set(brands)

print(f"Унікальні марки ({len(unique_brands)}): {', '.join(unique_brands)}")
