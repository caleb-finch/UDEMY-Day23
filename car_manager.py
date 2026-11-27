from turtle import Turtle, Screen
import random

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10


class CarManager:
    def __init__(self):
        self.cars_list = []
        self.level_increment = 0
        # rand_car = random.randint(0,5)
        # self.create_car()

    def create_car(self):
        random_chance = random.randint(1,6)
        if random_chance == 3:
            new_car = Turtle("square")
            new_car.shapesize(stretch_wid=1, stretch_len=2)
            new_car.penup()
            new_car.color(random.choice(COLORS))
            rand_y = random.randint(-260, 280)
            new_car.goto(300, rand_y)
            self.cars_list.append(new_car)
        # self.shape("square")
        # self.color(random.choice(COLORS))
        # self.shapesize(stretch_wid=1,stretch_len=2)
        # self.penup()
        # # self.goto(250,-250)
        # self.goto(250,self.find_random_starting_position())

    def move_cars(self):  
        for car in self.cars_list:
            car.backward(STARTING_MOVE_DISTANCE + self.level_increment)

    def next_level(self):
        self.level_increment += 5
        for car in self.cars_list:
            car.goto(-310,310)
        self.cars_list = []


# screen = Screen()
# screen.setup(width=600, height=600)
# car = CarManager()

# screen.exitonclick()
