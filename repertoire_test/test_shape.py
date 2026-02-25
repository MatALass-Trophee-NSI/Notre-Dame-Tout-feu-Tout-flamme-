# Créé par Quentin Avé, le 19/11/2024 en Python 3.7
import turtle

import turtle as t

screen = turtle.Screen()
s=turtle.Turtle()
def carre ():
    s.forward(100)
    s.left(90)
    s.forward(100)
    s.left(90)
    s.forward(100)
    s.left(90)
    s.forward(100)

square=s.get_shapepoly(carre())
screen.register_shape("carre", tuple(square))

t.shape("carre")

t.forward(300)



