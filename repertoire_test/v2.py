# Créé par Quentin Avé, le 02/01/2025 en Python 3.7
from turtle import*
import turtle as v2
import turtle
from tkinter.colorchooser import askcolor
import time
screen=Screen()
v2.begin_poly()
v2.seth(270)
v2.right(90)
v2.circle(-9,150)
v2.circle(9,220)
v2.right(45)
v2.circle(-9,140)
v2.seth(90)
v2.forward(1)
v2.left(90)
v2.forward(1)
v2.right(90)
v2.circle(-15,180)
v2.seth(270)
v2.forward(42)
v2.end_poly()

pairs = v2.get_poly()
v2.register_shape("vitrail 2", pairs)
v2.clearscreen()
v2.shape("vitrail 2")
v2.shapesize(3)
v2.seth(90)

def couleur(x,y):
    couleur=askcolor()
    v2.fillcolor(couleur[1])

v2.onclick(couleur)
screen.mainloop()
