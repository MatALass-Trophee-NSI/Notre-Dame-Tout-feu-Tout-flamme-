# Créé par qave, le 03/10/2024 en Python 3.7
import turtle
t=turtle.Pen()
def arches_latérales():
    #construction arches latérales
    t.speed(2)
    t.seth(90)
    t.down()
    t.forward(80)
    t.circle(100,59.5)
    t.seth(210.5)
    t.circle(100,59.5)
    t.forward(80)
    t.seth(0)
    t.forward(99)

def arche_centrale():
    #construction arche centrale
    t.speed(2)
    t.seth(90)
    t.down()
    t.forward(100)
    t.circle(90,75)
    t.seth(195)
    t.circle(90,75)
    t.forward(100)
    t.seth(0)
    t.forward(132)

def trois_arches():
    #assemblage des trois arches
    t.up()
    t.seth(0)
    t.backward(200)
    t.down()
    t.forward(18+99)
    arches_latérales()
    t.forward(18+132)
    arche_centrale()
    t.forward(18+99)
    arches_latérales()
print(trois_arches())

