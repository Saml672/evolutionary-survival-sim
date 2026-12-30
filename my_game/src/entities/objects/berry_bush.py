import pygame
import random
from src.entities.items.berry import Berry
class BerryBush:
    def __init__(self, x, y, size, assets):
        self.location = (x,y)
        self.size = size
        self.ripe = assets.berry_bush_ripe
        self.unripe = assets.berry_bush_unripe
        # self.berry_asset = assets
        self.fruit_ready = True
        self.berry_quantity = random.randint(1,3)
        self.image = pygame.transform.scale(self.fruit_state, (size, size))
        self.radius = 50

    # Allows Bush to be harvested for its berries
    def harvest_bush(self,world,assets):
        if self.fruit_ready == True:
            if (self.berry_quantity == 1):
                world.spawn_objects(Berry,self.location[0],self.location[1],15,assets)
            elif (self.berry_quantity == 2):
                world.spawn_objects(Berry,self.location[0],self.location[1],15,assets)
                world.spawn_objects(Berry,self.location[0] - 10,self.location[1] + 10,15,assets)
            elif (self.berry_quantity == 3):
                world.spawn_objects(Berry,self.location[0],self.location[1],15,assets)
                world.spawn_objects(Berry,self.location[0] - 10,self.location[1] + 10,15,assets)
                world.spawn_objects(Berry,self.location[0] + 10,self.location[1] + 20,15,assets)


            self.fruit_ready = False
            self.image = pygame.transform.scale(self.fruit_state, (self.size, self.size))

    # Controls the image we display for berry bush (if berries present or not display the correct image!)
    @property
    def fruit_state(self):
        if (self.fruit_ready):
            self.image = self.ripe
            return self.image
        else:
            self.image = self.unripe
            return self.image

    


