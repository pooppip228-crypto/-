import tkinter as tk
import os
import hashlib  
import subprocess  

def verify_credentials(username, password):

    users = {
        "And": "2008" 
    }
    if username in users and password == users[username]: 

        return True
    return False

def open_folder():
    
    username = username_entry.get()
    password = password_entry.get()

    if verify_credentials(username, password):
        folder_path = r"C:\Users\MKA\Documents\PHO\Kuznecov A"
        if os.path.exists(folder_path):
            subprocess.Popen(['explorer', folder_path]) 
            result_label.config(text="Папка открыта!")
        else:
            result_label.config(text="Ошибка: Папка не найдена.")
    else:
        result_label.config(text="Неверные учетные данные.")

window = tk.Tk()
window.title("Login")

username_label = tk.Label(window, text="Имя пользователя:")
username_label.pack()
username_entry = tk.Entry(window)
username_entry.pack()

password_label = tk.Label(window, text="Пароль:")
password_label.pack()
password_entry = tk.Entry(window, show="*") 
password_entry.pack()

login_button = tk.Button(window, text="Войти", command=open_folder)
login_button.pack()

result_label = tk.Label(window, text="")
result_label.pack()

window.mainloop()