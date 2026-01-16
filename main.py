import tkinter as tk
from tkinter import ttk

def calculate_bmi():
    try:
        weight = float(entry_weight.get())
        height = float(entry_height.get()) / 100  # переводим в метры
        bmi = weight / (height ** 2)
        result_label.config(text=f"Ваш ИМТ: {bmi:.2f}")

        if bmi < 16.0:
            category = "Выраженный дефицит массы тела"
        elif 16.0 <= bmi < 18.5:
            category = "Недостаточная масса тела"
        elif 18.5 <= bmi < 25.0:
            category = "Нормальная масса тела"
        elif 25.0 <= bmi < 30.0:
            category = "Избыточная масса тела"
        elif 30.0 <= bmi < 35.0:
            category = "Ожирение I степени"
        elif 35.0 <= bmi < 40.0:
            category = "Ожирение II степени"
        else:
            category = "Ожирение III степени"

        category_label.config(text=f"Категория: {category}")
    except ValueError:
        category_label.config(text="Ошибка: введите корректные значения")

# Создаем главное окно
root = tk.Tk()
root.title("Калькулятор ИМТ")
root.geometry("400x300")  # Увеличиваем размер окна

# Виджеты для ввода
label_weight = tk.Label(root, text="Вес (кг):", font=('Arial', 12))
label_weight.pack(pady=5)
entry_weight = tk.Entry(root, font=('Arial', 12))
entry_weight.pack(pady=5)

label_height = tk.Label(root, text="Рост (см):", font=('Arial', 12))
label_height.pack(pady=5)
entry_height = tk.Entry(root, font=('Arial', 12))
entry_height.pack(pady=5)

# Кнопка расчета
calculate_button = tk.Button(root, text="Рассчитать ИМТ", command=calculate_bmi, font=('Arial', 12))
calculate_button.pack(pady=10)

# Метки для вывода результата
result_label = tk.Label(root, text="Ваш ИМТ: ", font=('Arial', 12, 'bold'))
result_label.pack(pady=5)

category_label = tk.Label(root, text="Категория: ", font=('Arial', 12))
category_label.pack(pady=5)

# Запуск главного цикла
root.mainloop()
