from turtle import Screen
import time
from car_manager import CarManager
from player import Player
from scoreboard import Scoreboard

screen=Screen()
screen.setup(width=600,height=600)
screen.tracer(0)
car_manager=CarManager()
player=Player()
scoreboard=Scoreboard()

screen.listen()
screen.onkey(player.up,"Up")
screen.onkey(player.up,"w")

is_game_on=True
while is_game_on:
    time.sleep(0.1)
    screen.update()

    car_manager.create_car()
    car_manager.car_move()

    for car in car_manager.all_cars:
        if car.distance(player) <20:
            scoreboard.gameover()
            is_game_on=False

    if player.is_crossed_finishline():
        player.go_to_start()
        scoreboard.increase_level()
        car_manager.level_up()




screen.exitonclick()