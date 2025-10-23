import pygame
import sys
from classes.dotdict import dotdict
from classes.player import Player
from classes.opencv_stinkcloud import OpenCVStinkCloud
from classes.npc import NPC

pygame.init()
gd = dotdict()
gd.SCREEN_WIDTH, gd.SCREEN_HEIGHT = 800, 600
gd.screen = pygame.display.set_mode((gd.SCREEN_WIDTH, gd.SCREEN_HEIGHT))
gd.clock = pygame.time.Clock()
gd.FPS = 60


def do_init(gd):
    gd.running = True
    gd.stink_clouds = [OpenCVStinkCloud(50, 50, 50)]  # List of active clouds

def do_update(gd):
    gd.stink_clouds = [cloud for cloud in gd.stink_clouds if cloud.update()]  # Remove dissipated

def do_render(gd):
    for cloud in gd.stink_clouds:
        cloud.draw(gd.screen, 100)

do_init(gd)

while gd.running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            gd.running = False
    
    do_update(gd)
    
    gd.screen.fill((0, 0, 0))  # Black background
    do_render(gd)
    
    pygame.display.flip()
    gd.clock.tick(gd.FPS)

pygame.quit()
sys.exit()
