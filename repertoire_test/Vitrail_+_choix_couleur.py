# Créé par Quentin Avé, le 02/01/2025 en Python 3.7
from turtle import *
import turtle
from tkinter.colorchooser import askcolor

screen = turtle.Screen()

# Fonction pour changer couleur tortue
def changer_couleur(tortue):
    def couleur(x, y):
        couleur_choisie = askcolor()[1]  # Choisir couleur avec tkinter
        if couleur_choisie:
            tortue.fillcolor(couleur_choisie)
    return couleur

# Tortue 1
v1 = turtle.Turtle()
v1.speed(0)
v1.fillcolor('white')
v1.begin_poly()
v1.left(180)
v1.forward(30)
v1.left(180)
v1.circle(9, 120)
v1.seth(75)
v1.circle(-7, 150)
v1.seth(0)
v1.forward(9)
v1.right(90)
v1.forward(13)
v1.right(90)
v1.end_poly()
v1.clear()

pairs1 = v1.get_poly()
screen.register_shape("vitrail 1", pairs1)
v1.shape("vitrail 1")
v1.shapesize(3)
v1.seth(90)
v1.penup()
v1.goto(-1, 0)
v1.onclick(changer_couleur(v1))

# Tortue 2
v2 = turtle.Turtle()
v2.speed(0)
v2.fillcolor('white')
v2.begin_poly()
v2.seth(90)
v2.forward(13)
v2.seth(180)
v2.forward(9)
v2.seth(103)
v2.circle(7,79)
v2.seth(90)
v2.circle(-10,90)
v2.seth(60)
v2.circle(10,150)
v2.circle(-7,130)
v2.seth(90)
v2.forward(1)
v2.circle(-15, 180)
v2.forward(37)

v2.end_poly()
v2.clear()

pairs2 = v2.get_poly()
screen.register_shape("vitrail 2", pairs2)
v2.shape("vitrail 2")
v2.shapesize(3)
v2.seth(90)
v2.penup()
v2.goto(0,0)
v2.onclick(changer_couleur(v2))

# Tortue 4
## Elle s'appelle ainsi car il y avait une tortue 3 qui fonctionnait mal et qui se mettais au dessus des autres tortues.
v4 = turtle.Turtle()
v4.speed(0)
v4.fillcolor('white')
v4.begin_poly()
v4.seth(0)
v4.circle(9,120)
v4.seth(75)
v4.circle(-7, 71)
v4.seth(90)
v4.circle(-10,90)
v4.seth(60)
v4.circle(10,150)
v4.circle(-7,130)
v4.seth(270)
v4.forward(50)
v4.end_poly()
v4.clear()

pairs4 = v4.get_poly()
screen.register_shape("vitrail 4", pairs4)
v4.shape("vitrail 4")
v4.shapesize(3)
v4.seth(90)
v4.penup()
v4.goto(-90,0)
v4.onclick(changer_couleur(v4))


screen.mainloop()

