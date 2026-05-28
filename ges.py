import pygame
import numpy as np
from random import randint
from pygame.locals import *
from math import pi


pygame.init()
screen = pygame.display.set_mode((1900, 1000),RESIZABLE)
clock = pygame.time.Clock()
running = True





class Particle():
    color:pygame.color.Color
    radius:float
    charge:np.typing.NDArray[np.float64]
    mass:float
    intrinsic_motions: np.typing.NDArray[np.float64]
    extrinsic_motions: np.typing.NDArray[np.float64]
    surface:pygame.surface.Surface
    name:str

    def __init__(self,color,radius,charge,mass,motions,surface,name=""):
        self.color=color
        self.radius=radius
        self.charge=np.array(charge)
        self.mass=mass
        self.intrinsic_motions=motions
        self.extrinsic_motions=np.zeros((MAX_ORDER+1,2))
        self.surface=surface
        self.name=name
    
    def draw(self):
        #print(f"{self.name} draw")
        pygame.draw.circle(screen,self.color,self.intrinsic_motions[0]+self.extrinsic_motions[0],self.radius)

    def get_position(self):
        return self.intrinsic_motions[0]+self.extrinsic_motions[0]

    def interact(self,other):
        print(self.name)
        q1=self.charge
        q2=other.charge
        displacement:np.typing.NDArray=self.get_position()-other.get_position()


        r=np.linalg.norm(displacement)
        direction=displacement/r
        
        if r < self.radius+other.radius:
            #print(f"Colision detected {randint(1,100)}")
            volume=4/3*pi*(self.radius**3)
            intersection=sphere_intersection_area(r,self.radius,other.radius)
            print(f"volume={volume},inetersection={intersection}")
            ratio=(volume-intersection)/volume
            print(f"ratio={ratio}")
            q1=q1*ratio

        for n in range(MAX_ORDER+1):
            force= q1 @ K(r)[:,:,n] @ q2
            motion = direction*(force/self.mass)
            self.extrinsic_motions[n]+=motion

    def move(self):
        for n in range(MAX_ORDER,0,-1):
            self.intrinsic_motions[n-1]+=(self.intrinsic_motions[n]+self.extrinsic_motions[n])

            

    def update(self):
        self.extrinsic_motions=np.zeros((MAX_ORDER+1,2))
        for particle in particleList:
            if particle is self:
                continue
            self.interact(particle)
        self.move()
        self.draw()


def sphere_intersection_area(d,R,r):
    v1 = (pi*(R+r-d)**2)*(d**2+2*d*r-3*r**2+2*d*R+6*r*R-3*R**2)/(12*d) 




















    v2 = pi*((R+r-d)**2)*(d*d+2*d*r-3*r*r+2*d*R+6*r*R-3*R*R)/(12*d)






























    #v3
    t1=(R+r-d)**2
    t2=d**2
    t21=2*d*r
    t3=-3*r*r
    t4=2*d*R
    t5=6*r*R
    t6=-3*R*R
    t7=12*d
    v3=pi*t1*(t2+t21+t3+t4+t5+t6)/t7
    print(f"{d},{r},{R}")
    return v3

MAX_ORDER=2
deltat=clock.tick(60)/1000
def K(r):
    return np.array([[[0,0,10*r**-2],[0,0,50*r**-2]],
                     [[0,0,50*r**-2],[0,0,10*r**-2]]])


p=Particle(pygame.color.Color(255,0,0),40,[16,12],1,[[500,500],[0,0],[0,0]],screen,"red")
p2=Particle(pygame.color.Color(0,255,0),40,[-16,4],1,[[1500,500],[0,0],[0,0]],screen,"green")
p3=Particle(pygame.color.Color(0,0,255),40,[-2,-4],1,[[1000,800],[0,0],[0,0]],screen,"blue")

particleList:list[Particle] = [p,p2]

while running:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(pygame.color.Color(252,252,252))
        
    for particle in particleList:
        particle.update()

    pygame.display.flip()

    deltat = clock.tick(60) /1000

pygame.quit()

