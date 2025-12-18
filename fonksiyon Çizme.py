import turtle


ekran=turtle.Screen()
ekran.bgcolor("white")
ekran.setup(1280,1280)

kalem=turtle.Turtle()
kalem.speed(5)
kalem.color("red")
kalem.shape("turtle")
kalem.pensize(10)
kalem.up()
kalem.goto(-640,0)
kalem.down()
kalem.forward(1280)
kalem.up()
kalem.goto(0,640)
kalem.color("blue")
kalem.down()
kalem.goto(0,-640)
kalem.up()
kalem.goto(0,0)

for i in range(16):
    kalem.color("red")
    kalem.pensize(5)
    kalem.circle(3)
    kalem.up()
    kalem.down()
    kalem.forward(40)




turtle.done()