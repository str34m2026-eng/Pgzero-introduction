import pgzrun
import random
WIDTH=500
HEIGHT=500
Score=0
a=Actor("alien")
a.x=250
a.y=250 

def on_mouse_down(pos):
    global Score
    if a.collidepoint(pos):
        a.x=random.randint(0,500)
        a.y=random.randint(0,500)
        Score+=1
    else:
        Score=0




    
   

def draw():
    screen.fill("#38abe4")
    a.draw()
    screen.draw.text("Score"+str(Score),(0,0))

pgzrun.go()