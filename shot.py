import pygame
from constants import SHOT_RAIDUS
from circleshape import CircleShape

class Shot(CircleShape):
    def __init__(self, x, y, velocity):
        super().__init__(x, y, SHOT_RAIDUS)
        self.velocity = velocity

    def draw(self, screen):
        pygame.draw.circle(screen, (255, 0, 0), self.position, self.radius)

    def update(self, dt):
        self.position += self.velocity * dt