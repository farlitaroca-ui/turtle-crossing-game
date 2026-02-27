from turtle import Turtle

class Level(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.hideturtle()
        self.color("black")
        self.level = 0
        self.goto(-250,250)
        self.increase_level()

    def increase_level(self):
        self.level += 1
        self.clear()
        self.write(arg=f"Level {self.level}", font=("Arial", 24, "bold"))

    def game_over_message(self):
        self.color("red")
        self.goto(-100,0)
        self.write(arg=f"GAME OVER", font=("Arial", 24, "bold"))