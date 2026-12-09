from tkinter import *
from tkinter import messagebox
from Views.Common.Fonts import *
from Views.Common.CommonFunctions import *


def getWords(principal, jan,logic, collection_id:int):
    collection = logic.fetch_all_words(collection_id)
    if collection:
        return collection
    else:
        messagebox.showerror("Erro","Esta coleção não tem palavras!")
        back(principal, jan)

def next_word(word, logic,attempt:str, amostrar, traducao, sei, nsei):
    global i
    logic.update_attempt(word[0],attempt)
    show(amostrar, traducao, sei, nsei, False)
    i += 1
    print(f"i = {i}")

def show(amostrar, traducao, sei, nsei, show:bool):
    if show:
        amostrar.pack_forget()
        traducao.pack()
        sei.grid(row = 1, column=0)
        nsei.grid(row = 1, column= 1)
    else:
        amostrar.pack()
        traducao.pack_forget()
        sei.grid_forget()
        nsei.grid_forget()
        print("UGA")


def practice(principal, logic, collection_id:int, nome):
    
    global i
    i = 0

    principal.withdraw()

    jan = Toplevel()
    
    jan.geometry('800x550')
    jan.title("Language Helper: Praticar")
    jan.iconbitmap("Views/Common/icon.ico")

    titulo = Label(jan, text=f"Praticar ({nome})", font=Title, pady='10', width="100", bg="darkblue", fg="white")
    titulo.pack()

    tentativa = Frame(jan, pady='15')
    tentativa.pack()
    
    opcoes = Frame(jan, pady='15')
    opcoes.pack()

    palavras = getWords(principal, jan, logic, collection_id)

    palavra = palavras[i]
    print(palavra)

    #tentativa

    lbpalavra=  Label(tentativa, text=palavra[1], font=Title)
    lbpalavra.pack()

    lbtraducao = Label(tentativa, text=palavra[2], font=User)

    #opcoes

    btnAmostar = Button(tentativa, text="Amostrar", font=Options, command=lambda: show(btnAmostar, lbtraducao, btnSEI, btnNSEI, True))
    btnAmostar.pack()

    btnSEI = Button(opcoes, text="Sei", width="5", font=Options, command=lambda: next_word(palavra,logic,"Sei", btnAmostar, lbtraducao, btnSEI, btnNSEI))

    btnNSEI = Button(opcoes, text="Não Sei", width="5", font=Options, command=lambda: next_word(palavra,logic,"N Sei", btnAmostar, lbtraducao, btnSEI, btnNSEI))

    btnVoltar = Button(jan, text="Voltar para coleções", command=lambda :back(principal, jan), font=Options)
    btnVoltar.pack()

    jan.mainloop()
