import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard, FinishLine

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)
player = Player()
level = Scoreboard()
finishline = FinishLine()
car_manager = CarManager()

screen.listen()
screen.onkey(fun=player.move, key="Up")

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    car_manager.create_car()
    car_manager.move_cars()

    #Detect if Turtle hit a car
    for car in car_manager.cars_list:
        if car.distance(player) < 25:
            game_is_on = False
            level.game_over()

    #Detect if Turtle made it to the finish line
    if player.ycor() > 260:
        player.place_starting_position()
        level.next_level()
        car_manager.next_level()

    # if car.distance(player) < 25:
    #     game_is_on = False
    #     level.game_over()


screen.exitonclick()
