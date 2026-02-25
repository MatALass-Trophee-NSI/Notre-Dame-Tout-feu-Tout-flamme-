# Créé par qave, le 14/11/2024 en Python 3.7
import turtle
from tkinter.colorchooser import askcolor
import time

t=turtle.Pen()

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
x=0
y=0
fun=(x,y)
time.sleep(5)
if turtle.onclick(fun):
    choix=askcolor()
    print(carre())




