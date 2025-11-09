from datetime import datetime, timedelta

def get_upcoming_birthdays(users):
    
    """Визначає, кого з колег потрібно привітати протягом наступних 7 днів."""
    
    # Отримуємо поточну дату
    today = datetime.today().date()
    upcoming = []
    
    for user in users:
        # Перетворюємо дату народження з рядка
        birthday = datetime.strptime(user["birthday"], "%Y.%m.%d").date()
        
        # Визначаємо дату народження в цьому році
        birthday_this_year = birthday.replace(year=today.year)
        
        # Якщо день народження вже минув, беремо наступний рік
        if birthday_this_year < today:
            birthday_this_year = birthday_this_year.replace(year=today.year + 1)
        
        # Перевіряємо, чи день народження в межах 7 днів
        days_until_birthday = (birthday_this_year - today).days
        
        if 0 <= days_until_birthday <= 7:
            # Перевіряємо, чи день народження припадає на вихідний
            congratulation_date = birthday_this_year
            
            # Якщо субота (5) або неділя (6), переносимо на понеділок
            if birthday_this_year.weekday() == 5:  # Субота
                congratulation_date = birthday_this_year + timedelta(days=2)
            elif birthday_this_year.weekday() == 6:  # Неділя
                congratulation_date = birthday_this_year + timedelta(days=1)
            
            # Додаємо до списку
            upcoming.append({
                "name": user["name"],
                "congratulation_date": congratulation_date.strftime("%Y.%m.%d")
            })
    
    return upcoming


# Приклад використання
users = [
    {"name": "John Doe", "birthday": "1985.01.23"},
    {"name": "Jane Smith", "birthday": "1990.01.27"},
    {"name": "Alex Johnson", "birthday": "1988.10.05"},
    {"name": "Maria Garcia", "birthday": "1992.10.19"},
    {"name": "Wei Chen", "birthday": "1983.11.07"},
    {"name": "Olga Ivanova", "birthday": "1995.11.29"},
    {"name": "Liam O'Connor", "birthday": "1987.03.14"},
    {"name": "Aisha Khan", "birthday": "1993.07.22"},
    {"name": "Pierre Dubois", "birthday": "1981.11.14"},
    {"name": "Sofia Rossi", "birthday": "1998.12.08"},
]


upcoming_birthdays = get_upcoming_birthdays(users)
print("Список привітань на цьому тижні:", upcoming_birthdays)