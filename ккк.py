import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import json
import os

# Основной класс приложения
class TrainingPlanner:
    def __init__(self, root):
        self.root = root
        self.root.title("Training Planner")
        self.data = []

        # Поля для ввода
        self.setup_input_fields()

        # Таблица тренировок
        self.setup_table()

        # Загрузка данных
        self.load_data()

    def setup_input_fields(self):
        frame = ttk.Frame(self.root)
        frame.pack(padx=10, pady=10, fill='x')

        # Дата
        ttk.Label(frame, text="Дата (ДД-ММ-ГГГГ):").grid(row=0, column=0)
        self.date_entry = ttk.Entry(frame)
        self.date_entry.grid(row=0, column=1)

        # Тип тренировки
        ttk.Label(frame, text="Тип тренировки:").grid(row=0, column=2)
        self.type_var = tk.StringVar()
        self.type_combo = ttk.Combobox(frame, textvariable=self.type_var,
                                       values=["Бег", "Силовая", "Йога"])
        self.type_combo.grid(row=0, column=3)

        # Длительность
        ttk.Label(frame, text="Длительность (мин):").grid(row=0, column=4)
        self.duration_entry = ttk.Entry(frame)
        self.duration_entry.grid(row=0, column=5)

        # Кнопка добавления
        add_button = ttk.Button(frame, text="Добавить тренировку", command=self.add_training)
        add_button.grid(row=0, column=6, padx=5)

    def setup_table(self):
        columns = ("Дата", "Тип", "Длительность")
        self.tree = ttk.Treeview(self.root, columns=columns, show='headings')
        for col in columns:
            self.tree.heading(col, text=col)
        self.tree.pack(padx=10, pady=10, fill='both', expand=True)

    def add_training(self):
        date_str = self.date_entry.get()
        t_type = self.type_var.get()
        duration_str = self.duration_entry.get()

        # Валидация
        try:
            date_obj = datetime.strptime(date_str, "%d-%m-%Y")
        except ValueError:
            messagebox.showerror("Ошибка", "Некорректный формат даты.")
            return

        if not duration_str.isdigit() or int(duration_str) <= 0:
            messagebox.showerror("Ошибка", "Длительность должна быть положительным числом.")
            return

        duration = int(duration_str)

        # Добавить в таблицу и список данных
        self.tree.insert('', 'end', values=(date_str, t_type, duration))
        self.data.append({"date": date_str, "type": t_type, "duration": duration})

        # Очистить поля
        self.date_entry.delete(0, tk.END)
        self.duration_entry.delete(0, tk.END)
        self.type_combo.set('')

    def save_data(self):
        with open('data.json', 'w', encoding='utf-8') as f:
            json.dump(self.data, f, ensure_ascii=False, indent=4)

    def load_data(self):
        if os.path.exists('data.json'):
            with open('data.json', 'r', encoding='utf-8') as f:
                self.data = json.load(f)
            for item in self.data:
                self.tree.insert('', 'end', values=(item['date'], item['type'], item['duration']))

    def on_closing(self):
        self.save_data()
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = TrainingPlanner(root)
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    root.mainloop()
