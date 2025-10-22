from turtle import Turtle

FONT=("Courier",15,"normal")

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.level=1
        self.ht()
        self.penup()
        self.goto(-250,275)
        self.update_score()

    def gameover(self):
        self.goto(0,0)
        self.write("Game Over!!",align="center",font=FONT)

    def update_score(self):
        self.clear()
        self.write(f"Level:{self.level}", align="center", font=FONT)


    def increase_level(self):
        self.level+=1
        self.update_score()

