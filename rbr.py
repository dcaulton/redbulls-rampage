import pygame
import sys

pygame.init()
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()
FPS = 60

# Main game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    # Update logic here
    
    screen.fill((0, 0, 0))  # Black background
    # Render here
    
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()
