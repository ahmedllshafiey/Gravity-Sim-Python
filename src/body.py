import pygame
from pygame.math import Vector2
from collections import deque

class Body:
    def __init__(self, pos, vel, mass, radius, color):
        self.pos = Vector2(pos)
        self.vel = Vector2(vel)
        self.acc = Vector2()
        self.mass = mass
        self.radius = radius
        self.color = color
        self.trail = deque(maxlen=400)

    def verlet_position(self, dt):
        self.pos += self.vel * dt + 0.5 * self.acc * dt * dt
        self.trail.append(self.pos.copy())

    def verlet_velocity(self, new_acc, dt):
        self.vel += 0.5 * (self.acc + new_acc) * dt
        self.acc = new_acc

    def draw(self, screen, camera):
        # Draw trail
        if len(self.trail) > 2:
            points = [camera.world_to_screen(p) for p in self.trail]
            pygame.draw.lines(screen, self.color, False, points, 1)

        pygame.draw.circle(
            screen,
            self.color,
            camera.world_to_screen(self.pos),
            max(2, int(self.radius * camera.zoom))
        )
