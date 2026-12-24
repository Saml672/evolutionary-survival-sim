from abc import ABC, abstractmethod
import pygame
import random
from src.animation.animation_system import Animation_System
from src.core.timer import Timer
from enum import Enum
from src.entities.entity_systems.movement import Movement

class Behavior(Enum):
    IDLE = 1
    WANDER = 2
    HUNGRY = 3
    WALKING = 4
    IDLE_FEAR = 5
    FEAR = 6

class Animal(ABC):
    def __init__(self, x, y, assets, size=50,speed=1,
                 health=100,max_health=100, 
                 hunger=100,max_hunger=100, is_predator = False):
        self.location = pygame.Vector2(x,y)
        self.speed = speed
        self.health = health
        self.max_health = max_health
        self.hunger = hunger
        self.max_hunger = max_hunger 
        self.animation_system = Animation_System(assets)
        self.size = size
        self.movement = Movement(self.location,self.speed)
        self.random_direction = random.randint(1,4)
        self.wander_timer = Timer(5000)
        self.hunger_timer = Timer(10000)
        self.state_timer = Timer(4000)
        self.consumption_timer = Timer(1000)
        self.behavior = Behavior.IDLE
        self.eating_radius = (50)**2 # this is for the eating radius
        self.radius = (100)**2 # this is for typical detection
        self.search_radius = 200**2 # broader search radius for farther detection
        self.is_moving_toward = False
        self.is_predator = False
        if is_predator:
            self.is_predator = True
        if is_predator == False:
            self.flee_timer = Timer(2000)

    # Abstract requirment that each animal requires a species_behavior brain to function
    @abstractmethod
    def species_behavior(self, world, assets,screen):
        self.species_behavior(world,assets,screen)

    #Abstract requirement that each animal requries the ability to evaluate their own behavior
    @abstractmethod
    def evaluate_behavior(self):
        pass

    # controls how hunger is lost for each animal!
    def hunger_state(self):
        # print("Hunger triggering")
        self.hunger_timer.current_time = pygame.time.get_ticks()
        if self.hunger_timer.current_time - self.hunger_timer.start_timer >= self.hunger_timer.timer_duration:
            self.hunger -= 2
            self.hunger_timer.start_timer = pygame.time.get_ticks()
            if self.hunger <= 0:
                self.hunger = 0
                self.health -= 2
                print("hunger loss happening!")

    # Abstract requirment for each animal to have the ability to search for food
    @abstractmethod
    def search_for_food():
        pass



    # basic wandering method (randomly go left,right,up, or down)
    def wandering(self,world):
        self.wander_timer.current_time = pygame.time.get_ticks()
        if self.random_direction == 1:
            # UP
            proposed_pos = self.movement.proposed_vector_movement(0,-1)
            if world.is_on_land(proposed_pos.x,proposed_pos.y):
                self.movement.vector_movement(0,-1)
        elif self.random_direction == 2:
            # DOWN
            proposed_pos = self.movement.proposed_vector_movement(0,1)
            if world.is_on_land(proposed_pos.x,proposed_pos.y):
                self.movement.vector_movement(0,1)
        elif self.random_direction == 3:
            # LEFT
            proposed_pos = self.movement.proposed_vector_movement(-1,0)
            if world.is_on_land(proposed_pos.x,proposed_pos.y):
                self.movement.vector_movement(-1,0)
        elif self.random_direction == 4:
            # RIGHT
            proposed_pos = self.movement.proposed_vector_movement(1,0)
            if world.is_on_land(proposed_pos.x,proposed_pos.y):
                self.movement.vector_movement(1,0)

        if self.wander_timer.current_time - self.wander_timer.start_timer >= self.wander_timer.timer_duration:
            self.wander_timer.start_timer = pygame.time.get_ticks()
            self.random_direction = random.randint(1,4)

    # allows targetted movement to a certain rule!
    def move_toward(self, world, target):
                # print("Move toward triggering!")
                # then we use movement based off offset difference to get to berry
                target_offset_X = target.location[0] - self.location[0]
                target_offset_Y = target.location[1] - self.location[1]
                self.is_moving_toward = True
                # print(f"Is_moving_toward: {self.is_moving_toward}")
                if target_offset_X > 5:
                    # RIGHT
                    proposed_pos = self.movement.proposed_vector_movement(1,0)
                    if world.is_on_land(proposed_pos.x,proposed_pos.y):
                        self.movement.vector_movement(1,0)
                if target_offset_X < -5:
                    # LEFT
                    proposed_pos = self.movement.proposed_vector_movement(-1,0)
                    if world.is_on_land(proposed_pos.x,proposed_pos.y):
                        self.movement.vector_movement(-1,0)
                if target_offset_Y > 5:
                    # DOWN
                    proposed_pos = self.movement.proposed_vector_movement(0,1)
                    if world.is_on_land(proposed_pos.x,proposed_pos.y):
                        self.movement.vector_movement(0,1)
                if target_offset_Y < -5:
                    # UP
                    proposed_pos = self.movement.proposed_vector_movement(0,-1)
                    if world.is_on_land(proposed_pos.x,proposed_pos.y):
                        self.movement.vector_movement(0,-1)

    def move_away(self,world,target):
        target_offset_X = target.location[0] - self.location[0]
        target_offset_Y = target.location[1] - self.location[1]
        self.is_moving_toward = True
        # maybe change to 0. 1 might cause glitches
        if target_offset_X > 1:
            proposed_pos = self.movement.proposed_vector_movement(-1,0)
            if world.is_on_land(proposed_pos.x,proposed_pos.y):
                self.movement.vector_movement(-1,0)
        if target_offset_X < -1:
            proposed_pos = self.movement.proposed_vector_movement(1,0)
            if world.is_on_land(proposed_pos.x,proposed_pos.y):
                self.movement.vector_movement(1,0)
        if target_offset_Y > 1:
            proposed_pos = self.movement.proposed_vector_movement(0,-1)
            if world.is_on_land(proposed_pos.x,proposed_pos.y):
                self.movement.vector_movement(0,-1)
        if target_offset_Y < 1:
            proposed_pos = self.movement.proposed_vector_movement(0,1)
            if world.is_on_land(proposed_pos.x,proposed_pos.y):
                self.movement.vector_movement(0,1)

        
"""
Everything every animal needs to do:
eat,drink water, movement, reproduce, baby/adult form, aging, energy(resting after actions),
    senses, death, social interaction (how they work with others of their species),
    needs evaluation (Determines which needs require attention)
have timers for their actions,
MAYBE ADD: (temperature, pass genes, )
"""
