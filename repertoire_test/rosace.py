# Créé par qave, le 15/10/2024 en Python 3.
import turtle
t=turtle.Pen()
t.speed(11)
def Dessiner_rosace()->None:
    t.seth(0)
    t.fillcolor('blue')
    t.begin_fill()
    t.circle(65)
    t.end_fill()
    t.color('black')
    #rosace 1

    #première moitié rosace 1
    t.seth(90)
    t.up()
    t.forward(65)
    t.down()
    t.seth(0)
    t.circle(65,60)
    t.left(120)
    t.circle(65,120)
    t.left(120)
    t.circle(65,120)
    t.left(120)
    t.circle(65,60)
    #deuxième moitié rosace 1
    t.seth(180)
    t.circle(65,60)
    t.left(120)
    t.circle(65,120)
    t.left(120)
    t.circle(65,120)
    t.left(120)
    t.circle(65,60)

    #rosace 2
     #première moitié rosace 2
    t.seth(330)
    t.circle(65,60)
    t.left(120)
    t.circle(65,120)
    t.left(120)
    t.circle(65,120)
    t.left(120)
    t.circle(65,60)
    #deuxième moitié rosace 2
    t.seth(30)
    t.circle(65,60)
    t.left(120)
    t.circle(65,120)
    t.left(120)
    t.circle(65,120)
    t.left(120)
    t.circle(65,60)

    #colorier intersection
    for i in range (12):
        t.fillcolor('red')
        t.begin_fill()
        t.circle(65,30)
        t.left(150)
        t.circle(65,30)
        t.left(120)
        t.end_fill()

    #colorier le contour
    t.up()
    t.seth(0)
    t.forward(65)
    t.left(150)
    t.down()
    for i in range (12):
        t.fillcolor('crimson')
        t.begin_fill()
        t.circle(65,30)
        t.right(150)
        t.circle(65,30)
        t.left(120)
        t.end_fill()

    #replacement en bas de la rosace
    t.up()
    t.seth(180)
    t.forward(65)
    t.seth(270)
    t.forward(65)
    t.seth(0)
    t.down()
    t.color('darkgoldenrod')