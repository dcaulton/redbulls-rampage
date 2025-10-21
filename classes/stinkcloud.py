import pygame
import random

# StinkCloud class
class StinkCloud:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x - 50, y - 50, 100, 100)
        self.timer = random.randint(300, 600)  # 5-10 sec at 60 FPS
        self.color = (139, 69, 19)  # Brownish stink

    def update(self):
        self.timer -= 1
        return self.timer > 0  # True if active

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, self.rect.center, 50, width=2)  # Cloudy circle
