from src.entities.items.berry import Berry
from src.entities.animals.wolf import Wolf
import pygame

class Debug_Tools:
    def __init__(self):
        self.debug_objects = {
            "berry": Berry,
            "wolf": Wolf,
        }
        self.fps_on = True

    def spawn_at_mouse(self,mouse_position,spawn_objects,world, obj,*obj_arguments):

        mos_pos = mouse_position()
        # print(mos_pos)
        x,y = mos_pos
        screen_x = (x - world.half_width) / world.camera.zoom + world.half_width + world.camera.x
        screen_y = (y - world.half_height) / world.camera.zoom + world.half_height + world.camera.y
        obj_item = spawn_objects(obj,screen_x,screen_y,*obj_arguments)
        return obj_item

    def fps_counter(self,clock):
        font = pygame.font.SysFont("Arial", 25)
        fps = str(int(clock.get_fps()))
        fps_text = font.render(fps,1,pygame.Color("black"))
        return fps_text

    
