import turtle

drawing_board  =turtle.Screen() #ekranı oluşturuyor.
drawing_board.bgcolor("light blue") #arkaplan rengi
drawing_board.title("Python Turtle") #baslik

'''
turtle_instance = turtle.Turtle()
turtle_instance.forward(100)
turtle_instance_2 = turtle.Turtle()
turtle_instance_2.left(45)
turtle_instance_2.forward(100)
'''

'''
#square
turtle_instance = turtle.Turtle()
turtle_instance.forward(100)
turtle_instance.left(90)
turtle_instance.forward(100)
turtle_instance.left(90)
turtle_instance.forward(100)
turtle_instance.left(90)
turtle_instance.forward(100)
turtle.done()

'''

'''
#square
turtle_instance = turtle.Turtle()
for i in range(4):
    turtle_instance.forward(100)
    turtle_instance.left(90)

turtle.done()


'''

'''
#star
turtle_instance = turtle.Turtle()
for i in range(5):
    turtle_instance.left(144)
    turtle_instance.forward(100)

turtle.done()
'''


#polygon
'''
turtle_instance = turtle.Turtle()
num_sides = int(input("enter sides:"))
angle = 360/num_sides
side_lenght = int(input("enter side length:"))
for i in range(num_sides):
    turtle_instance.left(angle)
    turtle_instance.forward(side_lenght)

turtle.done()
'''



