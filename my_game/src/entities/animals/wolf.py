from src.entities.animals.animal import Animal
from src.entities.animals.animal import Behavior
from src.entities.animals.deer import Deer
from src.entities.items.venison import Venison
import random
import pygame
class Wolf(Animal):
    def __init__(self,x,y,world,assets):
        super().__init__(x,y,assets.wolf,assets, is_predator = True, hunger=50, attack_strength = random.randint(25,50),attack_timer=3000)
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
        self.pray_list = Deer
        self.diet = Venison
        self.attack_range = (50)**2

    # Wolfs brain to control Hunger and other states
    def species_behavior(self,world,assets,screen):
        
        self.general_rules(world)
        self.hunger_state()
        self.evaluate_behavior()

        if self.behavior == Behavior.HUNGRY:
            # self.hunt_pray(world,self.pray_list,assets)
            self.food_searching_process(world, self.diet,self.pray_list,assets)
            self.image_frame = self.animation_system.play_animation("walking", self.animations, 300)
            self.image = pygame.transform.scale(self.image_frame, (self.size,self.size))
        elif self.behavior == Behavior.WANDER:
            self.wandering(world)
            self.image_frame = self.animation_system.play_animation("walking",self.animations, 300)
            self.image = pygame.transform.scale(self.image_frame, (self.size, self.size))
        elif self.behavior == Behavior.IDLE:
            #play idle animaton
            self.image_frame = self.animation_system.play_animation("idle",self.animations, 2000)
            self.image = pygame.transform.scale(self.image_frame, (self.size, self.size))

        print(f"This is wolfs behavior: {self.behavior}")
        print(f"This is the wolfs hunger: {self.hunger}")


    # method to decide behavior conditions for wolf 
    def evaluate_behavior(self):
        self.state_timer.current_time = pygame.time.get_ticks()
        if self.state_timer.current_time - self.state_timer.start_timer >= self.state_timer.timer_duration:
            random_wander = random.randint(1,3)
            if self.hunger <= 80:
                self.behavior = Behavior.HUNGRY
            elif random_wander == 1:
                self.behavior = Behavior.WANDER
            elif random_wander == 2 or random_wander == 3:
                self.behavior = Behavior.IDLE



            self.state_timer.start_timer = pygame.time.get_ticks()

        
    def hunt_pray(self,world,pray,assets):


        current_pray = self.search_for_animal(world,pray)
        if self.closest_distance < self.search_radius:
            if current_pray != None:
                print("OH THERES PRAYS")
                self.move_toward(world,current_pray)
                # if in radius then allow attack (have timer for attacks)
                result = world.distance_between_two_objects(self, current_pray)
                print(f"result of our predator and pray distance check: {result}")

                # we need our timer
                # we need to add a attack function
                self.attack(world,current_pray, self.attack_effect, assets)
            else:
                print("NO PRAYS AROUND")
                return None
        else:
            self.behavior = Behavior.WANDER


    
        
    def food_searching_process(self, world, food,pray,assets):
        self.picked_food_object = self.search_for_food(world,food)
        self.picked_food(world)
        self.hunt_pray(world,pray,assets)



    