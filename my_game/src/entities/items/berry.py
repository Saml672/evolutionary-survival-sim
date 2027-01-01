# from src.entities.objects.berry_bush import BerryBush
import pygame
class Berry:
    def __init__(self,x,y,size,assets):
        self.location = (x,y)
        self.size = size
        self.image = pygame.transform.scale(assets.berry, (size, size))
        self.saturation = 4
        self.edible = True
        self.radius = 50
        
