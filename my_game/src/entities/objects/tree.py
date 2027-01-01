import pygame
import random
from src.core.timer import Timer
from src.entities.items.apple import Apple
class Tree:

    def __init__(self,x,y, size,assets):
        # self.x = x
        # self.y = y
        self.location = (x,y)
        self.size = size
        self.image = pygame.transform.scale(assets.tree_img, (size, size))
        self.wood = random.randint(3,12)
        self.radius = 50
        self.growth_timer = Timer(10000)
        self.assets = assets
        # self.texture = 
        # self.width = width
        # self.height = height

    def update(self,world):
        self.spawn_apple_from_tree(world)
    
    # we need a random radius where we pick a location around the tree
    # we need to know of the apple and then spawn it with the world
    # we need a timer that dynamically or for now has a set length to spawn the apples
    
    def spawn_apple_from_tree(self,world):
        spawn_radius_X = self.location[0] + random.randint(-self.radius, self.radius)
        spawn_radius_Y = self.location[1] + random.randint(-self.radius, self.radius)
        self.growth_timer.current_time = pygame.time.get_ticks()
        chance_of_failure = random.randint(1,4)
        if self.growth_timer.current_time - self.growth_timer.start_timer >= self.growth_timer.timer_duration:
            if chance_of_failure == 1:
                world.spawn_objects(Apple, spawn_radius_X, spawn_radius_Y, 20, self.assets)

            self.growth_timer.start_timer = pygame.time.get_ticks()



        



    

