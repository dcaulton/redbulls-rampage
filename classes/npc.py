import pygame
import random
from .stinkcloud import StinkCloud

# NPC class (base for Fortuna, students, and Uncle Jessie)
class NPC(pygame.sprite.Sprite):
    def __init__(self, gd, x, y, color, speed=2, immune_to_stink=False):
        super().__init__()
        self.gd = gd
        self.image = pygame.Surface((40, 40))
        self.image.fill(color)
        self.rect = self.image.get_rect(center=(x, y))
        self.vel_x = speed 
        self.vision_range = 200  # For Fortuna
        self.immune_to_stink = immune_to_stink
        self.cloud_timer = random.randint(180, 540) if immune_to_stink else 0  # Only for Uncle Jessie (3-9 sec at 60 FPS)

    def update(self, walls, stink_clouds):
        self.rect.x += self.vel_x
        # Simple patrol: reverse on wall hit
        for wall in self.gd.walls:
            if self.rect.colliderect(wall):
                self.vel_x *= -1

        # Avoid stink clouds (unless immune)
        if not self.immune_to_stink:
            for cloud in self.gd.stink_clouds:
                if self.rect.colliderect(cloud.rect):
                    self.vel_x *= -1  # Turn around

        # If Uncle Jessie (has cloud_timer), generate clouds randomly
        if self.cloud_timer > 0:
            self.cloud_timer -= 1
            if self.cloud_timer <= 0:
                stink_clouds.append(StinkCloud(self.rect.centerx, self.rect.bottom))
                self.cloud_timer = random.randint(180, 540)  # Reset to 3-9 sec

    def can_see(self, target_rect):
        # Simple line-of-sight: check if in front and no obstacles (expand later)
        if abs(self.rect.centerx - target_rect.centerx) < self.vision_range:
            return True  # Assuming clear view for demo
        return False

