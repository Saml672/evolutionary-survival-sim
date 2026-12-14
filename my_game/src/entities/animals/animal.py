import pygame
from src.animation.animation_system import Animation_System
class Animal:
    def __init__(self, x, y, assets, size=50,speed=1,
                 health=100,max_health=100, 
                 hunger=100,max_hunger=100):
        self.location = pygame.Vector2(x,y)
        self.speed = speed
        self.health = health
        self.max_health = max_health
        self.hunger = hunger
        self.max_hunger = max_hunger 
        self.animation_system = Animation_System(assets)
        self.size = size

    def search_for_food():
        pass

    def wandering():
        pass
"""
Everything every animal needs to do:
eat,drink water, movement, reproduce, baby/adult form, aging, energy(resting after actions),
    senses, death, social interaction (how they work with others of their species),
    needs evaluation (Determines which needs require attention)
have timers for their actions,
MAYBE ADD: (temperature, pass genes, )
"""
