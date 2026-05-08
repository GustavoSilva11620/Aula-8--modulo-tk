#im=peso/altura^2
#pesso em kg e altura em m 
#
#Abaixo peso          sobrepeso  obeso1             3
#-------|------------|------|----------|---------|->
#     18,5          25     30         35         40
#           normal            obeso 1      2
import tkinter as tk
from tkinter import messagebox
import os

    

root= tk.Tk()
root.geometry("500x500+100+100")
root.title("Imc")


peso=tk.Entry(root)
peso.grid(column=2, row=1,pady=20,padx=20)
labelnoda = tk.Label(root, text="peso")
labelnoda.grid(column=1,row=1,padx=20,pady=20)

altura=tk.Entry(root)
altura.grid(column=2, row=2,pady=20,padx=20)
labelnod = tk.Label(root, text="altura")
labelnod.grid(column=1,row=2,padx=20,pady=20)
def imc1():
    peso1=(float(peso.get()))
    altura1=(float(altura.get()))

    Imc=(peso1/altura1**2)
    labela=tk.Label(root,text=Imc)
    labela.grid(column=2, row=4)
    if Imc<18.5:
        label123=tk.Label(root,text="abaixo do peso")
        label123.grid(column=2,row=5)
    if Imc<25 and Imc>18.5:
        label123=tk.Label(root,text="Normal")
        label123.grid(column=2,row=5)
    if Imc<30 and Imc>25:
        label123=tk.Label(root,text="sobrepeso")
        label123.grid(column=2,row=5)
    if Imc<35 and Imc>30:
        label123=tk.Label(root,text="Obeso nivel1")
        label123.grid(column=2,row=5)
    if Imc<40 and Imc>35:
        label123=tk.Label(root,text="Obeso nivel 2")
        label123.grid(column=2,row=5)
   
    else:
        label123=tk.Label(root,text="Obeso nivel MAXIMO(3)")
        label123.grid(column=2,row=5)

buto=tk.Button(root,text="descobrir imc",command=imc1)
buto.grid(column=2,row=3)




root.mainloop()