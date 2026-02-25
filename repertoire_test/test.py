# Créé par Quentin Avé, le 19/11/2024 en Python 3.7
import turtle

import turtle as t

screen = turtle.Screen()

def carre ():
    t.forward(100)
    t.left(90)
    t.forward(100)
    t.left(90)
    t.forward(100)
    t.left(90)
    t.forward(100)
square = carre()

screen.register_shape('carre', square)

t.shape('carre')

t.forward(300)



