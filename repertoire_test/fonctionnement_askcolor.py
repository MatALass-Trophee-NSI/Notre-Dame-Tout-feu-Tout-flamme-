# Créé par qave, le 14/11/2024 en Python 3.7
import tkinter
from tkinter.colorchooser import askcolor

def choix_couleur ():
    choix = askcolor()
    print(choix)


fenetre = tkinter.Tk()

fenetre.geometry("500x500")

bouton_choix = tkinter.Button(fenetre,text="", command=choix_couleur)

bouton_choix.pack(pady=35)

fenetre.mainloop()