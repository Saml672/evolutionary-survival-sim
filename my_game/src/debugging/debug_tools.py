from src.entities.items.berry import Berry
import pygame

class Debug_Tools:
    def __init__(self):
        self.debug_objects = {
            "berry": Berry,
        }
        self.fps_on = True

    def spawn_at_mouse(self,mouse_position,spawn_objects,obj,*obj_arguments):

        mos_pos = mouse_position()
        # print(mos_pos)
        x,y = mos_pos
        obj_item = spawn_objects(obj,x,y,*obj_arguments)

    def fps_counter(self,clock):
        font = pygame.font.SysFont("Arial", 25)
        fps = str(int(clock.get_fps()))
        fps_text = font.render(fps,1,pygame.Color("black"))
        return fps_text

    
