from src.entities.animals.animal import Animal
import pygame
class Wolf(Animal):
    def __init__(self,x,y,world,assets):
        super().__init__(x,y,assets.wolf)
        self.animations = {
            # add animations in here
            "walking" : self.animation_system.spritesheet_extraction(0,0,32,32,6),
            "idle" : self.animation_system.spritesheet_extraction(32,0,32,32,4),
            "death": self.animation_system.spritesheet_extraction(64,0,32,32,6)
        }
        self.image_frame = self.animations["idle"][0]
        self.image = pygame.transform.scale(self.image_frame, (self.size, self.size))