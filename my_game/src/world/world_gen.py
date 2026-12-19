import random
import math
from src.entities.objects.tree import Tree
from src.entities.objects.berry_bush import BerryBush
from src.entities.objects.rock import Rock
from src.world.land_mass import Land_Mass


class World_Gen:
    def __init__(self, assets):
        self.assets = assets




    # generates all types of flora (trees, rock, bushes, etc) with a ->
    # algorithm that scatters them around a landmass. Starting with one placed object (wherever the user chooses flora_x,flora_y)
    def generate_flora(self, flora_x,flora_y,world,assets):
        """
        We need to add a random pool next. so bushes, rocks, etc can generate
        with the trees!
        """

        grid = [[None for j in range (20)] for i in range(20)]
        
        
        # print(vars(grid[0][0]))
        random_flora = random.randint(1,3)
        if (random_flora == 1):
            tree_shrub = Tree(flora_x,flora_y, 50, assets)
            grid[0][0] = tree_shrub
            # self.trees.append(tree_shrub)
            world.flora.append(tree_shrub)
            
        elif (random_flora == 2):
            berry_bush_shrub = BerryBush(flora_x, flora_y, 20, assets)
            grid[0][0] = berry_bush_shrub
            world.berry_bushs.append(berry_bush_shrub)
            world.flora.append(berry_bush_shrub)
        elif (random_flora == 3):
            rock_object = Rock(flora_x,flora_y, 30, assets)
            world.flora.append(rock_object)


        
        
        
        for i in range(20):
            for j in range(20):
                    
                object_x = flora_x + random.randint(-400,400)
                object_y = flora_y + random.randint(-400,400)
                counter = 0
                for k in range(len(world.flora)):
                    
                    distance = math.sqrt((object_x - world.flora[k].location[0])**2 + (object_y - world.flora[k].location[1])**2)
                    if (distance > world.flora[k].radius):
                        counter += 1
                        if (counter == len(world.flora)):
                            random_flora = random.randint(1,3)
                            if (random_flora == 1):
                                tree_shrub = Tree(object_x,object_y, 50, assets)
                                grid[i][j] = tree_shrub
                                # self.trees.append(tree_shrub)
                                world.flora.append(tree_shrub)
                                
                            elif (random_flora == 2):
                                berry_bush_shrub = BerryBush(object_x, object_y, 20, assets)
                                grid[i][j] = berry_bush_shrub
                                world.berry_bushs.append(berry_bush_shrub)
                                world.flora.append(berry_bush_shrub)
                            elif (random_flora == 3):
                                rock_object = Rock(object_x,object_y,30,assets)
                                grid[i][j] = rock_object
                                world.flora.append(rock_object)
                                
                    
                            
                    # if (distance > tree_list[k][3]):


    # creates one entity (useful for testing)
    def generate_entity(self,world, entity, *entity_arguments):
        new_entity = entity(*entity_arguments)

        if new_entity.is_predator == True:
            world.animals.append(new_entity)
            world.predators.append(new_entity)
        else:
            world.animals.append(new_entity)
            world.pray.append(new_entity)
            
        return new_entity

    # creates multiple entities at a time
    def generate_entities(self,world,number,entity, *entity_arguments):
        # we need to make a loop of nums and generate entities based off the number

        for i in range(number):
            new_entity = entity(*entity_arguments)

            if new_entity.is_predator == True:
                world.animals.append(new_entity)
                world.predators.append(new_entity)

            else:
                world.animals.append(new_entity)
                world.pray.append(new_entity)    
   
        # we need to append them to a list (animals or maybe even a new one)
        # we need to determine if they're a predator or whatever else we add in the future
        # then we need to return most likely a list
        
    # generates landmass object (allows multiple landmasses and referencing of landmass)
    def generate_landmass(self,world, land_mass, *landmass_arguments):
        land_mass = Land_Mass(*landmass_arguments)
        world.landmasses.append(land_mass)
        return land_mass
        





                
