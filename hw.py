 #завдання 1. 
from datetime import datetime, date
def get_days_from_today(date_str):
    try:
        target_datetime = datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError:
        return None

    target_date = target_datetime.date()
    today = date.today()
    riznycya = today - target_date
    return riznycya.days
print (get_days_from_today("2021-01-11"))

#Завдання 2
import random

def get_numbers_ticket(min_value, max_value, quantity):
    if min_value < 1 or max_value > 1000:
        return[]
    if min_value > max_value:
        return[]
    available_numbers = max_value-min_value+1
    if quantity < 1 or quantity > available_numbers:
        return []
    random_numbers = random.sample(range(min_value, max_value +1), quantity)
    random_numbers.sort()
    return random_numbers
lot_numbers = get_numbers_ticket (1, 49, 6)
print("рандомні числа (від 1 до 49, 6 шт)", lot_numbers)

#завдання 3
import re
def normal_phone(phone_number):
    clean = phone_number.strip()
    digits_only = re.sub(r"\D", "", clean)
    if digits_only.startswith("380"):
        normal = "+" + digits_only
    else:
        normal = "+38" + digits_only
    return normal
print(normal_phone(" 0675678186 "))