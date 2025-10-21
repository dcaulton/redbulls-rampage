import pygame

# NPC class (base for Fortuna and students)
class NPC(pygame.sprite.Sprite):
    def __init__(self, x, y, color, speed=2):
        super().__init__()
        self.image = pygame.Surface((40, 40))
        self.image.fill(color)
        self.rect = self.image.get_rect(center=(x, y))
        self.vel_x = speed
        self.vision_range = 200  # For Fortuna

    def update(self, walls, stink_clouds):
        self.rect.x += self.vel_x
        # Simple patrol: reverse on wall hit
        for wall in walls:
            if self.rect.colliderect(wall):
                self.vel_x *= -1
        
        # Avoid stink clouds
        for cloud in stink_clouds:
            if self.rect.colliderect(cloud.rect):
                self.vel_x *= -1  # Turn around

    def can_see(self, target_rect):
        # Simple line-of-sight: check if in front and no obstacles (expand later)
        if abs(self.rect.centerx - target_rect.centerx) < self.vision_range:
            return True  # Assuming clear view for demo
        return False
