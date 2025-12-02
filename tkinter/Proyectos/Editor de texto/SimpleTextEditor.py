from tkinter import Text, END, BOTH, messagebox, filedialog
class SimpleTextEditor:
    def __init__(self, root):
        self.root = root
        self.text_area = Text(self.root)
        self.text_area.pack(fill=BOTH, expand=1)
        self.current_file = None

    def new(self) -> None:
        if messagebox.askyesno('Crear Archivo', 'Estas seguro que quieres Crear un nuevo archivo'):
            self.text_area.delete('1.0', END)
            self.current_file = None

    def open_file(self) -> None:
        filename = filedialog.askopenfilename()
        self.current_file = filename

        if filename:
            self.text_area.delete('1.0', END)
            with open(filename,'r') as file:
                self.text_area.insert('1.0', file.read())

    def save(self)-> None:
        if self.current_file:
            with open(self.current_file, 'w') as file:
                file.write(self.text_area.get('1.0', END))

        else:
            self.current_file = filedialog.asksaveasfilename()
            try:
                with open(self.current_file, 'w') as file:
                    file.write(self.text_area.get('1,0', END))
            except FileNotFoundError:
                return

    def quit_confirm(self)-> None:
        if messagebox.askokcancel('Salir', 'Estas Seguro que quieres Salir'):
            self.root.destroy()