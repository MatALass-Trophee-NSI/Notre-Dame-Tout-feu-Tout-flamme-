# Créé par Quentin Avé, le 02/01/2025 en Python 3.7
from turtle import*
import turtle
from tkinter.colorchooser import askcolor
import time

v1=turtle.Turtle()
v2=turtle.Turtle()
v3=turtle.Turtle()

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


v3.begin_poly()
v3.seth(90)
v3.forward(50)
v3.circle(15,180)
v3.forward(50)
v3.seth(0)
v3.forward(30)
v3.end_poly()

pairs = v3.get_poly()
v3.register_shape("vitrail 3", pairs)
v3.clearscreen()
v3.shape("vitrail 3")
v3.shapesize(3)
v3.seth(90)

def couleur(x,y):
    couleur=askcolor()
    v3.fillcolor(couleur[1])

v3.onclick(couleur)

screen.mainloop()
