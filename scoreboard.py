from turtle import Turtle

FONT = ("Courier", 24, "normal")


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.lvl = 0
        self.level()

    def game_over(self):
        self.goto(0, 0)
        self.write("GAME OVER!", align='center', font=FONT)

    def level(self):
        self.goto(-280, 265)
        self.write(f"Level: {self.lvl}", align='left', font=FONT)
        self.clear()
        self.lvl +=1
        self.write(f"Level: {self.lvl}", align='left', font=FONT)