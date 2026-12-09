from tkinter import *
from tkinter import messagebox
from Logic import *
from Views.Common import *
from Views.Manage import *
from Views.Practice import *


jan = Tk()

jan.geometry('640x360')
jan.title("Language Helper")
jan.iconbitmap("Views/Common/icon.ico")

Logic = Logic()

if Logic.con is None:
    messagebox.showerror("Erro", "Houve um erro na conexão à base de dados!")
    jan.destroy()

titulo = Label(jan, text="Language Helper", font=Title, pady='10', width="100", bg="darkblue", fg="white")
titulo.pack()

f1 = Frame(jan, pady='50')
f1.pack()

btnPraticar = Button(f1, text="Praticar", font=Options, command=lambda: practice(jan,Logic))
btnPraticar.pack()

btnGerir = Button(f1, text="Coleções",command=lambda :manage(jan, Logic),font=Options)
btnGerir.pack()

btnSair = Button(f1, text="Sair", command=jan.destroy, bg="red",font=Options)
btnSair.pack()

jan.mainloop()
