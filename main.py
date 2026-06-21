import tkinter as tk
from tkinter import messagebox
import ctypes
import os

#грузим библиотеку
lib = ctypes.CDLL(os.path.abspath("./logic_dynamic.so"))

#чтобы питон и C++ понимали друг друга
lib.add_element.argtypes = [ctypes.c_int, ctypes.c_bool]
lib.remove_element.argtypes = [ctypes.c_int]
lib.remove_element.restype = ctypes.c_bool
lib.get_list_size.restype = ctypes.c_int
lib.fill_array.argtypes = [ctypes.POINTER(ctypes.c_int)]

# прослойкаа
class DynamicListWrapper:
    def add(self, val, to_front):
        lib.add_element(val, to_front)
    def remove(self, val):
        return lib.remove_element(val)
    def get_data(self):
        size = lib.get_list_size()
        if size == 0: return []
        res = (ctypes.c_int * size)()
        lib.fill_array(res)
        return list(res)
import logic_stl      # C++ STL
#g++ -O3 -Wall -shared -std=c++11 -fPIC $(python3 -m pybind11 --includes) logic_stl.cpp -o logic_stl$(python3-config --extension-suffix)
import logic_python   # Python

class App:
    def __init__(self, root):#скелет
        self.root = root
        self.root.title("Лабораторная работа 4.2")
        
        # Панель выбора реализации
        frame_top = tk.Frame(root)
        frame_top.pack(pady=10)
        
        self.engine_var = tk.StringVar(value="dynamic")
        
        tk.Radiobutton(frame_top, text="C++ Динамическая", variable=self.engine_var, 
                       value="dynamic", command=self.switch_engine).pack(side=tk.LEFT)
        tk.Radiobutton(frame_top, text="STL", variable=self.engine_var, 
                       value="stl", command=self.switch_engine).pack(side=tk.LEFT)
        tk.Radiobutton(frame_top, text="Python", variable=self.engine_var, 
                       value="python", command=self.switch_engine).pack(side=tk.LEFT)

        # Создаем объекты всех трех типов
        self.list_dynamic = DynamicListWrapper()
        self.list_stl = logic_stl.STLList()
        self.list_python = logic_python.PythonList()
        
        self.current_list = self.list_dynamic

        # Поле ввода и кнопки
        # Поле ввода и кнопки
        self.entry = tk.Entry(root)
        self.entry.pack(pady=5)
        
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=5)
        
        # Заменяем одну кнопку на три
        tk.Button(btn_frame, text="В начало", 
                  command=lambda: self.add(True)).pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_frame, text="В конец", 
                  command=lambda: self.add(False)).pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_frame, text="Удалить", 
                  command=self.remove).pack(side=tk.LEFT, padx=5)

        self.canvas = tk.Canvas(root, width=600, height=150, bg="white")
        self.canvas.pack(pady=10)
        
        self.render()

    def switch_engine(self):#переключаемся между модулями
        mode = self.engine_var.get()
        if mode == "dynamic":
            self.current_list = self.list_dynamic
        elif mode == "stl":
            self.current_list = self.list_stl
        else:
            self.current_list = self.list_python
        self.render()

    def add(self, to_front):#кнопка добавить
        try:
            val = int(self.entry.get())
            # Теперь вызываем C++/Python метод с двумя параметрами
            self.current_list.add(val, to_front) 
            self.entry.delete(0, tk.END)
            self.render()
        except ValueError:
            messagebox.showerror("Ошибка", "Введите целое число!")

    def remove(self):#кнопка удалить
        try:
            val = int(self.entry.get()) #берем число из окошка
            success = self.current_list.remove(val) #передаем его в функцию
            if not success:
                messagebox.showwarning("Ошибка", f"Число {val} не найдено в списке!")
            self.render()
        except ValueError:
            messagebox.showerror("Ошибка", "Введите число для удаления")

    def render(self):
        self.canvas.delete("all")
        data = self.current_list.get_data()
        
        if not data:
            self.canvas.create_text(300, 75, text="Список пуст", fill="gray")
            return

        x = 50
        y = 70
        for i, val in enumerate(data):
            # Рисуем узел
            self.canvas.create_oval(x, y-20, x+40, y+20, fill="lightblue", width=2)
            self.canvas.create_text(x+20, y, text=str(val))
            
            # Если есть следующий, рисуем простую стрелку
            if i < len(data) - 1:
                self.canvas.create_line(x+40, y, x+70, y, arrow=tk.LAST)
            
            # ЕСЛИ ЭТО ПОСЛЕДНИЙ ЭЛЕМЕНТ - показываем цикл текстом
            else:
                if len(data) > 1:
                    # Рисуем короткую стрелку "в никуда" и подписываем, что она ведет в Head
                    self.canvas.create_line(x+40, y, x+60, y, arrow=tk.LAST, fill="red")
                    self.canvas.create_text(x+80, y, text="Начало", fill="red", font=("Arial", 10, "bold"))
            
            x += 70

root = tk.Tk()
app = App(root)
root.mainloop()