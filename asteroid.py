import random

from constants import *
from circleshape import CircleShape
import pygame

from logger import log_event


class Asteroid(CircleShape):
    def __init__(self,x,y,radius):
        super().__init__(x,y,radius)

    def draw(self,screen):
        pygame.draw.circle(screen,[255,255,255],self.position,self.radius,width = 2)

    def update(self,dt):
        self.position +=  self.velocity*dt

    def split(self): #Added CH4 L6 Bootdev
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle1 = random.uniform(20,50)
            angle2 =-1*angle1
            vector1 = self.velocity.rotate(angle1)
            vector2 = self.velocity.rotate(angle2)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            asteroid1 = Asteroid(self.position.x,self.position.y,new_radius)
            asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
            asteroid1.velocity = vector1*1.2
            asteroid2.velocity = vector2*1.2
