from tkinter import *
from tkinter import messagebox
from tkinter.ttk import Treeview
from Views.Common.Fonts import *
from Views.Common.CommonFunctions import *
from Views.Practice import *

def openPractice(jan,logic,tabela, selected):
    t = len(selected)
    if t > 1 or t < 1:
            messagebox.showerror("Erro", "Selécione somente uma Coleção!")
    else:
        value = tabela.item(selected[0])["values"]
        practice(jan, logic, value[0],value[1])

def choose(principal, logic):

    principal.withdraw()

    jan = Toplevel()
    
    jan.geometry('800x550')
    jan.title("Language Helper: Escolher Coleção")
    jan.iconbitmap("Views/Common/icon.ico")

    titulo = Label(jan, text="Escolher Coleção", font=Title, pady='10', width="100", bg="darkblue", fg="white")
    titulo.pack()

    tabelaf= Frame(jan, pady='15')
    tabelaf.pack()
    
    opcoes = Frame(jan, pady='15')
    opcoes.pack()

    #tabelaf
 
    tabela = Treeview(tabelaf, columns=("collection_id","nome", "lingua", "categoria"), show="headings")
    tabela.configure(displaycolumns=("nome", "lingua","categoria"))
    tabela.grid(row=0,column=0)

    tabela.heading("collection_id", text="Id")
    tabela.heading("nome", text="Nome")
    tabela.heading("lingua", text="Lingua")
    tabela.heading("categoria", text="Categoria")

    tabela.column("nome", anchor="center")
    tabela.column("lingua", anchor="center")
    tabela.column("categoria", anchor="center")

    scroll = Scrollbar(tabelaf, orient="vertical", command=tabela.yview)
    tabela.configure(yscrollcommand=scroll.set)
    scroll.grid(row=0, column=1, sticky="ns")

    refreshCollections(tabela, logic)

    #opcoes

    btnPraticar = Button(opcoes, text="Praticar", font=Options, command=lambda: openPractice(jan,logic, tabela,tabela.selection()))
    btnPraticar.grid(row = 0, column= 0)

    btnVoltar = Button(opcoes, text="Voltar", command=lambda :back(principal, jan), font=Options)
    btnVoltar.grid(row = 1, column=0)

    jan.mainloop()
