import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)


player = Player()
car_manager = CarManager()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(player.move_up, "Up")

game_is_on = True
while game_is_on:
    car_manager.generate_car()
    car_manager.drive_cars(scoreboard.level)

    time.sleep(0.1)
    screen.update()

    # check if player has reached the crossline
    if player.has_crossed_line():
        scoreboard.level_up()
        player.reset_position()

    # check if player has been hit by a car
    for car in car_manager.cars:
        if player.distance(car) < 20:
            game_is_on = False
            scoreboard.game_over()

screen.exitonclick()