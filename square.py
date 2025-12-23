import turtle

# Set up the screen
screen = turtle.Screen()
screen.bgcolor("white")  # Set background color

# Create a turtle object
t = turtle.Turtle()
t.shape("turtle")
t.color("black")  # Set the turtle's color

# Function to draw a square
def draw_square():
    for _ in range(4):  # Loop 4 times to draw the 4 sides of the square
        t.forward(100)  # Move the turtle forward by 100 units
        t.left(90)      # Turn the turtle left by 90 degrees

# Call the function to draw the square
draw_square()

# Keep the window open until clicked
turtle.done()
