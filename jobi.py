import tkinter as tk
import subprocess
import hashlib
import os

def hash_password(password):

    return hashlib.sha256(password.encode()).hexdigest()

def verify_password(stored_hash, password):

    return stored_hash == hash_password(password)

def register():
    username = register_username_entry.get()
    password = register_password_entry.get()

    if username and password:
        hashed_password = hash_password(password)
        with open("users.txt", "a") as f:
            f.write(f"{username}:{hashed_password}\n")
        register_message_label.config(text="Регистрация успешна!")
    else:
        register_message_label.config(text="Заполните все поля")

def login():
    username = login_username_entry.get()
    password = login_password_entry.get()

    if username and password:
        try:
            with open("users.txt", "r") as f:
                for line in f:
                    u, h = line.strip().split(":")
                    if u == username and verify_password(h, password):
                        login_message_label.config(text="Вход успешен!")
                        show_main_menu()
                        return
            login_message_label.config(text="Неверные учетные данные")
        except FileNotFoundError:
            login_message_label.config(text="Пользователь не найден")
    else:
        login_message_label.config(text="Заполните все поля")

def run_calculator():
    subprocess.Popen(["python", "calculator.py"])  

def run_converter():
    subprocess.Popen(["python", "kikaky.pyi"])  

def run_notes():
    subprocess.Popen(["python", "kakila.py"])  

def run_admin():
    subprocess.Popen(["python", "Admin.py"])  

def show_main_menu():

    login_frame.pack_forget()
    register_frame.pack_forget()
    main_menu_frame.pack()

root = tk.Tk()
root.title("Приложение")

register_frame = tk.Frame(root)
register_username_label = tk.Label(register_frame, text="Имя пользователя:")
register_username_entry = tk.Entry(register_frame)
register_password_label = tk.Label(register_frame, text="Пароль:")
register_password_entry = tk.Entry(register_frame, show="*")  
register_button = tk.Button(register_frame, text="Зарегистрироваться", command=register)
register_message_label = tk.Label(register_frame, text="")

register_username_label.pack()
register_username_entry.pack()
register_password_label.pack()
register_password_entry.pack()
register_button.pack()
register_message_label.pack()

login_frame = tk.Frame(root)
login_username_label = tk.Label(login_frame, text="Имя пользователя:")
login_username_entry = tk.Entry(login_frame)
login_password_label = tk.Label(login_frame, text="Пароль:")
login_password_entry = tk.Entry(login_frame, show="*")
login_button = tk.Button(login_frame, text="Войти", command=login)
login_message_label = tk.Label(login_frame, text="")

login_username_label.pack()
login_username_entry.pack()
login_password_label.pack()
login_password_entry.pack()
login_button.pack()
login_message_label.pack()

main_menu_frame = tk.Frame(root)
calculator_button = tk.Button(main_menu_frame, text="Переплата", command=run_calculator)
converter_button = tk.Button(main_menu_frame, text="Конвертер валют", command=run_converter)
notes_button = tk.Button(main_menu_frame, text="Заметки", command=run_notes)
admin_button = tk.Button(main_menu_frame, text="Админ", command=run_admin)

calculator_button.pack(pady=10)
converter_button.pack(pady=10)
notes_button.pack(pady=10)
admin_button.pack(pady=10)

login_frame.pack()
register_frame.pack()
main_menu_frame.pack_forget()

root.mainloop()