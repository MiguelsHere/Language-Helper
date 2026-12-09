from tkinter import *

def back(principal, jan):
    principal.deiconify()
    jan.destroy()

def refresh(tabela, logic):
    collections = logic.fetch_all_collections()
    tabela.delete(*tabela.get_children())
    if collections:

        for i in range(len(collections)):
            tabela.insert("", END, values=collections[i])
