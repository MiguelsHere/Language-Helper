from tkinter import *
from tkinter import messagebox
from tkinter.ttk import Treeview
from Views.Common.Fonts import *
from Views.Vocab import *


def back(principal, jan):
    principal.deiconify()
    jan.destroy()

def try_create_collection(logic, tabela, name: str, language: str, category = ""):
    if len(name) == 0 or len(language)== 0:
        messagebox.showerror("Erro","Campos Nome e/ou Lingua não podem estár vazios!")
    else:
        if logic.create_collection(name, language, category):

            messagebox.showinfo("Succeso", "Coleção criada com sucesso!")
        else:
            messagebox.showerror("Erro", "Não foi possivel criar a coleção!")

    refresh(tabela, logic)

def try_update_collection(logic, selected, tabela, name: str, language: str, category = ""):
    t = len(selected)
    if t > 1:
        messagebox.showerror("Erro", "Não pode atualizar mais que uma coleção de uma vez!")
    elif t < 1:
        messagebox.showerror("Erro", "Selecione uma coleção!")
    else:
        if len(name) == 0 or len(language)== 0:
            messagebox.showerror("Erro","Campos Nome e Lingua não podem estár vazios!")
        else:
            value = tabela.item(selected[0])["values"]
            if messagebox.askyesno("Confirma",f"Tem acerteza que deseja atualizar {value[1]}?"):
                if logic.update_collection(value[0],name, language, category):
                    messagebox.showinfo("Succeso", "Coleção atualizada com sucesso!")
                else:
                    messagebox.showerror("Erro", "Não foi possivel atualizar a coleção!")

    refresh(tabela, logic)

def confirm_delete(logic, tabela, selected):
    if len(selected) < 1:
        messagebox.showerror("Erro", "Selecione uma coleção!")
    for i in selected:
        value = tabela.item(i)["values"]
        if messagebox.askyesno("Confirma",f"Tem acerteza que deseja apagar {value[1]}?"):
            logic.delete_collection(int(value[0]))

    refresh(tabela, logic)

def refresh(tabela, logic):
    collections = logic.fetch_all_collections()
    tabela.delete(*tabela.get_children())
    if collections:

        for i in range(len(collections)):
            tabela.insert("", END, values=collections[i])

def openVocab(jan,logic,tabela, selected):
    t = len(selected)
    if t > 1 or t < 1:
            messagebox.showerror("Erro", "Selécione somente uma Coleção!")
    else:
        value = tabela.item(selected[0])["values"]
        vocab(jan, logic, value[0],value[1])

def manage(principal, logic):
    
    principal.withdraw()

    jan = Toplevel()
    
    jan.geometry('800x550')
    jan.title("Language Helper: Gerir Coleções")
    jan.iconbitmap("Views/Common/icon.ico")

    titulo = Label(jan, text="Gerir Coleções", font=Title, pady='10', width="100", bg="darkblue", fg="white")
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

    refresh(tabela, logic)

    #info

    LabelNome = Label(info, text="Nome:", font=Options)
    LabelNome.grid(row=0, column=0)

    EntryNome = Entry(info, font=User)
    EntryNome.grid(row = 0, column=1)

    LabelLingua = Label(info, text="Lingua:", font=Options)
    LabelLingua.grid(row=0, column=2)

    EntryLingua = Entry(info, font=User)
    EntryLingua.grid(row = 0, column=3)

    LabelCategoria = Label(info, text="Categoria:", font=Options)
    LabelCategoria.grid(row=0, column=4)

    EntryCategoria = Entry(info, font=User)
    EntryCategoria.grid(row = 0 , column=5)   

    #inserir

    btnAbrir = Button(inserir, text="Abrir", command=lambda :openVocab(jan, logic,tabela, tabela.selection()), font=Options)
    btnAbrir.grid(row = 1, column= 0)

    btnCriar = Button(inserir, text="Criar", command=lambda: try_create_collection(logic,tabela,EntryNome.get().strip(), EntryLingua.get().strip(), EntryCategoria.get().upper()), width="5", font=Options)
    btnCriar.grid(row = 1, column=2)

    btnAtualizar = Button(inserir, text="Atualizar", command=lambda: try_update_collection(logic,tabela.selection(),tabela, EntryNome.get().strip(), EntryLingua.get().strip(), EntryCategoria.get().upper()), font=Options)
    btnAtualizar.grid(row = 1, column= 1)

    btnApagar = Button(inserir, text="Apagar", bg="red", command=lambda: confirm_delete(logic,tabela, tabela.selection()), font=Options)
    btnApagar.grid(row=1, column=3)

    #opcoes

    btnVoltar = Button(opcoes, text="Voltar", command=lambda :back(principal, jan), font=Options)
    btnVoltar.grid(row = 0, column=1)

    jan.mainloop()
