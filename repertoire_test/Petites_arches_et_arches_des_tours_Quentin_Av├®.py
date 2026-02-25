# Créé par qave, le 10/10/2024 en Python 3.7
import turtle
t=turtle.Pen()
def Dessiner_arches_des_tours()-> None :
    #construction arches des tours
    t.seth(90)
    t.down()
    t.forward(165)
    t.circle(30,59.5)
    t.seth(210.5)
    t.circle(30,59.5)
    t.forward(165)
    t.seth(0)
    t.forward(30)

def Dessiner_petites_arches()-> None :
    #construction des petites arches des arches du premier niveau
    t.seth(90)
    t.down()
    t.forward(50)
    t.circle(15,180)
##    t.seth(210.5)
##    t.circle(30,59.5)
    t.forward(50)
    t.seth(0)
    t.forward(30)

def Dessiner_petites_arches_et_arches_tours()->None :
    #construction petites arches et arches tours
    t.seth(180)
    t.forward(18+13)
    Dessiner_petites_arches()
    t.seth(180)
    t.forward(30+13)
    Dessiner_petites_arches()
    t.seth(180)
    t.forward(30+13+18+132+18+13)
    Dessiner_petites_arches()
    t.seth(180)
    t.forward(30+13)
    Dessiner_petites_arches()
    t.seth(180)
    t.forward(30+13+18)
    t.seth(90)
    t.forward(134+66)
    t.seth(0)
    t.forward(18+13+30)
    Dessiner_arches_des_tours()
    t.forward(13+30)
    Dessiner_arches_des_tours()
    t.forward(13+18+132+18+13+30)
    Dessiner_arches_des_tours()
    t.forward(13+30)
    Dessiner_arches_des_tours()
    t.forward(18)
print(Dessiner_petites_arches_et_arches_tours())


