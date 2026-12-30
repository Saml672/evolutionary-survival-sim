import pygame

class Apple:
    def __init__(self,x,y,size,assets):
        self.location = (x,y)
        self.size = 20
        self.image = pygame.transform.scale(assets.apple, (size, size))
        self.saturation = 15
        self.edible = True
        self.radius = 50
