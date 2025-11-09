from datetime import datetime

def get_days_from_today(date):

    """Розраховує кількість днів між заданою датою і поточною."""

    try:
        # Перетворюємо рядок у об'єкт datetime
        given_date = datetime.strptime(date, '%Y-%m-%d').date()
        
        # Отримуємо поточну дату
        today = datetime.today().date()
        
        # Розраховуємо різницю
        difference = today - given_date
        
        # Повертаємо кількість днів як ціле число
        return difference.days
    
    except ValueError as e:
        # Обробка помилок формату дати
        raise ValueError(f"Неправильний формат дати. Очікується 'РРРР-ММ-ДД': {e}")


print(get_days_from_today("2023-07-28"))