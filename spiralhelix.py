import turtle

turtle_screen = turtle.Screen()
turtle_screen.bgcolor("gray")
turtle_screen.title("spiralhelix")

turtle_instance = turtle.Turtle()
turtle.speed(0)
turtle_instance.color("black")

turtle_colors = ["red", "green", "blue", "yellow", "cyan"]

for i in range(15):
    turtle_instance.color(turtle_colors[i % 5])
    turtle_instance.left(90)
    turtle_instance.circle(15 * i)
    turtle_instance.circle(-15 * i)
    turtle_instance.left(i)

#turtle.done()
turtle.mainloop()