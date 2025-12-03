from tkinter import Entry, Button, END

class Calculadora:
    def __init__(self, master):
        self.master = master
        self.display = Entry(master, width=13, font=("Arial",50), bd=2, insertwidth=1, bg='#aaa', justify='right')
        self.display.grid(row=0, column=0, columnspan=4, sticky='nwe')
        self.current = ''
        self.op = ''
        self.total = 0

        row = 1
        col = 0

        buttons = [
            '7','8','9','*',
            '4','5','6','-',
            '1','2','3','+',
            'C','0','.','=','/'
        ]
        for button in buttons:
            self.build_button(button,row,col)
            col += 1

            if col > 3:
                col = 0
                row += 1

        self.master.bind('<Key>', self.key_press)

    def key_press(self, event):
        key = event.char

        if key == '\r':
            self.summary()
            return
        elif key == '\x08':
            self.clear_display()
            return
        elif key == '\x1b':
            self.master.quit()
            return
        self.action(key)

    def clear_display(self):
        self.display.delete(0,END)
        self.current = ''
        self.op = ''
        self.total = 0

    def summary(self):
        if self.current and self.op:
            if self.op == '/':
                self.total /= float(self.current)

            elif self.op == '*':
                self.total *= float(self.current)

            elif self.op == '+':
                self.total += float(self.current)

            elif self.op == '-':
                self.total -= float(self.current)

        self.display.delete(0,END)
        self.display.insert(END, self.total)
        self.current = str(self.total)
        self.op = ''

    def action(self, key):
        self.display.insert(END,key)

        if key in '0123456789' or key == '.':
            self.current += key

        else:
            if self.current:
                if not self.op:
                    self.total = float(self.current)
                    self.current = ''
                    self.op = key


    def build_button(self, button, row, col):
        if button == 'C':
            b = Button(self.master, text=button, width=13, font=('Arial',20), bg='#888888',command=lambda: self.clear_display())
        elif button == '=':
            b = Button(self.master, text=button, width=13, font=('Arial',20), bg='#888', command=lambda: self.summary())
        else:
            b = Button(self.master, text=button, width=13, font=('Arial',20), bg='#888',command=lambda: self.action(button))

        b.grid(column=col, row=row, sticky='ew')