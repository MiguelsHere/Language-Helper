from tkinter import *
from tkinter import messagebox
from tkinter.ttk import Treeview
from Views.Common.Fonts import *

def back(principal, jan):
    principal.deiconify()
    jan.destroy()

def try_create_collection(collection, tabela, name: str, language: str, category = ""):
    if collection.create_collection(name, language, category):
        messagebox.showinfo("Succeso", "Coleção criada com sucesso!")
    else:
        messagebox.showerror("Erro", "Não foi possivel criar a coleção!")
    refresh(tabela, collection)

def confirm_delete(collection, tabela, selected):
    for i in selected:
        value = tabela.item(i)["values"]
        print(i)
        if messagebox.askyesno("Confirma",f"Tem acerteza que deseja apagar {value[1]}?"):
            collection.delete_collection(int(value[0]))
    refresh(tabela, collection)

def refresh(tabela, collection):
    collections = collection.fetch_all_collections()
    tabela.delete(*tabela.get_children())
    if collections:

        for i in range(len(collections)):
            tabela.insert("", END, values=collections[i])

def manage(principal, collection):
    
    principal.withdraw()

    jan = Toplevel()
    
    jan.geometry('1600x1000')
    jan.title("Language Helper: Gerir Coleções")
    jan.iconbitmap("Views/Common/icon.ico")

    titulo = Label(jan, text="Gerir Coleções", font=Title, pady='10')
    titulo.pack()

    info = Frame (jan, pady='50')
    info.pack()

    inserir = Frame(jan)
    inserir.pack()

    opcoes = Frame(jan, pady='25')
    opcoes.pack()

    #info
    
    tabela = Treeview(info, columns=("collection_id","nome", "lingua", "categoria"), show="headings")
    tabela.configure(displaycolumns=("nome", "lingua","categoria"))
    tabela.pack()

    tabela.heading("collection_id", text="Id")
    tabela.heading("nome", text="Nome")
    tabela.heading("lingua", text="Lingua")
    tabela.heading("categoria", text="Categoria")

    refresh(tabela, collection)
            
    #inserir
    LabelNome = Label(inserir, text="Nome:")
    LabelNome.grid(row=3, column=0)

    EntryNome = Entry(inserir)
    EntryNome.grid(row = 3, column=1)

    LabelLingua = Label(inserir, text="Lingua:")
    LabelLingua.grid(row=3, column=2)

    EntryLingua = Entry(inserir)
    EntryLingua.grid(row = 3, column=3)

    LabelCategoria = Label(inserir, text="Categoria:")
    LabelCategoria.grid(row=3, column=4)

    EntryCategoria = Entry(inserir)
    EntryCategoria.grid(row = 3 , column=5)    
    
    btnCriar = Button(inserir, text="Criar", command=lambda: try_create_collection(collection, tabela, EntryNome.get().strip(), EntryLingua.get().strip(), EntryCategoria.get().upper().strip()), width="5")
    btnCriar.grid(row = 3, column=6)

    #opcoes

    btnApagar = Button(opcoes, text="Apagar", bg="red", command=lambda: confirm_delete(collection,tabela, tabela.selection()))
    btnApagar.grid(row=0, column=0)

    btnVoltar = Button(opcoes, text="Voltar", command=lambda :back(principal, jan))
    btnVoltar.grid(row = 0, column=1)

    jan.mainloop()
