import cv2
import numpy as np
import pygame
import random
import math

class OpenCVStinkCloud:
    def __init__(self, x, y, size=100):
        self.x = x
        self.y = y
        self.size = size
        self.age = 0
        self.max_age = random.randint(300, 600)  # 5-10 sec
        self.particles = []
        for _ in range(50):
            self.particles.append({
                'x': random.uniform(-size//2, size//2),
                'y': random.uniform(-size//2, size//2),
                'vx': random.uniform(-0.5, 0.5),
                'vy': random.uniform(-0.3, 0.3),
                'life': random.uniform(0.5, 1.0),
                'size': random.uniform(2, 8)
            })
        self.noise_offset_x = random.uniform(0, 1000)
        self.noise_offset_y = random.uniform(0, 1000)
        self.drift_x = random.uniform(-1, 1)
        self.drift_y = random.uniform(-0.5, 0.5)
        self.dispersion_factor = 0
        self.frames = [self.generate_cloud_surface(i / 20) for i in range(20)]
        self.frame_idx = 0

    def generate_cloud_surface(self, t):
        cloud_size = 128
        cloud = np.zeros((cloud_size, cloud_size, 4), dtype=np.uint8)
        x = np.linspace(0, 10, cloud_size)
        y = np.linspace(0, 10, cloud_size)
        X, Y = np.meshgrid(x, y)
        noise1 = np.sin(X * 2 + self.noise_offset_x + t) * np.cos(Y * 2 + self.noise_offset_y + t)
        noise2 = np.sin(X * 4 + self.noise_offset_x * 1.5 + t) * np.cos(Y * 4 + self.noise_offset_y * 1.5 + t) * 0.5
        noise3 = np.sin(X * 8 + self.noise_offset_x * 2 + t) * np.cos(Y * 8 + self.noise_offset_y * 2 + t) * 0.25
        noise = noise1 + noise2 + noise3
        center_x, center_y = cloud_size // 2, cloud_size // 2
        Yc, Xc = np.ogrid[:cloud_size, :cloud_size]
        dist_from_center = np.sqrt((Xc - center_x)**2 + (Yc - center_y)**2)
        falloff = np.exp(-dist_from_center / (cloud_size * (0.3 + self.dispersion_factor)))
        density = np.clip((noise + 1) * falloff * 1.5, 0, 1)
        particle_surface = np.zeros((cloud_size, cloud_size), dtype=np.float32)
        for p in self.particles:
            if p['life'] > 0:
                px = int((p['x'] + cloud_size//2) % cloud_size)
                py = int((p['y'] + cloud_size//2) % cloud_size)
                psize = int(p['size'] * p['life'])
                if 0 <= px < cloud_size and 0 <= py < cloud_size:
                    cv2.circle(particle_surface, (px, py), psize, 1.0, -1)
        density = np.maximum(density, particle_surface)
        cloud[:,:,0] = (density * 139).astype(np.uint8)
        cloud[:,:,1] = (density * 69).astype(np.uint8)
        cloud[:,:,2] = (density * 19).astype(np.uint8)
        cloud[:,:,3] = (density * 255).astype(np.uint8)
        cloud_rgb = cloud[:,:,:3]
        cloud_alpha = cloud[:,:,3]  # Use 2D slice for alpha
        cloud_rgb = cv2.bilateralFilter(cloud_rgb, 9, 75, 75)
        cloud_alpha = cv2.GaussianBlur(cloud_alpha, (0, 0), 3)  # Blur 2D array
        cloud[:,:,:3] = cloud_rgb
        cloud[:,:,3] = cloud_alpha  # Assign back as 2D
        return cloud

    def update(self):
        self.age += 1
        self.frame_idx = (self.frame_idx + 1) % 20
        for p in self.particles:
            p['x'] += p['vx'] * (1 + self.dispersion_factor)
            p['y'] += p['vy'] * (1 + self.dispersion_factor)
            p['vx'] *= 0.98
            p['vy'] *= 0.98
            p['vy'] += 0.05
            p['life'] -= 0.01
            p['size'] *= 0.995
        self.noise_offset_x += 0.05
        self.noise_offset_y += 0.03
        self.x += self.drift_x
        self.y += self.drift_y
        self.dispersion_factor *= 0.9
        return self.age < self.max_age

    def disperse(self):
        self.dispersion_factor = min(self.dispersion_factor + 0.5, 2.0)

    def draw(self, screen, camera_x):
        if self.age < self.max_age:
            cloud_array = self.frames[self.frame_idx]
            cloud_array = cv2.cvtColor(cloud_array, cv2.COLOR_BGRA2RGBA)
            surface = pygame.surfarray.make_surface(cloud_array.swapaxes(0, 1))
            screen.blit(surface, (self.x - camera_x - 64, self.y - 64))
