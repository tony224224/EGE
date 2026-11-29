from turtle import *

tracer(0)
koef = 20
for i in range(4):
    forward(10 * koef)
    right(270)
up()
forward(3 * koef)
right(270)
forward(5 * koef)
right(90)
down()
for i in range(2):
    forward(10 * koef)
    right(270)
    forward(12 * koef)
    right(270)
up()
for x in range(-20, 20):
    for y in range(-20, 20):
        goto(x * koef, y * koef)
        dot(3)
exitonclick()

# 216
