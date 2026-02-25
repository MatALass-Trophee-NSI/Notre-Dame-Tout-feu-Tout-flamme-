# Créé par Quentin Avé, le 20/11/2024 en Python 3.7
from turtle import*
import turtle as v1
import turtle
from tkinter.colorchooser import askcolor
import time
screen=Screen()
v1.begin_poly()
v1.left(180)
v1.forward(30)
v1.left(180)
v1.circle(9,120)
v1.seth(75)
v1.circle(-7,150)
v1.seth(0)
v1.forward(9)
v1.right(90)
v1.forward(13)
v1.right(90)
v1.end_poly()

pairs = v1.get_poly()
v1.register_shape("vitrail 1", pairs)
v1.clearscreen()
v1.shape("vitrail 1")
v1.shapesize(3)
v1.seth(90)

def couleur(x,y):
    couleur=askcolor()
    v1.fillcolor(couleur[1])

v1.onclick(couleur)

screen.mainloop()