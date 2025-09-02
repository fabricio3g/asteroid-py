import pygame
from constants import *
from circleshape import CircleShape
from shoot import Shot


class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.timer = 0
        

    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), 2)

    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
    
        return [a, b, c]

    def shoot(self):
        if self.timer > 0:
            "You can't shoot yet!"
            return
        # Create direction vector and rotate it to match player orientation
        # Using (0, -1) because in Pygame, negative Y is upward
        else:
            direction = pygame.Vector2(0, 1).rotate(self.rotation)
            Shot(self.position.x, self.position.y, direction)
            self.timer = PLAYER_SHOOT_COOLDOWN


    def update(self, dt):
        print(dt )
        print(self.timer )
        self.timer -= dt
        
        keys = pygame.key.get_pressed()

        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_SPACE]:
            self.shoot() 

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def move(self, dt):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * PLAYER_SPEED * dt

