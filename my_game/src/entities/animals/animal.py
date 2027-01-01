from abc import ABC, abstractmethod
import pygame
import random
from src.animation.animation_system import Animation_System
from src.core.timer import Timer
from enum import Enum
from src.entities.entity_systems.movement import Movement
from src.effects.attack_effect import Attack_Effect
import src.entities.entity_systems.consumption as consumption
class Behavior(Enum):
    IDLE = 1
    WANDER = 2
    HUNGRY = 3
    WALKING = 4
    IDLE_FEAR = 5
    FEAR = 6

class Animal(ABC):
    def __init__(self, x, y, spritesheet,assets, size=50,speed=1,
                 health=100,max_health=100, 
                 hunger=100,max_hunger=100, is_predator = False, 
                 attack_strength=None, loot_table=[], attack_timer=1000):
        self.location = pygame.Vector2(x,y)
        self.speed = speed
        self.health = health
        self.max_health = max_health
        self.hunger = hunger
        self.max_hunger = max_hunger 
        self.assets = assets
        self.animation_system = Animation_System(spritesheet)
        self.size = size

        self.attack_effect = Attack_Effect
        self.movement = Movement(self.location,self.speed)
        self.random_direction = random.randint(1,4)
        self.wander_timer = Timer(5000)
        self.hunger_timer = Timer(10000)
        self.state_timer = Timer(4000)
        self.consumption_timer = Timer(1000)
        self.attack_timer = Timer(attack_timer)
        self.behavior = Behavior.IDLE
        self.eating_radius = (50)**2 # this is for the eating radius
        self.radius = (100)**2 # this is for typical detection
        self.search_radius = 200**2 # broader search radius for farther detection
        self.is_moving_toward = False
        self.is_predator = False
        self.picked_food_object = None
        self.is_dead = False
        self.attack_strength = attack_strength
        self.loot_table = loot_table

        if is_predator:
            self.is_predator = True
        if is_predator == False:
            self.flee_timer = Timer(2000)

    def general_rules(self,world):
        self.death()
        if self.is_dead == True:
            world.spawn_drops(self,self.loot_table)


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
    # BROKEN (need to make it not use self and need to extract distances for other checks)      
   
    def search_for_food(self,world,food):
        self.picked_food_object = None
        # print("SEARCHING FOR:", food)
        # print("DIET:", self.diet)
        # print("WORLD OBJECTS:", world.objects)
        # print("FOOD LIST:", self.food_list)
        # search for food cannot see closest_distance causing crash 
        self.closest_distance = float("inf")
        # this search is the issue. Deer arent an object their in an animal list
        self.food_list = world.object_search(food)
        for i in range(len(self.food_list)):
            self.distance = (self.food_list[i].location[0] - self.location[0])**2 + (self.food_list[i].location[1] - self.location[1])**2

            if (self.distance < self.closest_distance):
                self.closest_distance = self.distance
                self.picked_food_object = self.food_list[i]
                # print("Selected Berry")
        return self.picked_food_object


   
    def search_for_animal(self,world,animal):
        self.picked_food_object = None
        # print("SEARCHING FOR:", food)
        # print("DIET:", self.diet)
        # print("WORLD OBJECTS:", world.objects)
        # print("FOOD LIST:", self.food_list)
        # search for food cannot see closest_distance causing crash 
        self.closest_distance = float("inf")
        # this search is the issue. Deer arent an object their in an animal list
        self.food_list = world.animal_search(animal)
        for i in range(len(self.food_list)):
            self.distance = (self.food_list[i].location[0] - self.location[0])**2 + (self.food_list[i].location[1] - self.location[1])**2

            if (self.distance < self.closest_distance):
                self.closest_distance = self.distance
                self.picked_food_object = self.food_list[i]
                # print("Selected Berry")
        return self.picked_food_object

    # basic wandering method (randomly go left,right,up, or down)
    def wandering(self,world):
        self.wander_timer.current_time = pygame.time.get_ticks()
        if self.random_direction == 1:
            # UP
            proposed_pos = self.movement.proposed_vector_movement(0,-1,self.speed)
            if world.is_on_land(proposed_pos.x,proposed_pos.y):
                self.movement.vector_movement(0,-1,self.speed)
        elif self.random_direction == 2:
            # DOWN
            proposed_pos = self.movement.proposed_vector_movement(0,1,self.speed)
            if world.is_on_land(proposed_pos.x,proposed_pos.y):
                self.movement.vector_movement(0,1,self.speed)
        elif self.random_direction == 3:
            # LEFT
            proposed_pos = self.movement.proposed_vector_movement(-1,0,self.speed)
            if world.is_on_land(proposed_pos.x,proposed_pos.y):
                self.movement.vector_movement(-1,0,self.speed)
        elif self.random_direction == 4:
            # RIGHT
            proposed_pos = self.movement.proposed_vector_movement(1,0,self.speed)
            if world.is_on_land(proposed_pos.x,proposed_pos.y):
                self.movement.vector_movement(1,0,self.speed)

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
                    proposed_pos = self.movement.proposed_vector_movement(1,0,self.speed)
                    if world.is_on_land(proposed_pos.x,proposed_pos.y):
                        self.movement.vector_movement(1,0, self.speed)
                if target_offset_X < -5:
                    # LEFT
                    proposed_pos = self.movement.proposed_vector_movement(-1,0,self.speed)
                    if world.is_on_land(proposed_pos.x,proposed_pos.y):
                        self.movement.vector_movement(-1,0, self.speed)
                if target_offset_Y > 5:
                    # DOWN
                    proposed_pos = self.movement.proposed_vector_movement(0,1,self.speed)
                    if world.is_on_land(proposed_pos.x,proposed_pos.y):
                        self.movement.vector_movement(0,1, self.speed)
                if target_offset_Y < -5:
                    # UP
                    proposed_pos = self.movement.proposed_vector_movement(0,-1,self.speed)
                    if world.is_on_land(proposed_pos.x,proposed_pos.y):
                        self.movement.vector_movement(0,-1, self.speed)

    def move_away(self,world,target):
        target_offset_X = target.location[0] - self.location[0]
        target_offset_Y = target.location[1] - self.location[1]
        self.is_moving_toward = True
        # maybe change to 0. 1 might cause glitches
        if target_offset_X > 1:
            proposed_pos = self.movement.proposed_vector_movement(-1,0,self.speed)
            if world.is_on_land(proposed_pos.x,proposed_pos.y):
                self.movement.vector_movement(-1,0,self.speed)
        if target_offset_X < -1:
            proposed_pos = self.movement.proposed_vector_movement(1,0,self.speed)
            if world.is_on_land(proposed_pos.x,proposed_pos.y):
                self.movement.vector_movement(1,0,self.speed)
        if target_offset_Y > 1:
            proposed_pos = self.movement.proposed_vector_movement(0,-1,self.speed)
            if world.is_on_land(proposed_pos.x,proposed_pos.y):
                self.movement.vector_movement(0,-1,self.speed)
        if target_offset_Y < -1:
            proposed_pos = self.movement.proposed_vector_movement(0,1,self.speed)
            if world.is_on_land(proposed_pos.x,proposed_pos.y):
                self.movement.vector_movement(0,1,self.speed)
        print(type(self).__name__, "moving at speed:", self.speed)




    # decides whether to eat it or move toward it
    # WORK IN PROGRESS FIX THIS!
    def picked_food(self,world):
        # this then determines if we picked a berry. then the deer can eat it or ignore
        if (self.picked_food_object != None):
            self.consumption_timer.current_time = pygame.time.get_ticks()
            if (self.consumption_timer.current_time - self.consumption_timer.start_timer >= self.consumption_timer.timer_duration) and self.closest_distance <= self.eating_radius:
                consumption.consume(self.picked_food_object,self)
                self.is_moving_toward = False
                # print("Consumed Berry!")
                world.objects.remove(self.picked_food_object)
                self.picked_food_object = None
                self.consumption_timer.start_timer = pygame.time.get_ticks()
            # if consumption timer is done and your closest distance is farther then radius (then find the berrys offset and move toward it)
            elif (self.consumption_timer.current_time - self.consumption_timer.start_timer >= self.consumption_timer.timer_duration) and self.closest_distance > self.eating_radius:
                self.move_toward(world,self.picked_food_object)

    # WORK IN PROGRESS
    def food_searching_process(self, world, food):
        self.picked_food_object = self.search_for_food(world,food)
        self.picked_food(world)



        

    
    def death(self):
        if self.health <= 0:
            self.health = 0
            self.is_dead = True
            

    def attack(self,world, receiver, effect, assets):

        result = world.distance_between_two_objects(self, receiver)
        self.attack_timer.current_time = pygame.time.get_ticks()
        print(f"current attack timer: {self.attack_timer.current_time}")
        # print(f"result of our predator and pray distance check: {result}")
        # print(self.attack_timer.current_time - self.attack_timer.start_timer)
        if (result <= self.attack_range and self.attack_timer.current_time - self.attack_timer.start_timer >= self.attack_timer.timer_duration):
            # we need our timer
            # we need to add a attack function
            world.spawn_effect(effect, receiver.location[0], receiver.location[1],assets, receiver)
            receiver.health = receiver.health - self.attack_strength
            self.attack_timer.start_timer = pygame.time.get_ticks()
            # print(f"start attack timer: {self.attack_timer.start_timer}")
            # print("ATTACKED")
            # print(f"Targets Health now: {receiver.health}")
        

    
"""
Everything every animal needs to do:
eat,drink water, movement, reproduce, baby/adult form, aging, energy(resting after actions),
    senses, death, social interaction (how they work with others of their species),
    needs evaluation (Determines which needs require attention)
have timers for their actions,
MAYBE ADD: (temperature, pass genes, )
"""
