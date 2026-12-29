import turtle

t = turtle.Turtle()
t.color("purple")
t.speed(10)

for i in range(100):
    t.forward(i * 2)
    t.right(91)

turtle.done()
