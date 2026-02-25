# Créé par qave, le 14/11/2024 en Python 3.7
import turtle
from tkinter.colorchooser import askcolor

t=turtle.Pen()
choix=askcolor()
def carre()->float:
    t.fillcolor(choix[1])
    t.begin_fill()
    t.forward(100)
    t.left(90)
    t.forward(100)
    t.left(90)
    t.forward(100)
    t.left(90)
    t.forward(100)
    t.left(90)
    t.end_fill()
print(carre())
