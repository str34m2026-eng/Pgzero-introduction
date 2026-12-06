import pgzrun
import random
WIDTH=500
HEIGHT=500
Score=0
a=Actor("alien")
a.x=250
a.y=250 
state=0


def on_mouse_down(pos):
    global Score
    global state
    if a.collidepoint(pos):
        a.x=random.randint(0,500)
        a.y=random.randint(0,500)
        Score+=1
        state=0
       
    else:
        
        Score=0
        state=1
        




    
   

def draw():
    screen.blit("sky",(0,0))
    a.draw()
    screen.draw.text("Score:"+str(Score),(0,0))
    
    if state==1:
        screen.draw.text("Missed",(a.x+40,a.y-40),fontsize=50,color="#87CEEB")

    elif state==0:
        screen.draw.text("Good shot!",(a.x+40,a.y-40),fontsize=50,color="#32CD32")

    else:
        screen.draw.text("Good shot!",(a.x+40,a.y-40),fontsize=50,color="#32CD32")

    
pgzrun.go()