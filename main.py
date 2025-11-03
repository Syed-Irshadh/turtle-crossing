import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

tur = Player()
car = CarManager()
score = Scoreboard()

screen.listen()
screen.onkeypress(tur.move_up, "Up")
screen.onkeypress(tur.move_down, "Down")




game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    car.create_car()
    car.move()

    for cars in car.all_car:
        if cars.distance(tur) < 26:
            game_is_on = False
            score.game_over()

    if tur.ycor() > 290:
        tur.res()
        car.increase_speed()
        score.level()




screen.exitonclick()