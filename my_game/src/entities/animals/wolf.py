from src.entities.animals.animal import Animal
from src.entities.animals.animal import Behavior
import random
import pygame
class Wolf(Animal):
    def __init__(self,x,y,world,assets):
        super().__init__(x,y,assets.wolf, is_predator = True)
        self.animations = {
            # add animations in here
            "walking" : self.animation_system.spritesheet_extraction(0,0,32,32,6),
            "idle" : self.animation_system.spritesheet_extraction(0,32,32,32,4),
            "death": self.animation_system.spritesheet_extraction(0,64,32,32,6)
        }
        self.image_frame = self.animations["idle"][0]
        self.image = pygame.transform.scale(self.image_frame, (self.size, self.size))
        self.is_on_land = world.is_on_land(self.location[0],self.location[1])
        self.is_predator = True

    # Wolfs brain to control Hunger and other states
    def species_behavior(self,world,assets,screen):
        self.hunger_state()

    # method to decide behavior conditions for wolf 
    def evaluate_behavior(self):
        self.state_timer.current_time = pygame.time.get_ticks()
        if self.state_timer.current_time - self.state_timer.start_timer >= self.state_timer.timer_duration:
            random_fear = random.randint(1,3)
            if self.hunger <= 80:
                self.behavior = Behavior.HUNGRY
            elif random_fear == 1:
                self.behavior = Behavior.WANDER
            elif random_fear == 2 or random_fear == 3:
                self.behavior = Behavior.IDLE



            self.state_timer.start_timer = pygame.time.get_ticks()

        
    # wolfs search for food method and behavior
    def search_for_food():
        pass

    