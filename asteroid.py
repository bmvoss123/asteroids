import random

import pygame

from CircleShape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        old_radius = self.radius
        old_position = self.position
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        random_angle = random.uniform(20, 50)
        new_asteroid1_velocity = self.velocity.rotate(random_angle)
        new_asteroid2_velocity = self.velocity.rotate(-random_angle)
        new_asteroid_radius = old_radius - ASTEROID_MIN_RADIUS
        new_asteroid1 = Asteroid(old_position.x, old_position.y, new_asteroid_radius)
        new_asteroid2 = Asteroid(old_position.x, old_position.y, new_asteroid_radius)
        new_asteroid1.velocity = new_asteroid1_velocity * 1.2
        new_asteroid2.velocity = new_asteroid2_velocity * 1.2
