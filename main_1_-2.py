# Импорт библиотек
import tkinter as tk
from tkinter import messagebox, ttk
import random
import string
import json
import os

# Настройки
IA_FILE = "his.json"
MIN_LENGTH = 5
MAX_LENGTH = 15

# Логика генерации пароля
def generate_password(length, use_digits, use_letters, use_special):
    if length < 1:
        raise ValueError("Длина пароля должна быть больше 0.")

    chars = ''
    if use_digits:
        chars += string.digits
    if use_letters:
        chars += string.ascii_letters
    if use_special:
        chars += string.punctuation

    if not chars:
        raise ValueError("Необходимо выбрать хотя бы один тип символов.")

    return ''.join(random.choices(chars, k=length))

# Работа с историей (JSON)
def load_his():
    if os.path.exists(IA_FILE):
        with open(IA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def save_his(his):
    with open(IA_FILE, 'w', encoding='utf-8') as f:
        json.dump(his, f, ensure_ascii=False, indent=2)

# Основная логика приложения
def on_generate():
    """Обработчик нажатия кнопки 'Сгенерировать'."""
    try:
        length = int(scale_length.get())

        # Проверка длины (валидация)
        if length < MIN_LENGTH or length > MAX_LENGTH:
            messagebox.showwarning(
                "Недопустимая длина",
                f"Длина пароля должна быть от {MIN_LENGTH} до {MAX_LENGTH} символов."
            )
            return

        # Получение флагов выбора символов
        use_digits = var_digits.get()
        use_letters = var_letters.get()
        use_special = var_special.get()

        # Генерация пароля
        password = generate_password(length, use_digits, use_letters, use_special)
        # Вывод в интерфейс
        entry_password.delete(0, tk.END)
        entry_password.insert(0, password)

        # Сохранение в историю и обновление таблицы
        his = load_his()
        his.append(password)
        save_his(his)
        update_his_table()

    except ValueError as e:
        messagebox.showerror("Ошибка ввода", str(e))
    except Exception as e:
        messagebox.showerror("Критическая ошибка", "Произошла непредвиденная ошибка.")


def update_his_table():
    for item in tree.get_children():
        tree.delete(item)
    for pwd in load_his():
        tree.insert('', 'end', values=(pwd,))

# Создание графического интерфейса
window = tk.Tk()
window.title("Генератор случайных паролей")
window.geometry("700x550")
window.resizable(False, False)
window.configure(bg='#f0f0f0')

# Фрейм настроек (Длина и флажки)
frame_settings = tk.Frame(window, bg='#f0f0f0', padx=10, pady=10)
frame_settings.pack(pady=10)

tk.Label(frame_settings, text="Длина пароля:", bg='#f0f0f0').grid(row=0, column=0)
scale_length = tk.Scale(frame_settings, from_=MIN_LENGTH, to=MAX_LENGTH, orient=tk.HORIZONTAL, length=250)
scale_length.set(12)  # Значение по умолчанию
scale_length.grid(row=0, column=1, columnspan=2)

var_digits = tk.BooleanVar(value=True)
var_letters = tk.BooleanVar(value=True)
var_special = tk.BooleanVar(value=True)

tk.Checkbutton(frame_settings, text="Цифры", variable=var_digits, bg='#f0f0f0').grid(row=1, column=0)
tk.Checkbutton(frame_settings, text="Буквы", variable=var_letters, bg='#f0f0f0').grid(row=1, column=1)
tk.Checkbutton(frame_settings, text="Спецсимволы", variable=var_special, bg='#f0f0f0').grid(row=1, column=2)

btn_generate = tk.Button(window, text="Сгенерировать", command=on_generate, bg='#4CAF50', fg='white')
btn_generate.pack(pady=5)

# Фрейм вывода пароля и кнопки копирования
frame_output = tk.Frame(window, bg='#f0f0f0')
frame_output.pack(pady=10)

tk.Label(frame_output, text="Ваш пароль:", bg='#f0f0f0').pack(side=tk.LEFT)
entry_password = tk.Entry(frame_output, width=40, font=('Arial', 12))
entry_password.pack(side=tk.LEFT, padx=5)
btn_copy = tk.Button(frame_output, text="Копировать",
                     command=lambda: window.clipboard_clear() or window.clipboard_append(entry_password.get()))
btn_copy.pack(side=tk.LEFT)

# Таблица истории (Treeview)
frame_his = tk.Frame(window)
frame_his.pack(fill='both', expand=True, padx=20, pady=10)

tree = ttk.Treeview(frame_his, columns=('password',), show='headings')
tree.heading('password', text='История паролей')
tree.column('password', width=450)
tree.pack(fill='both', expand=True)

scrollbar = ttk.Scrollbar(frame_his, orient="vertical", command=tree.yview)
tree.configure(yscrollcommand=scrollbar.set)
scrollbar.pack(side="right", fill="y")

# Загрузка истории при запуске приложения
update_his_table()
window.mainloop()

