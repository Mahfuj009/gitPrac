# doraemon_turtle.py
# Drawing Doraemon with Python's turtle graphics
# Save and run: python doraemon_turtle.py

import turtle

def setup():
    screen = turtle.Screen()
    screen.setup(width=800, height=800)
    screen.title("Doraemon - Turtle Drawing")
    screen.bgcolor("white")
    return screen

t = turtle.Turtle()
t.hideturtle()
t.speed(0)
t.pensize(2)

def goto(x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()

def circle_fill(radius, color):
    t.fillcolor(color)
    t.begin_fill()
    t.circle(radius)
    t.end_fill()

# Draw head (big blue circle)
goto(0, -220)
t.pencolor("black")
t.fillcolor("#0093D1")  # Doraemon blue
t.begin_fill()
t.setheading(0)
t.circle(220)
t.end_fill()

# Face (white area)
goto(0, -120)
t.fillcolor("white")
t.begin_fill()
t.setheading(0)
t.circle(160)
t.end_fill()

# Left eye
goto(-70, 50)
t.fillcolor("white")
t.begin_fill()
t.setheading(0)
t.circle(40)
t.end_fill()
# Right eye
goto(30, 50)
t.begin_fill()
t.setheading(0)
t.circle(40)
t.end_fill()

# Eye pupils
goto(-70, 68)
t.fillcolor("black")
t.begin_fill()
t.circle(10)
t.end_fill()
goto(30, 68)
t.begin_fill()
t.circle(10)
t.end_fill()

# Nose
goto(-10, 40)
t.fillcolor("#E4002B")
t.begin_fill()
t.circle(18)
t.end_fill()
# Nose highlight
goto(-4, 52)
t.fillcolor("white")
t.begin_fill()
t.circle(5)
t.end_fill()

# Mouth (big arc)
goto(-100, -20)
t.setheading(-60)
t.pencolor("black")
t.pensize(4)
t.circle(120, 120)

# Smile line (vertical from nose)
goto(-10, 22)
t.setheading(-90)
t.pensize(3)
t.forward(60)

# Whiskers - three each side
t.pensize(3)
# left whiskers
goto(-20, 10)
t.setheading(180)
t.forward(80)
goto(-20, 0)
t.setheading(200)
t.forward(80)
goto(-20, -10)
t.setheading(220)
t.forward(80)
# right whiskers
goto(20, 10)
t.setheading(0)
t.forward(80)
goto(20, 0)
t.setheading(-20)
t.forward(80)
goto(20, -10)
t.setheading(-40)
t.forward(80)

# Collar (red)
goto(-200, -100)
t.pensize(1)
t.fillcolor("#D91E18")
t.begin_fill()
t.setheading(0)
t.forward(400)
t.right(90)
t.forward(30)
t.right(90)
t.forward(400)
t.right(90)
t.forward(30)
t.end_fill()

# Bell (yellow circle)
goto(0, -120)
t.fillcolor("#FFD24D")
t.begin_fill()
t.setheading(0)
t.circle(28)
t.end_fill()
# Bell inner line
goto(-18, -120)
t.pensize(3)
t.setheading(0)
t.forward(36)
# Bell clapper
goto(0, -150)
t.fillcolor("black")
t.begin_fill()
t.circle(6)
t.end_fill()

# Pocket (semi-circle)
goto(0, -70)
t.pensize(2)
t.fillcolor("white")
t.begin_fill()
t.setheading(180)
t.circle(90, 180)  # semicircle pocket
t.end_fill()
# pocket top line
goto(-90, -70)
t.setheading(0)
t.forward(180)

# Hands (simple circles)
goto(-170, -40)
t.fillcolor("#0093D1")
t.begin_fill()
t.circle(30)
t.end_fill()
goto(170, -40)
t.begin_fill()
t.circle(30)
t.end_fill()

# Feet
goto(-110, -230)
t.fillcolor("white")
t.begin_fill()
t.setheading(0)
t.circle(30)
t.end_fill()
goto(110, -230)
t.begin_fill()
t.circle(30)
t.end_fill()

# Final touches: outline face circle for crispness
t.pensize(3)
goto(0, -220)
t.pencolor("black")
t.setheading(0)
t.circle(220)

# Done
t.penup()
goto(0, -300)
t.pendown()
t.pencolor("black")
t.write("Doraemon (stylized) — drawn with turtle", align="center", font=("Arial", 14, "normal"))

# Keep window open until closed by user
turtle.done()
