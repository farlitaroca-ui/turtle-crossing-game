from turtle import Turtle
import random

colors = ["red", "blue", "purple", "yellow", "green", "orange"]


class Cars(Turtle):
    def __init__(self,speed):
        super().__init__()
        random_y = random.randint(-240,280)
        random_x = random.randint(300, 500)
        self.shape("square")
        self.color(random.choice(colors))
        self.penup()
        self.shapesize(stretch_wid=1, stretch_len=2)
        self.setheading(180)
        self.goto(random_x,random_y)
        self.velocity = speed

    def car_move(self):
        self.forward(self.velocity)





