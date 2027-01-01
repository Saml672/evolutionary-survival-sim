import pygame
from src.entities.animals.animal import Behavior
import random
import src.entities.entity_systems.consumption as consumption
from src.entities.animals.animal import Animal
from src.entities.items.berry import Berry
from src.entities.items.apple import Apple
from src.entities.items.venison import Venison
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



class Deer(Animal):
    def __init__(self, x,y, world,assets):
        super().__init__(x,y, assets.deer,assets,
                         hunger=20, is_predator=False,
                         loot_table=Venison)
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
        self.is_on_land = world.is_on_land(self.location[0],self.location[1])
        self.picked_bush = None
        self.picked_berry = None
        self.food_list = None
        self.closest_distance = float("inf")
        self.distance = 0
        self.diet = [Berry,Apple]
        self.in_danger = False
        self.is_scared = False
        self.is_speed_boosted = False
        self.is_fleeing = False
        self.current_predator = None
        # print(f"Detection for land?: {self.is_on_land}")
        # print(f"hunger: {self.hunger}")
        # print(f"health: {self.health}")
        # print(f"max_health: {self.max_health}")
        # print(f"max_hunger: {self.max_hunger}")
        print(f"Starting speed: {self.speed}")


    # Controls Deers brain (handles hunger, behavior, predator detection calling etc)
    def species_behavior(self,world,assets,screen):
        # self.death()
        self.general_rules(world)
        self.predator_around(world)
        self.hunger_state()
        self.evaluate_behavior()

        deer_tempX = self.location[0] - world.camera.x
        deer_tempY = self.location[1] - world.camera.y
        deer_temp_tuple = (deer_tempX + self.image.get_width() / 2,
        deer_tempY + self.image.get_height() / 2)
        pygame.draw.circle(screen,(0,0,0), deer_temp_tuple,200,2)

        # print(f"in_danger?: {self.in_danger}")
        # print(f"State: {self.behavior}")
        # print(f"Hunger: {self.hunger}")
        if self.behavior == Behavior.FEAR:
            # print("Fear triggering!")
            self.flee_from_predator(world)
            self.image_frame = self.animation_system.play_animation("panic_run", self.animations, 300)
            self.image = pygame.transform.scale(self.image_frame, (self.size,self.size))
        elif self.behavior == Behavior.IDLE_FEAR:
            self.image_frame = self.animation_system.play_animation("idle_panic", self.animations, 300)
            self.image = pygame.transform.scale(self.image_frame, (self.size,self.size))

        elif self.behavior == Behavior.HUNGRY:
            self.food_searching_process(world,assets,self.diet)
            self.image_frame = self.animation_system.play_animation("walking",self.animations, 300)
            self.image = pygame.transform.scale(self.image_frame, (self.size, self.size))           
        # elif self.behavior == Behavior.WALKING:
        #     self.image_frame = self.animation_system.play_animation("walking",self.animations, 300)
        #     self.image = pygame.transform.scale(self.image_frame, (self.size, self.size))             
        elif self.behavior == Behavior.WANDER:
            self.wandering(world)
            self.image_frame = self.animation_system.play_animation("walking",self.animations, 300)
            self.image = pygame.transform.scale(self.image_frame, (self.size, self.size))          
        elif self.behavior == Behavior.IDLE:
            #play idle animaton
            self.image_frame = self.animation_system.play_animation("idle",self.animations, 2000)
            self.image = pygame.transform.scale(self.image_frame, (self.size, self.size))



        
    # detects enum state of deers brain and how the deer should react to certain things ->
    # such as hunger being below 80 or any other conditions deciding for the deer to WANDER
    def evaluate_behavior(self):
        if self.is_moving_toward == True:
            # print("Trying to play Idle Animation!")
            self.image_frame = self.animation_system.play_animation("walking",self.animations, 300)
            self.image = pygame.transform.scale(self.image_frame, (self.size, self.size))

        self.state_timer.current_time = pygame.time.get_ticks()
        if self.state_timer.current_time - self.state_timer.start_timer >= self.state_timer.timer_duration:
            # print("Other states are triggering!")
            
            random_fear = random.randint(1,3)
            if self.in_danger == True:
                self.behavior = Behavior.FEAR
            elif self.is_scared == True:
                self.behavior = Behavior.IDLE_FEAR

            elif self.hunger <= 80:
                self.behavior = Behavior.HUNGRY
            elif random_fear == 1:
                self.behavior = Behavior.WANDER
            elif random_fear == 2 or random_fear == 3:
                self.behavior = Behavior.IDLE



            self.state_timer.start_timer = pygame.time.get_ticks()

    # finds the closest berry (uses a search algorithm)
    # change name to search_for_food or something    
    def search_for_food(self,world,food):
        self.picked_berry = None

        # search for food cannot see closest_distance causing crash 
        self.closest_distance = float("inf")
        self.food_list = world.object_search(food[0],food[1])
        
        for i in range(len(self.food_list)):
            self.distance = (self.food_list[i].location[0] - self.location[0])**2 + (self.food_list[i].location[1] - self.location[1])**2

            if (self.distance < self.closest_distance):
                self.closest_distance = self.distance
                self.picked_berry = self.food_list[i]
                # print("Selected Berry")
        return self.picked_berry


        
    # decides whether to eat it or move toward it
    def picked_food(self,world):
        # this then determines if we picked a berry. then the deer can eat it or ignore
        if (self.picked_berry != None):
            self.consumption_timer.current_time = pygame.time.get_ticks()
            if (self.consumption_timer.current_time - self.consumption_timer.start_timer >= self.consumption_timer.timer_duration) and self.closest_distance <= self.eating_radius:
                consumption.consume(self.picked_berry,self)
                self.is_moving_toward = False
                # print("Consumed Berry!")
                world.objects.remove(self.picked_berry)
                self.picked_berry = None
                self.consumption_timer.start_timer = pygame.time.get_ticks()
            # if consumption timer is done and your closest distance is farther then radius (then find the berrys offset and move toward it)
            elif (self.consumption_timer.current_time - self.consumption_timer.start_timer >= self.consumption_timer.timer_duration) and self.closest_distance > self.eating_radius:
                self.move_toward(world,self.picked_berry)
                


    # looks for a bush when no berries are available 
    def search_for_flora(self,world,assets):
        self.picked_bush = None
        # if food_list is none. then go find a bush to harvest more berries from
        if (len(self.food_list) == 0):
                
            self.closest_distance = float("inf")
            for i in range(len(world.berry_bushs)):
                # print("Searching Bush!")
                self.distance = (world.berry_bushs[i].location[0] - self.location[0])**2 + (world.berry_bushs[i].location[1] - self.location[1])**2
                if (self.distance < self.search_radius and world.berry_bushs[i].fruit_ready):
                    if (self.distance < self.closest_distance):
                        self.closest_distance = self.distance
                        self.picked_bush = world.berry_bushs[i]

            if self.picked_bush != None:
                # print("Targetting berry bush")
                self.picked_bush.harvest_bush(world,assets)
                self.picked_bush = None
            elif self.picked_bush == None:
                # print("NO BUSH IN SIGHT")
                self.behavior = Behavior.WANDER

    #  Coordinates the searching for food sequence
    def food_searching_process(self, world,assets,food):
        self.picked_berry = self.search_for_food(world,food)
        self.picked_food(world)
        self.search_for_flora(world,assets)



    # detect if a predator is in the radius of pray and then put pray into a freezed panic
    def predator_around(self,world):
        # detect when a predator gets near and freeze the deer
        self.in_danger = False
        self.is_scared = False
        closest_distance = float("inf")
        distance = None
        for i in range(len(world.predators)):
            distance = (world.predators[i].location[0] - self.location[0])**2 + (world.predators[i].location[1] - self.location[1])**2

            if (distance < closest_distance):
                closest_distance = distance
                # print("Getting closer distance")

            if (closest_distance <= self.search_radius):

                self.is_scared = True
                dangerous_predator = world.predators[i]
            # print(f"Distance: {closest_distance}, Danger threshold: {self.radius}")
            # print("Deer:", self.location)
            # print("Wolf:", world.predators[i].location)
            if (closest_distance <= self.radius):
                # print("Warning danger!")
                # print("Triggering radius check")
                self.is_scared = True
                self.in_danger = True
                dangerous_predator = world.predators[i]
                # print("Predator:", dangerous_predator)
                # print("In danger:", self.in_danger)
                # print("Predator count:", len(world.predators))
                return dangerous_predator, self.in_danger
                # print("Selected Berry")        
            
        # this should play the idle fear animation
        if self.is_speed_boosted == True and self.in_danger == False:
            # print("Take away speed boost")
            
            self.speed = self.speed / 2
            self.is_speed_boosted = False
            self.is_scared = False
            print(f"Set back to OG speed: {self.speed}")
        # print("No longer in danger:", self.in_danger)
        return None, self.in_danger 
        

    # # handles escaping a predator
    # NEEDS FIXING
    def flee_from_predator(self,world):
        dangerous_predator,self.in_danger = self.predator_around(world)

        if self.is_speed_boosted == False and self.in_danger == True:
            # print("Applying speed boost")
            self.speed = self.speed * 2
            self.is_speed_boosted = True
        print(f"New speed: {self.speed}")

        # if predator gets too close Run in the opposite direction
        # prediction will cause an ERROR where deer waits 7 seconds to flee (MAYBE?)

        if (self.in_danger and not self.is_fleeing):
            self.is_fleeing = True
            self.current_predator = dangerous_predator
            self.flee_timer.start_timer = pygame.time.get_ticks()

        if (self.is_fleeing):
            if (self.flee_timer.current_time - self.flee_timer.start_timer <= self.flee_timer.timer_duration):
                self.flee_timer.current_time = pygame.time.get_ticks()
                self.move_away(world,self.current_predator)
                print("Animal speed:", self.speed)  
            else:
                self.is_fleeing = False     
            # self.flee_timer.start_timer = pygame.time.get_ticks()

            # execute fleeing
            """
            we could use a timer to determine if the deer is safe
            Approach 1: Move away and on a loop check distance from predator after 7 seconds. if distance > comfortable_distance then deer switches to idle_fear
            idle_fear for 8 seconds so its ready to flee again if the predator is back. if not. then it switches back to normal behaviors
            """
        else:
            self.behavior = Behavior.IDLE

            
        # print(f"Starting time: {self.flee_timer.start_timer}")
        # print(f"current time: {self.flee_timer.current_time}")

            

        


            #switch back to fear (predator around)
        # deer will get a 60% boost in speed to avoid the predator
        # 1 / 15 chance they will not trigger resulting in a chance -
        #predator gets to attack and potentially eat them.
        










        

            


        
                    



            

        
    

    
