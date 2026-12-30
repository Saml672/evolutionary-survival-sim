
import pygame
class Movement:
    def __init__(self,location, speed):
        self.location = location

    # allows easy movement by vectors (saves us from writing 4 different movement methods)
    def vector_movement(self, x, y, speed):
        pos = pygame.Vector2(x,y)
        if pos.length_squared() > 0:
            pos.normalize_ip()

        self.location += pos * speed

    # the proposed movement that hasnt happened yet (useful for preventing animal from crossing somewhere)
    def proposed_vector_movement(self, x, y, speed):
        pos = pygame.Vector2(x,y)
        if pos.length_squared() > 0:
            pos.normalize_ip()

            
        proposed_pos = self.location + pos * speed
        return proposed_pos