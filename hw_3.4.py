from datetime import datetime, date, timedelta


def get_upcoming_birthdays(users):
    result = []

    today = date.today()

    for user in users:
        name = user["name"]
        birthday_str = user["birthday"]

        birthday_datetime = datetime.strptime(birthday_str, "%Y.%m.%d")
        birthday_date = birthday_datetime.date()

        birthday_this_year = birthday_date.replace(year=today.year)

        if birthday_this_year < today:
            birthday_this_year = birthday_this_year.replace(year=today.year + 1)

        delta = birthday_this_year - today
        days_difference = delta.days

        if days_difference >= 0 and days_difference <= 7:
            congratulation_date = birthday_this_year

            weekday = congratulation_date.weekday()

            if weekday == 5:
                congratulation_date = congratulation_date + timedelta(days=2)
            elif weekday == 6:
                congratulation_date = congratulation_date + timedelta(days=1)

            congratulation_date_str = congratulation_date.strftime("%Y.%m.%d")

            result.append(
                {
                    "name": name,
                    "congratulation_date": congratulation_date_str
                }
            )

    return result

# приклад використання
if __name__ == "__main__":
    users = [
        {"name": "Ростислав Відерко", "birthday": "1988.03.24"},
        {"name": "Олександра Літвінова", "birthday": "1990.02.22"},
        {"name": "Павло Рудовський", "birthday": "1955.02.19"},
    ]

    upcoming_birthdays = get_upcoming_birthdays(users)
    print("Список привітань на цьому тижні:", upcoming_birthdays)