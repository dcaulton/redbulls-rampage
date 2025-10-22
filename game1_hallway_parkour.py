import pygame
import sys
from classes.dotdict import dotdict
from classes.player import Player
from classes.stinkcloud import StinkCloud
from classes.npc import NPC

pygame.init()
gd = dotdict()
gd.SCREEN_WIDTH, gd.SCREEN_HEIGHT = 800, 600
gd.screen = pygame.display.set_mode((gd.SCREEN_WIDTH, gd.SCREEN_HEIGHT))
gd.clock = pygame.time.Clock()
gd.FPS = 60


def do_init(gd):
    ## main loop setup
    gd.running = True
    gd.player = Player(gd)
    gd.walls = [pygame.Rect(0, gd.SCREEN_HEIGHT - 50, gd.SCREEN_WIDTH, 50),  # Ground
             pygame.Rect(200, 300, 50, 200),  # Wall for parkour
             pygame.Rect(500, 200, 50, 300)]  
    gd.students = pygame.sprite.Group()
    gd.students.add(NPC(gd, 300, gd.SCREEN_HEIGHT - 70, (0, 0, 255)))  # Blue student
    gd.fortuna = NPC(gd, 600, gd.SCREEN_HEIGHT - 70, (255, 0, 0), speed=3)  # Red Fortuna
    gd.uncle_jessie = NPC(gd, 400, gd.SCREEN_HEIGHT - 70, (128, 0, 128), speed=1, immune_to_stink=True)  # Purple Uncle Jessie, slow, immune
    gd.stink_clouds = []  # List of active clouds


def do_update(gd):
    gd.player.update(gd.walls, gd.students, gd.fortuna, gd.stink_clouds)
    gd.fortuna.update(gd.walls, gd.stink_clouds)
    gd.uncle_jessie.update(gd.walls, gd.stink_clouds)
    gd.students.update(gd.walls, gd.stink_clouds)
    gd.stink_clouds = [cloud for cloud in gd.stink_clouds if cloud.update()]  # Remove dissipated

def do_render(gd):
    gd.screen.blit(gd.player.image, gd.player.rect)
    for wall in gd.walls:
        pygame.draw.rect(gd.screen, (0, 255, 0), wall)
    gd.screen.blit(gd.fortuna.image, gd.fortuna.rect)
    gd.screen.blit(gd.uncle_jessie.image, gd.uncle_jessie.rect)
    gd.students.draw(gd.screen)
    for cloud in gd.stink_clouds:
        cloud.draw(gd.screen)

# Main game loop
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
