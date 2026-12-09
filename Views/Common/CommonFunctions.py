from tkinter import *

def back(principal, jan):
    principal.deiconify()
    jan.destroy()

def refreshCollections(tabela, logic):
    collections = logic.fetch_all_collections()
    tabela.delete(*tabela.get_children())
    if collections:

        for i in range(len(collections)):
            tabela.insert("", END, values=collections[i])

def refreshWords(tabela, logic, collection_id:int):
    collections = logic.fetch_all_words(collection_id)
    tabela.delete(*tabela.get_children())
    if collections:

        for i in range(len(collections)):
            tabela.insert("", END, values=collections[i])