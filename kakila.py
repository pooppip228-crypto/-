import tkinter as tk
import datetime

def save_note():
    
    _now = datetime.datetime.now()
    date_str = f"[{_now.year}]"
    date_str1 = f"[{_now.month}]"
    date_str2 = f"[{_now.day}]"
    text = note_entry.get("1.0", tk.END) 
    try:
        with open('test_loga.txt', 'a') as fp:
            fp.write(f'\n {date_str + date_str1 + date_str2} : {text}')
        result_label.config(text="Заметка сохранена!")
    except Exception as e:
        result_label.config(text=f"Ошибка: {e}") 

root = tk.Tk()
root.title("Заметки")

note_label = tk.Label(root, text="Введите вашу заметку:")
note_label.pack()
note_entry = tk.Text(root, width=40, height=10)
note_entry.pack()

save_button = tk.Button(root, text="Сохранить заметку", command=save_note)
save_button.pack()

result_label = tk.Label(root, text="")
result_label.pack()

root.mainloop()