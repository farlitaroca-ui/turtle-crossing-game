from turtle import Screen
from player import Player
from cars import Cars
import time
import random
from level import Level

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("white")
screen.title("crossing game")
screen.tracer(0)

# objects

car_list = []
player = Player()
level = Level()

car_velocity = 5

screen.listen()

screen.onkey(player.move, "Up")



game_is_on = True

while game_is_on:
    screen.update()
    time.sleep(0.05)


    randon_n = random.randint(1,10)

    for car in car_list:
        car.car_move()

    if randon_n == 1:
        cars = Cars(car_velocity)
        car_list.append(cars)

    for car in car_list:
        if player.distance(car) < 20:
            game_is_on = False
            level.game_over_message()

    if player.ycor() > 290:
        level.increase_level()

        # eliminar todos los dibujos de autos en pantalla
        for car in car_list:
            car.hideturtle()

        car_list.clear()
        player.goto(0, -280)
        car_velocity += 1




screen.exitonclick()