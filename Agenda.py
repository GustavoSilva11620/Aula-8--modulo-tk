import tkinter as tk
from tkinter import messagebox
import os

    

root= tk.Tk()
root.geometry("500x500+100+100")
root.title("Agenda/doxing si-")

nome=tk.Entry(root,text="nome", font="Time 10")
nome.grid(column=2, row=1,pady=20,padx=20)
labelnoda = tk.Label(root, text="nome")
labelnoda.grid(column=1,row=1,padx=20,pady=20)

idade=tk.Entry(root,text="idade", font="Time 10")
idade.grid(column=2, row=2,pady=20,padx=20)
labelmorda = tk.Label(root, text="idade")
labelmorda.grid(column=1,row=2,padx=20,pady=20)

morada=tk.Entry(root,text="morada", font="Time 10")
morada.grid(column=2, row=3,pady=20,padx=20)
labelmorda = tk.Label(root, text="morada")
labelmorda.grid(column=1,row=3,padx=20,pady=20)
def adicionar_dados():
    nome2=nome.get()
    idade2=idade.get()
    morada2=morada.get()

    with open("Agenda.txt","a") as f:
        f.write(nome2+"\n"+idade2+"\n"+morada2)

    nome.delete("0","end")
    idade.delete("0","end")
    morada.delete("0","end")

def pesquisarinfo():    
    info=nome.get()

    with open("Agenda.txt","r") as a:
        for linha in a:
            if info.lower() in linha.lower():
                nomepessoa = linha.strip()
                idademepessoa = a.readline()
                moradapessoa = a.readline()

                n_p = tk.Label(root, text=nomepessoa)
                n_p.grid(column=2,row=5,padx=20,pady=20)
                a_p = tk.Label(root, text=idademepessoa)
                a_p.grid(column=2,row=6,padx=20,pady=20)
                ad_p = tk.Label(root, text=moradapessoa)
                ad_p.grid(column=2,row=7,padx=20,pady=20)



adicionar_dados = tk.Button(root,text="Adicionar info",command=adicionar_dados)
adicionar_dados.grid(column=2 ,row=4,pady=20)
pesquisarinfo = tk.Button(root,text="Pesquisar ifo",command=pesquisarinfo)
pesquisarinfo.grid(column=3 ,row=4,pady=20)
root.mainloop()