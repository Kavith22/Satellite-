import pgzrun
import random
import time

HEIGHT=500
WIDTH=500
sats=[]
st=0
tp=0

def draw():
    global tp
    number=0
    screen.blit('space.png',(0,0))
    for actor in sats:
        actor.draw()
        number=number+1
        screen.draw.text(str(number),(actor.x+20,actor.y+2),fontsize=30,color='white')
    for i in lines:
        screen.draw.line(i[0],i[1],color='white')
    if numb<8:
        ct=time.time()
        tp=ct-st
        tp=round(tp,2)
        screen.draw.text(str(tp),(35,5),fontsize=30,color='white')
    else:
        screen.draw.text(('You got '+str(tp)),(20,20),fontsize=30,color='white')
        
def update():
    pass

def spawn_sat():
    global satellite
    global st
    st=time.time()
    for i in range(8):
        satellite=Actor('satellite.png')
        satellite.x=random.randint(100,400)
        satellite.y=random.randint(100,400)
        sats.append(satellite)

lines=[]
numb=0

def on_mouse_down(pos):
    global numb
    if numb<8:
        if sats[numb].collidepoint(pos):
            if numb:
                lines.append([sats[numb-1].pos,sats[numb].pos])
            numb=numb+1
    
spawn_sat()
pgzrun.go()