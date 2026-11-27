from turtle import Turtle, Screen

FONT = ("Courier", 24, "normal")
LEVEL_POSITION = (-220,240)

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.level = 1
        self.penup()
        self.hideturtle()
        self.pencolor("black")
        self.goto(LEVEL_POSITION)
        self.show_score()

    def show_score(self):
        self.write(arg=f"LEVEL: {self.level}", move=False, align="center", font=FONT)

    def game_over(self):
        self.goto(0,0)
        self.write(arg=f"GAME OVER", move=False, align="center", font=FONT)

    def next_level(self):
        self.clear()
        self.level += 1
        self.show_score()

class FinishLine(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.hideturtle()
        self.color("black")
        self.goto(-300, 280)
        for _ in range(30):
            self.pendown()
            self.forward(10)
            self.penup()
            self.forward(10)


# screen = Screen()
# screen.setup(width=600, height=600)

# level = Scoreboard()
# finishline = FinishLine()
# screen.exitonclick()
