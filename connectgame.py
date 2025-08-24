import pgzrun
import random
HEIGHT=500
WIDTH=500
sats=[]


def draw():
    number=0
    
    screen.blit('space.png',(0,0))
    for actor in sats:
        actor.draw()
        number=number+1
        screen.draw.text(str(number),(actor.x+20,actor.y+2),fontsize=30,color='white')
    for i in lines:
        screen.draw.line(i[0],i[1],color='white')

def spawn_sat():
    global satellite
    for i in range(8):
        satellite=Actor('satellite.png')
        satellite.x=random.randint(100,400)
        satellite.y=random.randint(100,400)
        sats.append(satellite)
lines=[]
def on_mouse_down(pos):
    if sats[0].collidepoint(pos):
        lines.append([sats[0].pos,sats[1].pos])

        
spawn_sat()
pgzrun.go()