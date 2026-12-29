import pygame
from WallClass import *

class Levels:
    def __init__(self, level_layout, walls):
        self.level_layout = level_layout
        self.walls = walls

    def draw_level(self, screen):
        x = 0
        y = 0
        for row in self.level_layout:
            for column in row:
                if column == "W":
                    wall = Wall(90, 90, self.walls)
                    wall.rect.topleft = (x, y)
                    pygame.draw.rect(screen, (255, 255, 255), wall.rect)
                #can make other objects in the level by adding more elif statements here
                x += 90
            x = 0
            y += 90