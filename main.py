from datetime import datetime, timedelta


def generate_schedule(days: int, work_days: int, rest_days: int, start_date: datetime):

    if not all([days, work_days, rest_days, start_date]):
        raise ValueError("Все входные значения должны быть заданы")

    schedule = []

    work_days_counter = rest_days_counter = 0

    for i in range(days):
        if work_days_counter < work_days:
            schedule.append(start_date + timedelta(days=i))
            work_days_counter += 1
        else:
            rest_days_counter += 1
            if rest_days_counter == rest_days:
                work_days_counter = rest_days_counter = 0

    return schedule


# Перевірка
if __name__ == "__main__":
    result = generate_schedule(
        days=5, work_days=2, rest_days=1, start_date=datetime(2020, 1, 30)
    )

    for d in result:
        print(d)
