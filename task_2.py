import random

def get_numbers_ticket(min, max, quantity):
    
    """Генерує набір унікальних випадкових чисел для лотереї."""
    
    # Перевірка валідності вхідних параметрів
    if min < 1 or max > 1000:
        return []
    
    if quantity < 1 or quantity > (max - min + 1):
        return []
    
    if min > max:
        return []
    
    # Генеруємо унікальні випадкові числа
    numbers = random.sample(range(min, max + 1), quantity)
    
    # Сортуємо і повертаємо список
    return sorted(numbers)


lottery_numbers = get_numbers_ticket(1, 49, 6)
print("Ваші лотерейні числа:", lottery_numbers)