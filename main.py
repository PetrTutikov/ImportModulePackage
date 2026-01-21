from datetime import datetime
import cowsay
from application.salary import calculate_salary
from application.db.people import get_employees

if __name__ == '__main__':
    current_date = datetime.now().strftime('%Y-%m-%d')
    print(f"Текущая дата: {current_date}\n")

    calculate_salary()
    get_employees()

    print("\n--- Демонстрация пакета cowsay ---")
    cowsay.cow("Я корова, и я знаю Python!")