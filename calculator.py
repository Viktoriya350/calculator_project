import tkinter as tk
from tkinter import messagebox

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Калькулятор")
        self.root.geometry("400x600")
        self.root.resizable(False, False)
        self.root.configure(bg="#2C3E50")

        self.expression = ""
        self.result_var = tk.StringVar()

        # Поле для ввода и отображения результата
        entry_frame = tk.Frame(root, bg="#2C3E50")
        entry_frame.pack(pady=20)

        self.entry = tk.Entry(entry_frame, textvariable=self.result_var, font=("Arial", 24), 
                              justify="right", bd=0, bg="#34495E", fg="white", 
                              insertbackground="white", state="readonly")
        self.entry.pack(ipady=15, ipadx=10, fill="both")

        # Создаём кнопки
        buttons_frame = tk.Frame(root, bg="#2C3E50")
        buttons_frame.pack()

        # Расположение кнопок
        buttons = [
            ("7", 0, 0), ("8", 0, 1), ("9", 0, 2), ("/", 0, 3),
            ("4", 1, 0), ("5", 1, 1), ("6", 1, 2), ("*", 1, 3),
            ("1", 2, 0), ("2", 2, 1), ("3", 2, 2), ("-", 2, 3),
            ("0", 3, 0), (".", 3, 1), ("=", 3, 2), ("+", 3, 3),
            ("C", 4, 0), ("⌫", 4, 1)
        ]

        for (text, row, col) in buttons:
            if text == "=":
                btn = tk.Button(buttons_frame, text=text, font=("Arial", 18), bg="#E67E22", 
                                fg="white", bd=0, padx=20, pady=20, 
                                command=self.evaluate)
            elif text == "C":
                btn = tk.Button(buttons_frame, text=text, font=("Arial", 18), bg="#E74C3C", 
                                fg="white", bd=0, padx=20, pady=20, 
                                command=self.clear)
            elif text == "⌫":
                btn = tk.Button(buttons_frame, text=text, font=("Arial", 18), bg="#95A5A6", 
                                fg="white", bd=0, padx=20, pady=20, 
                                command=self.backspace)
            else:
                btn = tk.Button(buttons_frame, text=text, font=("Arial", 18), bg="#3498DB", 
                                fg="white", bd=0, padx=20, pady=20, 
                                command=lambda t=text: self.append(t))
            btn.grid(row=row, column=col, padx=5, pady=5, sticky="nsew")

        # Делаем кнопки одинакового размера
        for i in range(5):
            buttons_frame.grid_rowconfigure(i, weight=1)
        for i in range(4):
            buttons_frame.grid_columnconfigure(i, weight=1)

    def append(self, value):
        """Добавляет символ в выражение"""
        self.expression += value
        self.result_var.set(self.expression)

    def evaluate(self):
        """Вычисляет выражение с обработкой ошибок"""
        try:
            # Заменяем символ × на * и ÷ на /
            expr = self.expression.replace("×", "*").replace("÷", "/")
            result = eval(expr)
            # Проверка деления на ноль (если результат бесконечность)
            if isinstance(result, float) and (result == float('inf') or result == float('-inf')):
                raise ZeroDivisionError
            self.result_var.set(str(result))
            self.expression = str(result)
        except ZeroDivisionError:
            messagebox.showerror("Ошибка", "Деление на ноль невозможно!")
            self.clear()
        except Exception:
            messagebox.showerror("Ошибка", "Некорректное выражение!")
            self.clear()

    def clear(self):
        """Очищает всё"""
        self.expression = ""
        self.result_var.set("")

    def backspace(self):
        """Удаляет последний символ"""
        self.expression = self.expression[:-1]
        self.result_var.set(self.expression)

if __name__ == "__main__":
    root = tk.Tk()
    calculator = Calculator(root)
    root.mainloop()