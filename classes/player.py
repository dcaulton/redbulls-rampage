import pygame
import random

from .stinkcloud import StinkCloud


# Player class with parkour
class Player(pygame.sprite.Sprite):
    def __init__(self, gd):
        super().__init__()
        self.gd = gd
        self.image = pygame.Surface((50, 50))
        self.image.fill((255, 165, 0))  # Orange for Roger
        self.rect = self.image.get_rect(center=(100, self.gd.SCREEN_HEIGHT // 2))
        self.vel_x = 0
        self.vel_y = 0
        self.on_ground = True
        self.on_wall = False
        self.jump_power = -15
        self.wall_jump_power = (-10, -12)  # X and Y for wall jump
        self.inventory = []  # e.g., ['pot', 'coffee']
        self.cropdust_cooldown = 0
        self.cropdust_timer = 0

    def update(self, walls, students, fortuna, stink_clouds):
        keys = pygame.key.get_pressed()
        self.vel_x = 0
        if keys[pygame.K_LEFT]:
            self.vel_x = -7  # Faster for parkour
        if keys[pygame.K_RIGHT]:
            self.vel_x = 7
        if keys[pygame.K_SPACE]:
            if self.on_ground:
                self.vel_y = self.jump_power
                self.on_ground = False
            elif self.on_wall:
                self.vel_x, self.vel_y = self.wall_jump_power if self.vel_x > 0 else (10, -12)  # Directional wall jump
                self.on_wall = False
        
        self.vel_y += 1  # Gravity
        self.rect.x += self.vel_x
        self.handle_collisions(walls, students, fortuna, stink_clouds)
        self.rect.y += self.vel_y
        self.handle_collisions(walls, students, fortuna, stink_clouds)  # Check again for Y

        # Cropdust (fart cloud) on key press 'C', with cooldown
        self.cropdust_cooldown = max(0, self.cropdust_cooldown - 1)
        if keys[pygame.K_c] and self.cropdust_cooldown == 0:
            stink_clouds.append(StinkCloud(self.rect.centerx, self.rect.bottom))
            self.cropdust_cooldown = 300  # 5 seconds at 60 FPS

    def handle_collisions(self, walls, students, fortuna, stink_clouds):
        self.on_ground = False
        self.on_wall = False
        for wall in walls:
            if self.rect.colliderect(wall):
                if abs(self.rect.left - wall.right) < 10 or abs(self.rect.right - wall.left) < 10:
                    self.on_wall = True
                    self.vel_x = 0
                elif self.vel_y > 0:
                    self.rect.bottom = wall.top
                    self.vel_y = 0
                    self.on_ground = True
                elif self.vel_y < 0:
                    self.rect.top = wall.bottom
                    self.vel_y = 0
        
        # Hide in student bookbags (press 'H' near student)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_h] and self.inventory:
            for student in students:
                if self.rect.colliderect(student.rect.inflate(20, 20)):  # Proximity
                    if not fortuna.can_see(self.rect):  # Check if Fortuna sees
                        hidden_item = self.inventory.pop()
                        print(f"Hid {hidden_item} in bookbag!")
                    else:
                        print("Fortuna sees you! Can't hide.")

        # Detection by Fortuna
        if fortuna.rect.colliderect(self.rect.inflate(100, 100)) and self.inventory and fortuna.can_see(self.rect):
            print("Caught with contraband! Detention!")  # Game over logic
