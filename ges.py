import pygame
import numpy as np


pygame.init()
screen = pygame.display.set_mode((1900, 1000))
clock = pygame.time.Clock()
running = True


class Particle():
    color:pygame.color.Color
    radius:float
    charge:list[float]
    mass:float
    intrinsic_motions: np.typing.NDArray[np.float64]
    extrinsic_motions: np.typing.NDArray[np.float64]
    surface:pygame.surface
    name:str

    def __init__(self,color,radius,charge,mass,motions,surface,name=""):
        self.color=color
        self.radius=radius
        self.charge=charge
        self.mass=mass
        self.intrinsic_motions=motions
        self.extrinsic_motions=np.zeros((MAX_ORDER+1,2))
        self.surface=surface
        self.name=""
    
    def draw(self):
        pygame.draw.circle(screen,self.color,self.intrinsic_motions[0]+self.extrinsic_motions[0],self.radius)

    def get_position(self):
        return self.intrinsic_motions[0]+self.extrinsic_motions[0]

    def interact(self,other):
        q1=self.charge
        q2=other.charge
        displacement:np.typing.NDArray=self.get_position()-other.get_position()
        r=np.linalg.norm(displacement)
        if r < 80:
            print("aaa")
            return
        direction=displacement/r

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



MAX_ORDER=2
deltat=clock.tick(60)/1000
def K(r):
    return np.array([[[0,0,1000*r**-2]]])


p=Particle(pygame.color.Color(255,0,0),40,[4],1,[[500,500],[0,0],[0,0]],screen,"red")
p2=Particle(pygame.color.Color(0,255,0),40,[-4],1,[[1500,500],[0,0],[0,0]],screen,"green")
p3=Particle(pygame.color.Color(0,0,255),40,[-2],1,[[1000,800],[0,0],[0,0]],screen,"blue")

particleList:list[Particle] = [p,p2,p3]

while running:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        
    for particle in particleList:
        particle.update()

    screen.fill(pygame.color.Color(252,252,252))
    p.draw()
    p2.draw()
    p3.draw()

    pygame.display.flip()

    deltat = clock.tick(60) /1000

pygame.quit()

