'''
This program has one purpose only: to produce animation for my podcast live videos.
I did not want to make videos on any website like Canvas, etc.. instead,
I want to code this myself using Python.
'''
import pygame
import sys
import math
import time
import random

# Initialize pygame
pygame.init()

#Windows Setup
WIDTH, HEIGHT = 600, 250
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Podcast Streaming Animation - Full Retro CRT")

# Colors
BLACK = (10, 10, 10)
DARK_GREEN = (20, 40, 20)
RED = (255, 60, 60)
WHITE = (230, 230, 230)

# Font
font = pygame.font.SysFont("Courier New", 40, bold=True)

clock = pygame.time.Clock()
start_time = time.time()

#Variables for moving horizontal lines
line_offset = 0

def draw_scanlines(surface, offset = 0):
    '''
    Overlay faint scanlines for CRT effect with optional vertical offset.
    CRT stands for Cathodic or Cathod ... hold on .. 
    ok, so it's Cathode Ray Tube - a monitor, you young people haven't had the privilege
    to experience :)
    '''
    for y in range(-offset, HEIGHT, 4):
        pygame.draw.line(surface, (0,0,0), (0,y), (WIDTH, y), 1)

def draw_glow_circle(surface, color, pos, radius, intensity = 5):
    '''Drawing here a glowing circle, a blinking one with multiple layers'''
    for i in range(intensity, 0, -1):
        alpha = int(50 / i)
        glow_surface = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        pygame.draw.circle(glow_surface,(*color, alpha), pos, radius + i * 3)
        surface.blit(glow_surface, (0,0))

def draw_glow_text(surface, text, font, color, pos, intensity = 5):
    '''Draw glowing text with multiple layers.
    The multiple layers for retro-vibe effect, only!'''
    base = font.render(text, True, color)
    for i in range(intensity, 0, -1):
        glow_surface = font.render(text, True, color)
        glow_surface.set_alpha(30)
        surface.blit(glow_surface, (pos[0] - i, pos[1]))
        surface.blit(glow_surface, (pos[0] + i, pos[1]))
        surface.blit(glow_surface, (pos[0], pos[1] - i))
        surface.blit(glow_surface, (pos[0], pos[1] + i))
    surface.blit(base, pos)

def apply_crt_curve(x,y):
    '''Apply slight barrel distortion for CRT effect, again this all 
    for retro-vibe effect'''
    curve_strength = 0.05
    center_x = WIDTH / 2
    offset = (x - center_x) * curve_strength
    return int(x), int(y + offset)


#Main animation loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Background with subtle flicker
    flicker = random.randint(-10, 10)
    bg_color = (
            max(0, DARK_GREEN[0] + flicker),
            max(0, DARK_GREEN[1] + flicker),
            max(0, DARK_GREEN[2] + flicker),
    )
    screen.fill(bg_color)

    # Update moving line offset
    line_offset = (line_offset + 1) % 4
    draw_scanlines(screen, line_offset)

    # Pulse effect for circle
    elapsed = time.time() - start_time
    radius = 15 + int(5 * math.sin(elapsed * 5))

    # Draw glowing circle with CRT curve
    cx, cy = apply_crt_curve(80, HEIGHT // 2)
    draw_glow_circle(screen, RED, (cx, cy), radius)
    pygame.draw.circle(screen, RED, (cx, cy), radius)

    # Static "PODCAST" with CRT curve
    px, py = apply_crt_curve(150, HEIGHT // 2 - 20)
    draw_glow_text(screen, "PODCAST", font, WHITE, (px, py))

    # Blinking "STREAMING ... " with CRT curve
    if int(elapsed * 2) % 2 == 0:
        sx, sy = apply_crt_curve(350, HEIGHT // 2 - 20)
        draw_glow_text(screen, "STREAMING", font, RED, (sx, sy))

    # Update display
    pygame.display.flip()
    clock.tick(60)

    # and I think that's all ..
    # Let's put it to test


