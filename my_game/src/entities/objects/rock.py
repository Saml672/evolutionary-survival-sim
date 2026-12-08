import pygame
import random
class Rock:
    def __init__(self,x,y,size,assets):
        self.location = (x,y)
        self.size = size
        self.image = pygame.transform.scale(assets.rock_img, (size, size))
        self.stone = random.randint(1,3)
        self.radius = 50
