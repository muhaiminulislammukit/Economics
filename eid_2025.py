import turtle
import time

# Screen setup
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Eid Mubarak 2025 - Love Animation")

# Turtle for heart
heart = turtle.Turtle()
heart.pensize(3)
heart.speed(1)
heart.color("red")

# Function to draw heart shape
def draw_heart():
    heart.begin_fill()
    heart.left(140)
    heart.forward(180)
    heart.circle(-90, 200)
    heart.left(120)
    heart.circle(-90, 200)
    heart.forward(180)
    heart.end_fill()

# Draw heart
draw_heart()

# Turtle for text
text = turtle.Turtle()
text.hideturtle()
text.color("white")
text.penup()
text.goto(0, -50)

# Show "Eid Mubarak 2025"
text.write("Eid Mubarak 2025", align="center", font=("Arial", 24, "bold"))

# Delay to hold screen
time.sleep(3)

# Clear and show greetings
screen.clear()
screen.bgcolor("darkblue")

text.goto(0, 50)
text.color("yellow")
text.write("Assalamu Alaikum", align="center", font=("Arial", 22, "bold"))
time.sleep(2)

text.goto(0, 0)
text.write("I am Mukit", align="center", font=("Arial", 20, "normal"))
time.sleep(2)

text.goto(0, -50)
text.write("Welcome to my Home", align="center", font=("Arial", 20, "italic"))

# Keep window open
turtle.done()