from tkinter import Tk
from Calculadora import Calculadora

root = Tk()
root.geometry('300x360')
root.title('Calculadora')
root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=1)
root.grid_columnconfigure(2, weight=1)
root.grid_columnconfigure(3, weight=1)
root.grid_columnconfigure(4, weight=1)
root.grid_columnconfigure(0, weight=1)

my_gui = Calculadora(root)


if __name__ == '__main__':
    root.mainloop()