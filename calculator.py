import tkinter as tk

def calculate_interest():
    try:
        percent = float(percent_entry.get()) / 100
        money = float(money_entry.get())
        period = float(period_entry.get())
        res_p = (money * percent) * period
        result_label.config(text=f"От займа: {money}\nС %: {percent*100}%\nНа период: {period}\nПереплата: {res_p}")
    except ValueError:
        result_label.config(text="Ошибка: Введите корректные числа.")
    except Exception as e:
        result_label.config(text=f"Ошибка: {e}")

root = tk.Tk()
root.title("Вычислитель кредита")

percent_label = tk.Label(root, text="Процентная ставка (%):")
percent_label.pack()
percent_entry = tk.Entry(root)
percent_entry.pack()

money_label = tk.Label(root, text="Сумма займа:")
money_label.pack()
money_entry = tk.Entry(root)
money_entry.pack()

period_label = tk.Label(root, text="Срок (годы):")
period_label.pack()
period_entry = tk.Entry(root)
period_entry.pack()

calculate_button = tk.Button(root, text="Вычислить", command=calculate_interest)
calculate_button.pack()

result_label = tk.Label(root, text="")
result_label.pack()

root.mainloop()