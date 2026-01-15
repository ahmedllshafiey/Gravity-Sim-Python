from pygame.math import Vector2
from settings import G, SOFTENING

def compute_accelerations(bodies):
    accelerations = [Vector2() for _ in bodies]

    for i, body in enumerate(bodies):
        for j, other in enumerate(bodies):
            if i == j:
                continue

            r = other.pos - body.pos
            dist_sq = r.length_squared() + SOFTENING**2
            dist = dist_sq ** 0.5

            accelerations[i] += G * other.mass * r / (dist_sq * dist)

    return accelerations
