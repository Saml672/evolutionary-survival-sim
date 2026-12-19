
import pygame
class Movement:
    def __init__(self,location, speed):
        self.location = location
        self.speed = speed

    # allows easy movement by vectors (saves us from writing 4 different movement methods)
    def vector_movement(self, x, y):
        pos = pygame.Vector2(x,y)
        self.location += pos * self.speed

    # the proposed movement that hasnt happened yet (useful for preventing animal from crossing somewhere)
    def proposed_vector_movement(self, x, y):
        pos = pygame.Vector2(x,y)
        proposed_pos = self.location + pos * self.speed
        return proposed_pos