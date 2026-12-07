
import pygame
class Movement:
    def __init__(self,location, speed):
        self.location = location
        self.speed = speed

    def vector_movement(self, x, y):
        pos = pygame.Vector2(x,y)
        self.location += pos * self.speed

    def proposed_vector_movement(self, x, y):
        pos = pygame.Vector2(x,y)
        proposed_pos = self.location + pos * self.speed
        return proposed_pos