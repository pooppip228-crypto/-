# coding=utf-8
import tkinter as tk
import subprocess
import hashlib
import os

# Функция для создания хеша пароля
def hash_password(password):
    # Используем SHA256 для хеширования пароля
    return hashlib.sha256(password.encode()).hexdigest()

# Функция для проверки пароля путем сравнения хешей
def verify_password(stored_hash, password):
    # Сравниваем хеш введенного пароля с сохраненным хешем
    return stored_hash == hash_password(password)

# Функция для регистрации нового пользователя
def register():
    # Получаем имя пользователя и пароль из полей ввода
    username = register_username_entry.get()
    password = register_password_entry.get()

    # Проверяем, что оба поля заполнены
    if username and password:
        # Хешируем пароль
        hashed_password = hash_password(password)
        # Открываем файл "users.txt" для добавления новой записи
        with open("users.txt", "a") as f:
            # Записываем имя пользователя и хеш пароля в файл
            f.write(f"{username}:{hashed_password}\n")
        # Выводим сообщение об успешной регистрации
        register_message_label.config(text="Регистрация успешна!")
    else:
        # Выводим сообщение о необходимости заполнить все поля
        register_message_label.config(text="Заполните все поля")

# Функция для входа пользователя
def login():
    # Получаем имя пользователя и пароль из полей ввода
    username = login_username_entry.get()
    password = login_password_entry.get()

    # Проверяем, что оба поля заполнены
    if username and password:
        try:
            # Открываем файл "users.txt" для чтения
            with open("users.txt", "r") as f:
                # Читаем файл построчно
                for line in f:
                    # Разделяем строку на имя пользователя и хеш пароля
                    u, h = line.strip().split(":")
                    # Проверяем, совпадают ли имя пользователя и пароль
                    if u == username and verify_password(h, password):
                        # Выводим сообщение об успешном входе
                        login_message_label.config(text="Вход успешен!")
                        # Показываем главное меню
                        show_main_menu()
                        return
            # Если учетные данные неверны, выводим сообщение об ошибке
            login_message_label.config(text="Неверные учетные данные")
        except FileNotFoundError:
            # Если файл "users.txt" не найден, выводим сообщение об ошибке
            login_message_label.config(text="Пользователь не найден")
    else:
        # Выводим сообщение о необходимости заполнить все поля
        login_message_label.config(text="Заполните все поля")

# Функция для запуска калькулятора
def run_calculator():
    # Запускаем скрипт "calculator.py" как подпроцесс
    subprocess.Popen(["python", "calculator.py"])  

# Функция для запуска конвертера валют
def run_converter():
    # Запускаем скрипт "kikaky.pyi" как подпроцесс
    subprocess.Popen(["python", "kikaky.pyi"])  

# Функция для запуска заметок
def run_notes():
    # Запускаем скрипт "kakila.py" как подпроцесс
    subprocess.Popen(["python", "kakila.py"])  

# Функция для запуска админ-панели
def run_admin():
    # Запускаем скрипт "Admin.py" как подпроцесс
    subprocess.Popen(["python", "Admin.py"])  

# Функция для отображения главного меню
def show_main_menu():
    # Скрываем фреймы для входа и регистрации
    login_frame.pack_forget()
    register_frame.pack_forget()
    # Отображаем фрейм главного меню
    main_menu_frame.pack()

# Создаем главное окно приложения
root = tk.Tk()
root.title("Приложение")

# Создаем фрейм для регистрации
register_frame = tk.Frame(root)
register_username_label = tk.Label(register_frame, text="Имя пользователя:")
register_username_entry = tk.Entry(register_frame)
register_password_label = tk.Label(register_frame, text="Пароль:")
register_password_entry = tk.Entry(register_frame, show="*")  # Скрываем ввод пароля
register_button = tk.Button(register_frame, text="Зарегистрироваться", command=register)
register_message_label = tk.Label(register_frame, text="")

# Размещаем элементы на фрейме регистрации
register_username_label.pack()
register_username_entry.pack()
register_password_label.pack()
register_password_entry.pack()
register_button.pack()
register_message_label.pack()

# Создаем фрейм для входа
login_frame = tk.Frame(root)
login_username_label = tk.Label(login_frame, text="Имя пользователя:")
login_username_entry = tk.Entry(login_frame)
login_password_label = tk.Label(login_frame, text="Пароль:")
login_password_entry = tk.Entry(login_frame, show="*")  # Скрываем ввод пароля
login_button = tk.Button(login_frame, text="Войти", command=login)
login_message_label = tk.Label(login_frame, text="")

# Размещаем элементы на фрейме входа
login_username_label.pack()
login_username_entry.pack()
login_password_label.pack()
login_password_entry.pack()
login_button.pack()
login_message_label.pack()

# Создаем фрейм для главного меню
main_menu_frame = tk.Frame(root)
calculator_button = tk.Button(main_menu_frame, text="Переплата", command=run_calculator)
converter_button = tk.Button(main_menu_frame, text="Конвертер валют", command=run_converter)
notes_button = tk.Button(main_menu_frame, text="Заметки", command=run_notes)
admin_button = tk.Button(main_menu_frame, text="Админ", command=run_admin)

# Размещаем кнопки на фрейме главного меню
calculator_button.pack(pady=10)
converter_button.pack(pady=10)
notes_button.pack(pady=10)
admin_button.pack(pady=10)

# Отображаем фреймы входа и регистрации, скрываем главное меню
login_frame.pack()
register_frame.pack()
main_menu_frame.pack_forget()

# Запускаем главный цикл обработки событий Tkinter
root.mainloop()