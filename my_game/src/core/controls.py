"""
Zoom in and out: We need to modify the screen positions
"""
import pygame


def game_controls(world,assets,debug_tools):

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return False
        if event.type == pygame.MOUSEBUTTONDOWN:
            # grabbing starting position from click

            world.mouse_current_pos = world.mouse_position()
            world.mouse_new_pos = world.mouse_current_pos
            # print(world.mouse_current_pos)
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_x:
                debug_tools.spawn_at_mouse(world.mouse_position,world.spawn_objects,world, debug_tools.debug_objects["berry"], 50,assets)
            if event.key == pygame.K_y:
                debug_tools.spawn_at_mouse(world.mouse_position,world.spawn_objects,world, debug_tools.debug_objects["wolf"], world ,assets)
            if event.key == pygame.K_o:
                world.zoom_in_camera(.4)
            if event.key == pygame.K_p:
                world.zoom_out_camera(.2)
            if event.key == pygame.K_l:
                if (debug_tools.fps_on):
                    debug_tools.fps_on = False
                else:
                    debug_tools.fps_on = True
                
    if pygame.mouse.get_pressed()[0] == True:
        world.mouse_current_pos = world.mouse_position()


        
        
            
            
            

    return True