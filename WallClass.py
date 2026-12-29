import pygame

class Wall:
    def __init__(self, width, height, walls):
        walls.append(self)
        self.rect = pygame.Rect(0, 0, width, height)
