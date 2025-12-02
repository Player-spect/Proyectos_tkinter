from tkinter import Tk, Label, Entry, filedialog, messagebox, Menu
from SimpleTextEditor import SimpleTextEditor

root = Tk()
root.geometry("500x500")
root.title('Editor de Texto')
editor = SimpleTextEditor(root)

main_menu = Menu(root)
menu_options = Menu(main_menu, tearoff=0)
root.config(menu=main_menu)
main_menu.add_cascade(label='Archivo',menu=menu_options)

# Agregar Opciones al menu archivo
menu_options.add_command(label='Nuevo', command=editor.new)
menu_options.add_command(label='Abrir', command=editor.open_file)
menu_options.add_command(label='Guardar', command=editor.save)
menu_options.add_command(label='Salir', command=editor.quit_confirm)

if __name__ == '__main__':
    root.mainloop()