import pygame
from src.entities.entity_systems.movement import Movement
from enum import Enum
import random
# from src.animation.animation_system import Animation_System
import src.entities.entity_systems.consumption as consumption
from src.entities.animals.animal import Animal
from src.core.timer import Timer
# from src.entities.items.berry import Berry
"""
What should the deer do in this simulation?

Walk around searching for berry bushes or other food.
Have certain traits (hunger, health, speed, etc)
Find another deer to reproduce with (timer to when they can)
Avoid predators (humans, and other predators)

for movement:

deer needs to decide where to move. it if wants up,down,left,right.
Why does it move?: maybe it wanders around randomly first
if its hunger gets to 80% or below it starts searching for berry bushes in a radius. 
once it detects a bush. it picks it. (if multiple it just picks the closest)
eats it (wanders around again)
"""
class Behavior(Enum):
    IDLE = 1
    WANDER = 2
    HUNGRY = 3


class Deer(Animal):
    def __init__(self, x,y, world,assets):
        super().__init__(x,y, assets.deer,
                         hunger=60)
        self.animations = {
            "walking" : self.animation_system.spritesheet_extraction(0,0,32,32,4),
            "idle" : self.animation_system.spritesheet_extraction(0,32,32,32,3),
            "death" : self.animation_system.spritesheet_extraction(0,64,32,32,6),
            "idle_panic": self.animation_system.spritesheet_extraction(0,96,32,32,3),
            "panic_run": self.animation_system.spritesheet_extraction(0,128,32,32,4),
            "eating" : self.animation_system.spritesheet_extraction(0,160,32,32,6)
        }
        self.image_frame = self.animations["idle"][0]
        self.image = pygame.transform.scale(self.image_frame, (self.size, self.size))
        # test timer class on this
        self.hunger_timer = Timer(10000)
        self.state_timer = Timer(2000)
        self.wander_timer = Timer(5000)

        self.behavior = Behavior.IDLE
        self.comsumption_timer = Timer(1000)
        self.movement = Movement(self.location,self.speed)
        self.random_direction = random.randint(1,4)
        self.is_on_land = world.is_on_land(self.location[0],self.location[1])
        # print(f"Detection for land?: {self.is_on_land}")
        # print(f"hunger: {self.hunger}")
        # print(f"health: {self.health}")
        # print(f"max_health: {self.max_health}")
        # print(f"max_hunger: {self.max_hunger}")




    def update(self,world,assets,food):
        self.hunger_state()
        self.evaluate_behavior()
        # deer_tempX = self.location[0] - world.camera.x
        # deer_tempY = self.location[1] - world.camera.y
        # deer_temp_tuple = (deer_tempX + self.image.get_width() / 2,
        # deer_tempY + self.image.get_height() / 2)
        # pygame.draw.circle(screen,(0,0,0), deer_temp_tuple,50,2)

        
        # print(f"State: {self.behavior}")
        # print(f"Hunger: {self.hunger}")
        if self.behavior == Behavior.HUNGRY:
            self.search_for_food(world,assets,food)
        elif self.behavior == Behavior.WANDER:
            self.wandering(world)
            self.image_frame = self.animation_system.play_animation("walking",self.animations, 300)
            self.image = pygame.transform.scale(self.image_frame, (self.size, self.size))          
        elif self.behavior == Behavior.IDLE:
            #play idle animaton
            self.image_frame = self.animation_system.play_animation("idle",self.animations, 2000)
            self.image = pygame.transform.scale(self.image_frame, (self.size, self.size))


        
            


    # old method for hunger state (delete after)
    # def hunger_state(self):
    #     current_time = pygame.time.get_ticks()
    #     if current_time - self.hunger_start_time >= self.hunger_duration:
    #         self.hunger -= 2
    #         self.hunger_start_time = pygame.time.get_ticks()
    #         if self.hunger <= 0:
    #             self.hunger = 0
    #             self.health -= 2

    def hunger_state(self):

        if self.hunger_timer.current_time - self.hunger_timer.start_timer >= self.hunger_timer.timer_duration:
            self.hunger -= 2
            self.hunger_timer.start_timer = pygame.time.get_ticks()
            if self.hunger <= 0:
                self.hunger = 0
                self.health -= 2

    def evaluate_behavior(self):
        # look into this (glitches and we need to fix priority)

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

        


    # Deer moves toward it
    def search_for_food(self, world,assets,food):
        radius = (50)**2
        picked_bush = None
        picked_berry = None

        closest_distance = float("inf")
        food_list = world.object_search(food)
        # print(food_list)
        # print(f"Num of foodlist: {len(food_list)}")
        for i in range(len(food_list)):
            distance = (food_list[i].location[0] - self.location[0])**2 + (food_list[i].location[1] - self.location[1])**2

            if (distance < closest_distance):
                closest_distance = distance
                picked_berry = food_list[i]
                # print("Selected Berry")


        if (picked_berry != None):
            self.comsumption_timer.current_time = pygame.time.get_ticks()
            if (self.comsumption_timer.current_time - self.comsumption_timer.start_timer >= self.comsumption_timer.timer_duration) and closest_distance < radius:
                consumption.consume(picked_berry,self)
                # print("Consumed Berry!")
                world.objects.remove(picked_berry)
                picked_berry = None
                self.comsumption_timer.start_timer = pygame.time.get_ticks()
            elif (self.comsumption_timer.current_time - self.comsumption_timer.start_timer >= self.comsumption_timer.timer_duration) and closest_distance > radius:
                # we need to grab the deers position
                # then grab the picked berries position
                # deer: (300,300) - (350,300) = (-50, 0)
                # then we use movement based off offset difference to get to berry
                picked_berry_offset_X = picked_berry.location[0] - self.location[0]
                picked_berry_offset_Y = picked_berry.location[1] - self.location[1]
                
                if picked_berry_offset_X > 5:
                    # RIGHT
                    proposed_pos = self.movement.proposed_vector_movement(1,0)
                    if world.is_on_land(proposed_pos.x,proposed_pos.y):
                        self.movement.vector_movement(1,0)
                if picked_berry_offset_X < -5:
                    # LEFT
                    proposed_pos = self.movement.proposed_vector_movement(-1,0)
                    if world.is_on_land(proposed_pos.x,proposed_pos.y):
                        self.movement.vector_movement(-1,0)
                if picked_berry_offset_Y > 5:
                    # DOWN
                    proposed_pos = self.movement.proposed_vector_movement(0,1)
                    if world.is_on_land(proposed_pos.x,proposed_pos.y):
                        self.movement.vector_movement(0,1)
                if picked_berry_offset_Y < -5:
                    # UP
                    proposed_pos = self.movement.proposed_vector_movement(0,-1)
                    if world.is_on_land(proposed_pos.x,proposed_pos.y):
                        self.movement.vector_movement(0,-1)
                # I have to add a consume condition here



        if (len(food_list) == 0):
                
            closest_distance = float("inf")
            for i in range(len(world.berry_bushs)):
                # print("Searching Bush!")
                distance = (world.berry_bushs[i].location[0] - self.location[0])**2 + (world.berry_bushs[i].location[1] - self.location[1])**2
                if (distance < radius and world.berry_bushs[i].fruit_ready):
                    if (distance < closest_distance):
                        closest_distance = distance
                        picked_bush = world.berry_bushs[i]

            if picked_bush != None:
                picked_bush.harvest_bush(world,assets)
            elif picked_bush == None:
                self.behavior = Behavior.WANDER






        

            


        
                    



            

        
    

    
