from tkinter import *
from tkinter import messagebox
from tkinter.ttk import Treeview
from Views.Common.Fonts import *



def back(principal, jan):
    principal.deiconify()
    jan.destroy()

def try_insert_word(logic, tabela, word:str, translation:str, collection_id:int):
    sword = word.strip()
    stranslation = translation.strip()
    if len(sword) == 0 or len(stranslation) == 0:
        messagebox.showerror("Erro","Campos Palavra e/ou Tradução não podem estár vazios!")
    else:
        if logic.add_vocab(sword, stranslation, collection_id):
            messagebox.showinfo("Succeso", "Palavra inserida com sucesso!")
        else:
            messagebox.showerror("Erro", "Não foi possivel inserir a palavra!")

    refresh(tabela, logic, collection_id)

def refresh(tabela, logic, collection_id: int):
    words = logic.fetch_all_words(collection_id)
    tabela.delete(*tabela.get_children())
    if words:

        for i in range(len(words)):
            tabela.insert("", END, values=words[i])

def confirm_delete(logic, tabela, selected):
    for i in selected:
        value = tabela.item(i)["values"]
        if messagebox.askyesno("Confirma",f"Tem acerteza que deseja apagar {value[1]}?"):
            logic.delete_collection(int(value[0]))

    refresh(tabela, logic)

def vocab(principal, logic, collection_id:int, nome):
    
    principal.withdraw()

    jan = Toplevel()
    
    jan.geometry('800x550')
    jan.title("Language Helper: Gerir Vocabulário")
    jan.iconbitmap("Views/Common/icon.ico")

    titulo = Label(jan, text=f"Vocabulário ({nome})", font=Title, pady='10', width="100", bg="darkblue", fg="white")
    titulo.pack()

    tabelaf= Frame(jan, pady='15')
    tabelaf.pack()

    info = Frame (jan, pady='50')
    info.pack()
    
    inserir = Frame(jan)
    inserir.pack()
    
    opcoes = Frame(jan, pady='15')
    opcoes.pack()

    #tabelaf
 
    tabela = Treeview(tabelaf, columns=("word_id","word", "translation", "last_try"), show="headings")
    tabela.configure(displaycolumns=("word", "translation","last_try"))
    tabela.grid(row=0,column=0)

    tabela.heading("word_id", text="Id")
    tabela.heading("word", text="Palavra")
    tabela.heading("translation", text="Tradução")
    tabela.heading("last_try", text="Última Tentativa")

    tabela.column("word", anchor="center")
    tabela.column("translation", anchor="center")
    tabela.column("last_try", anchor="center")

    scroll = Scrollbar(tabelaf, orient="vertical", command=tabela.yview)
    tabela.configure(yscrollcommand=scroll.set)
    scroll.grid(row=0, column=1, sticky="ns")

    refresh(tabela, logic, collection_id)

    #info

    LabelPalavra = Label(info, text="Palavra:", font=Options)
    LabelPalavra.grid(row=0, column=0)

    EntryPalavra = Entry(info, font=User)
    EntryPalavra.grid(row = 0, column=1)

    LabelTraducao = Label(info, text="Tradução:", font=Options)
    LabelTraducao.grid(row=0, column=2)

    EntryTraducao = Entry(info, font=User)
    EntryTraducao.grid(row = 0, column=3)

    #inserir

    btnAtualizar = Button(inserir, text="Atualizar", command=lambda: print("ATUA") ,font=Options)
    btnAtualizar.grid(row = 1, column= 0)
    
    btnCriar = Button(inserir, text="Criar", width="5", command=lambda: try_insert_word(logic, tabela, EntryPalavra.get(),EntryTraducao.get(),collection_id) ,font=Options)
    btnCriar.grid(row = 1, column=1)

    btnApagar = Button(inserir, text="Apagar", bg="red", command=lambda: confirm_delete(logic,tabela, tabela.selection(),collection_id), font=Options)
    btnApagar.grid(row=1, column=2)

    #opcoes

    btnVoltar = Button(opcoes, text="Voltar", command=lambda :back(principal, jan), font=Options)
    btnVoltar.grid(row = 0, column=1)

    jan.mainloop()
