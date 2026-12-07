import pygame
from circleshape import CircleShape
from shot import Shot
from constants import PLAYER_RADIUS, LINE_WIDTH, PLAYER_TURN_SPEED, PLAYER_SPEED, PLAYER_SHOOT_SPEED,PLAYER_SHOOT_COOLDOWN_SECONDS

class Player(CircleShape) :
    def __init__(self,x: float,y: float):
        super().__init__(x,y,float(PLAYER_RADIUS))
        # self.radius = PLAYER_RADIUS
        self.rotation = 0.0
        self.shoot_cooldown = 0.0

    # def triangle(self) -> list[pygame.Vector2]:
    #     forward = pygame.Vector2(0,1).rotate(self.rotation )
    #     right = pygame.Vector2(0, 1).rotate(self.rotation + 90)*self.radius/1.5
    #     a = self.position + forward * self.radius
    #     b = self.position - forward * self.radius - right
    #     c = self.position - forward * self.radius + right
    #     return [a,b,c]

    def blueprint(self) -> list[pygame.Vector2]:
        up_left = pygame.Vector2(0,1).rotate(self.rotation - 45)
        up_right= pygame.Vector2(0,1).rotate(self.rotation + 45)
        a = self.position + up_left * self.radius
        c = self.position - up_left * self.radius
        b = self.position + up_right * self.radius
        d = self.position - up_right * self.radius
        return [a,b,c,d]

    def rotate(self,dt: float) -> None:
        self.rotation += PLAYER_TURN_SPEED * dt

    def move(self,dt: float) -> None:
        motion_vector = pygame.Vector2(0,1).rotate(self.rotation)
        self.position += motion_vector*PLAYER_SPEED*dt

    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_h]:
            self.rotate(-dt)
        if keys[pygame.K_l]:
            self.rotate(dt)
        if keys[pygame.K_j]:
            self.move(-dt)
        if keys[pygame.K_k]:
            self.move(dt)
        if keys[pygame.K_SPACE]:
            self.shoot()
            self.shoot_cooldown -= dt

    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.blueprint(), LINE_WIDTH)

    def shoot(self) -> None:
        if self.shoot_cooldown > 0 :
            return
        self.shoot_cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS
        bullet = Shot(self.position.x, self.position.y)
        bullet.velocity = pygame.Vector2(0,1).rotate(self.rotation)*PLAYER_SHOOT_SPEED
