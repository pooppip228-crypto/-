import tkinter as tk
import requests
import subprocess 

def convert_currency():
   
    amount = float(entry.get())
    base_currency = base_currency_var.get()
    target_currency = target_currency_var.get()

    try:
        
        response = requests.get(f"https://api.exchangerate-api.com/v4/latest/{base_currency}")
        response.raise_for_status()
        data = response.json()
        conversion_rate = data['rates'][target_currency]
        converted_amount = amount * conversion_rate
        result_label.config(text=str(converted_amount))
    except requests.exceptions.RequestException as e:
        result_label.config(text=f"Ошибка подключения к API: {e}")
    except KeyError:
        result_label.config(text="Ошибка: Валюта не найдена")


window = tk.Tk()
window.title("CuC")



label1 = tk.Label(window, text="Сумма:")
label1.pack()

entry = tk.Entry(window)
entry.pack()

label2 = tk.Label(window, text="Из валюты:")
label2.pack()

base_currency_var = tk.StringVar(window)
base_currency_var.set("USD")

base_currency_dropdown = tk.OptionMenu(window, base_currency_var, "USD", "EUR", "GBP", "INR", "RUB")
base_currency_dropdown.pack()

label3 = tk.Label(window, text="В валюту:")
label3.pack()

target_currency_var = tk.StringVar(window)
target_currency_var.set("EUR")

target_currency_dropdown = tk.OptionMenu(window, target_currency_var, "USD", "EUR", "GBP", "INR", "RUB")
target_currency_dropdown.pack()

label4 = tk.Label(window, text="Результат:")
label4.pack()

result_label = tk.Label(window, text="")
result_label.pack()

button = tk.Button(window, text="Конвертировать", command=convert_currency)
button.pack()


window.mainloop()