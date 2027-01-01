# implement venison and deer drops. make wolfs or other predators eat it 
import pygame
class Venison:
    def __init__(self,x,y,size,assets):
        self.location = (x,y)
        self.size = 30
        self.image = pygame.transform.scale(assets.venison, (size, size))
        self.saturation = 70
        self.edible = True
        self.radius = 50
        
