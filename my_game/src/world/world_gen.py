import random
import math
from src.entities.objects.tree import Tree
from src.entities.objects.berry_bush import BerryBush
from src.entities.objects.rock import Rock
from src.world.land_mass import Land_Mass

"""
trees = []
berry_bushs = []
flora = [trees[] and berry_bushs[]]

generate_flora -> generates trees, and bushes (question: Should we make it generate more? (no I dont think so))
reason: because berry items dont need to generate on world load. but after some time in game when harvest is triggered
"""
class World_Gen:
    def __init__(self, assets):
        self.assets = assets
        # self.trees = []
        # self.berry_bushs = []
        # self.flora = []
        # self.landmasses = []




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


    def generate_entities(self, obj, *obj_arguments):
        pass


    def generate_landmass(self,world, land_mass, *landmass_arguments):
        land_mass = Land_Mass(*landmass_arguments)
        world.landmasses.append(land_mass)
        return land_mass
        





                
