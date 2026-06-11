import pygame
import random
from logger import log_event
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS

class Asteroids(CircleShape):
    def __init__(self, x, y, radius:float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += (self.velocity * dt)
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius == ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        new_angle = random.uniform(20 , 50)
        asteroid_vector1 = self.velocity.rotate(new_angle)
        asteroid_vector2 = self.velocity.rotate(-new_angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        new_asteroid_1 = Asteroids(self.position.x, self.position.y, new_radius)
        new_asteroid_2 = Asteroids(self.position.x, self.position.y, new_radius)
        new_asteroid_1.velocity = asteroid_vector1 * 1.2
        new_asteroid_2.velocity = asteroid_vector2 * 1.2
        