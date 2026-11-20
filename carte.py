class carte:
    def __init__(self,name,top,left,bottom,right,png):
        self.name = name
        self.top = top
        self.left = left
        self.bottom = bottom
        self.right = right
        self.png = png


kaaris=carte('Kaaris',10 ,9, 7, 2)
Satan=carte('Saton',2,6,10,6)
La_mère_à_Simon=carte('La_Mère_A_Simon',1,4,11,5)
Homer_Simpson=carte('Homer_Simpson',0,0,0,0)

import turtle
turtle.tracer(0, 0)
t = turtle.Turtle()
t.hideturtle()

for i in range(4):
    t.forward(100)
    t.right(90)

turtle.update()
turtle.done()

