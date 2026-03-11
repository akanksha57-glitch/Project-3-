#set up the screen 
import turtle
import time
import random

delay=0.2


wn=turtle.Screen()
wn.title("Snake Game")
wn.bgcolor("Green")
wn.setup(width=600, height=600)
wn.tracer(0)

#snake head
head=turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("black")
head.penup()
head.goto(0,0)
head.direction="stop"

#snake food
food=turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("white")
food.penup()
food.goto(0,100)

segments=[]

#for creating a score board, let be as pen 
pen=turtle.Turtle()
pen.speed(0)
pen.shape("square")
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0,260)
pen.write("Score: 0  High score: 0 ", align="center", font=("Courier" , 24, "normal"))

#functions

def go_up():
    if head.direction != "down": #becuz when your going up and than directly press down basically it hits itself thus the game starts allover
        head.direction="up"       # thus the only way you go up is by not going down 

def go_down():
    if head.direction != "up":
        head.direction="down"

def go_right():
    if head.direction != "left":
        head.direction="right"

def go_left():
    if head.direction != "right":
        head.direction="left"

def move():
    if head.direction=="up":
        y=head.ycor()
        head.sety(y + 20)
    if head.direction=="down":
        y=head.ycor()
        head.sety(y - 20)
    if head.direction=="right":
        x=head.xcor()
        head.setx(x + 20)
    if head.direction=="left":
        x=head.xcor()
        head.setx(x - 20)

#keyboard bindings
wn.listen()
wn.onkeypress(go_up, "Up")
wn.onkeypress(go_down, "Down")
wn.onkeypress(go_left, "Left")
wn.onkeypress(go_right, "Right")


#main loop game
while True:
    wn.update()

    #check for the collusions with the border
    if head.xcor()>290 or head.xcor()<-290 or head.ycor()>290 or head.ycor()<-290:
        time.sleep(1)
        head.goto(0,0)
        head.direction = "stop"
        
        #hide the segments after collusion with the border
        for segment in segments:
            segment.goto(1000,1000)
            
        #thus clear the segments list starting the game again
        segments.clear()

    if head.distance(food)<20:
        #move the food to a random spot
        x=random.randint(-290,290)
        y=random.randint(-290,290)
        food.goto(x,y)

        #add a segment
        new_segment=turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("circle")
        new_segment.color("grey")
        new_segment.penup()
        segments.append(new_segment)
    
    #move the end segment first in reverse order
    for i in range(len(segments)-1,0,-1):
        x=segments[i-1].xcor()
        y=segments[i-1].ycor()
        segments[i].goto(x,y)

    #move segment 0 to where the head is
    if len(segments) > 0:
        x=head.xcor()
        y=head.ycor()
        segments[0].goto(x,y)


    move()
    
    #head collusions with the body 
    for segment in segments:
        if segment.distance(head)<20:
            time.sleep(1)
            head.goto(0,0)
            head.direction="stop"

            #hide the segments after collusion with the border
            for segment in segments:
                segment.goto(1000,1000)
            
            #thus clear the segments list starting the game again
            segments.clear()


    time.sleep(delay)



wn.mainloop()