import pygame
from src.world.camera import Camera
class World:

    # camera = [0,0,1.0]
    # res options -> 1920x1080,1600x900,1280x720,
    width = 1280
    height = 720
    half_width = width / 2
    half_height = height / 2
    def __init__(self):
        self.WORLD_WIDTH = 5000
        self.WORLD_HEIGHT = 5000
        self.camera = Camera(0,0,1) # x, y, Camera Zoom (default 1)
        self.mouse_current_pos = (0,0)
        self.mouse_new_pos = (0,0)
        self.objects = []
        self.berry_bushs = []
        self.flora = []
        self.landmasses = []
        self.animals = []
        self.predators = []
        self.pray = []

    # grabs the mouse position on screen
    def mouse_position(self):
        self.mouse_pos_x, self.mouse_pos_y = pygame.mouse.get_pos()
        return self.mouse_pos_x,self.mouse_pos_y

    # moves the camera by an offset given by the mouse position
    def move_camera(self):


        if pygame.mouse.get_pressed()[0] == True:
            
        # error we need camera class probably due to scope

            offsetX = (self.mouse_current_pos[0] - self.mouse_new_pos[0])
            offsetY = (self.mouse_current_pos[1] - self.mouse_new_pos[1])

            self.camera.x = (self.camera.x + offsetX)
            self.camera.y = (self.camera.y + offsetY)
            # self.mouse_current_pos = (self.mouse_current_pos[0],self.mouse_current_pos[1])
            self.mouse_new_pos = self.mouse_current_pos
            
            # print(f"Offset X: {offsetX}, Offset Y: {offsetY}")
            # print(f"Camera: X: {self.camera[0]}, Camera Y: {self.camera[1]}")
        
    # allows camera to zoom in by adjusting zoom_scale
    def zoom_in_camera(self,zoom_scale):
        self.camera.zoom += zoom_scale
        if (self.camera.zoom >= 8):
            self.camera.zoom = 8
    # allows camera to zoom out by adjusting zoom_scale
    def zoom_out_camera(self, zoom_scale):
        self.camera.zoom -= zoom_scale
        if (self.camera.zoom <= 0.1):
            self.camera.zoom = 0.1
        
    # spawns any object in game
    def spawn_objects(self, obj, *obj_arguments):
        new_object = obj(*obj_arguments)
        # print(self.objects)
        # print(new_object)

        self.objects.append(new_object)
        return new_object

    # searches for a target object. (can be any type of object!) then returns it
    def object_search(self,target_obj):
        target_list = []
        for i in range(len(self.objects)):

            if (isinstance(self.objects[i],target_obj)):
                
                target_list.append(self.objects[i])

        return target_list

    # def spawn_animal(self, animal, *animal_arguments):
    #     new_animal = animal(*animal_arguments)

    #     if animal.is_predator == True:
    #         self.animals.append(new_animal)
    #         self.predators.append(new_animal)
    #     else:
    #         self.animals.append(new_animal)
    #         self.pray.append(new_animal)
    

    # this detects whatever you put into it if its on land or not.
    def is_on_land(self,entity_X, entity_Y):
        # detect each landmass in their list
        # if statement to check range involving x,y,width,height
        #return a bool value if on land or false if off land
        for land in self.landmasses:
            if land.location[0] <= entity_X <= land.location[0] + land.width:
                if land.location[1] <= entity_Y <= land.location[1] + land.height:
                    return True

        return False







    