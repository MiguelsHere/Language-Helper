from tkinter import *
from tkinter import messagebox
from tkinter.ttk import Treeview
from Views.Common.Fonts import *
from Views.Common.CommonFunctions import *


def getWords():
    pass

def practice(principal, logic, collection_id:int, nome):
    
    principal.withdraw()

    jan = Toplevel()
    
    jan.geometry('800x550')
    jan.title("Language Helper: Praticar")
    jan.iconbitmap("Views/Common/icon.ico")

    titulo = Label(jan, text=f"Praticar ({nome})", font=Title, pady='10', width="100", bg="darkblue", fg="white")
    titulo.pack()
    
    opcoes = Frame(jan, pady='15')
    opcoes.pack()

    #opcoes

    btnSEI = Button(opcoes, text="Sei", width="5", font=Options)
    btnSEI.grid(row = 1, column=1)

    btnNSEI = Button(opcoes, text="Não Sei", width="5", font=Options)
    btnNSEI.grid(row = 1, column= 0)

    btnVoltar = Button(opcoes, text="Voltar", command=lambda :back(principal, jan), font=Options)
    btnVoltar.grid(row = 1, column=2)

    jan.mainloop()
