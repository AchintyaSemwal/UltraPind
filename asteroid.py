import pygame
from circleshape import CircleShape
from logger import log_event
from random import uniform
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS

class Asteroid(CircleShape) :
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x,y,radius)

    def draw(self, screen) :
        pygame.draw.circle(screen,"white",self.position,self.radius,LINE_WIDTH)

    def update(self, dt: float):
        self.position += self.velocity * dt

    def split(self) :
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event('asteroid_split')
        angle = uniform(20,50)
        child1 = Asteroid(self.position.x, self.position.y, self.radius - ASTEROID_MIN_RADIUS)
        child2 = Asteroid(self.position.x, self.position.y, self.radius - ASTEROID_MIN_RADIUS)
        child1.velocity = self.velocity.rotate(angle)*1.2
        child2.velocity = self.velocity.rotate(-angle)*1.2
