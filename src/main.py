import pygame
from body import Body
from physics import compute_accelerations
from settings import *
import os


pygame.init()

# Get the directory of the current script
current_dir = os.path.dirname(os.path.abspath(__file__))

# Build full path to the icon
icon_path = os.path.join(current_dir, "..", "public", "icon.png")

# Load and set the icon
icon_surface = pygame.image.load(icon_path)
pygame.display.set_icon(icon_surface)
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Advanced Gravity Simulation")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 20)

# ---------------- Camera ----------------
class Camera:
    def __init__(self):
        self.offset = pygame.Vector2(WIDTH // 2, HEIGHT // 2)
        self.zoom = 1.0

    def world_to_screen(self, pos):
        return (pos * self.zoom + self.offset)

camera = Camera()

# ---------------- Bodies ----------------
sun = Body((0, 0), (0, 0), 6000, 18, YELLOW)

planets = [
    Body((140, 0), (0, -3.3), 10, 5, BLUE),
    Body((220, 0), (0, -2.6), 15, 6, RED),
    Body((320, 0), (0, -2.1), 20, 7, GREEN),
    Body((420, 0), (0, -1.8), 25, 8, WHITE),
]

bodies = [sun] + planets

# Initial accelerations
accs = compute_accelerations(bodies)
for body, acc in zip(bodies, accs):
    body.acc = acc

time_scale = 1.0
running = True

# ---------------- Main Loop ----------------
while running:
    clock.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Zoom
        if event.type == pygame.MOUSEWHEEL:
            camera.zoom *= 1 + event.y * ZOOM_SPEED

    keys = pygame.key.get_pressed()

    # Pan
    if keys[pygame.K_w]: camera.offset.y += PAN_SPEED
    if keys[pygame.K_s]: camera.offset.y -= PAN_SPEED
    if keys[pygame.K_a]: camera.offset.x += PAN_SPEED
    if keys[pygame.K_d]: camera.offset.x -= PAN_SPEED

    # Time scale
    if keys[pygame.K_UP]: time_scale *= 1.01
    if keys[pygame.K_DOWN]: time_scale *= 0.99

    dt = DT * time_scale

    # ---------------- Physics (Velocity Verlet) ----------------
    for body in bodies:
        body.verlet_position(dt)

    new_accs = compute_accelerations(bodies)

    for body, acc in zip(bodies, new_accs):
        body.verlet_velocity(acc, dt)

    # ---------------- Drawing ----------------
    screen.fill(BLACK)

    for body in bodies:
        body.draw(screen, camera)

    # HUD
    info = font.render(f"Time scale: {time_scale:.2f}", True, GRAY)
    screen.blit(info, (10, 10))

    pygame.display.flip()

pygame.quit()
