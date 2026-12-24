import pygame
from src.core.asset_manager import Asset_Manager
from src.world.world_gen import World_Gen
import src.rendering.renderer as renderer
from src.world.world import World
import src.core.controls as controls
from src.debugging.debug_tools import Debug_Tools
from src.entities.items.berry import Berry
from src.entities.animals.deer import Deer
from src.entities.animals.wolf import Wolf
from src.entities.animals.animal import Animal
from src.world.land_mass import Land_Mass
#pygame setup

pygame.init()


# mouse_object = pygame.mouse.get_pos()

world_object = World()
screen = pygame.display.set_mode((world_object.width,world_object.height)) # actual screen size
clock = pygame.time.Clock()
running = True
asset_manage = Asset_Manager()
world_generation = World_Gen(asset_manage)
debug_tools = Debug_Tools()


# now we need to make flora tied to land_mass instead of world. then attach camera to them
# land_mass = Land_Mass("green",200,200,600,600)
land_mass = world_generation.generate_landmass(world_object, Land_Mass,"green",200,200,1000,1000)
asset_manage.load_assets()
world_generation.generate_flora(land_mass.location_center[0],land_mass.location_center[1],world_object, asset_manage)


# Tree(350,350,50,asset_manage)
# name window
pygame.display.set_caption('Simulation')
# resize images
#img_large = pygame.transform.scale(img, (200, 200))
# deer_temp = Deer(land_mass.location_center[0],land_mass.location_center[1],world_object, asset_manage)
# wolf_temp = Wolf(land_mass.location_center[0] - 100,land_mass.location_center[1] - 100,world_object, asset_manage)
wolf_entities = world_generation.generate_entities(world_object,1,Wolf, land_mass.location_center[0] + 400,land_mass.location_center[1] + 400,world_object, asset_manage)
# deer_temp = world_generation.generate_entity(world_object ,Deer, land_mass.location_center[0],land_mass.location_center[1],world_object, asset_manage)
deer_entities = world_generation.generate_entities(world_object,1,Deer, land_mass.location_center[0],land_mass.location_center[1],world_object, asset_manage)
while running:



    running = controls.game_controls(world_object,asset_manage,debug_tools)
    # fill the screen with a color to erase last frame
    screen.fill("cyan")

    # RENDER GAME HERE

    # the -150 is a offset to center landmass.
    renderer.draw_landmass(pygame,screen, world_object,land_mass)

    # pygame.draw.rect(screen, "green", ((world_object.half_width - 300) ,(world_object.half_height - 300),600,600))



    # renderer isnt connected. our list only generates in world gen and renders that causing new objects to not render
    # we need to make rendeering work with stuff in game time not just stuff generating now.
    for flora in world_object.flora: # change back to world_generation.flora when testing is done 
        renderer.draw_objects(flora, screen,world_object)
        # flora.harvest_bush(world_object,asset_manage)
        
    for object in world_object.objects:
        renderer.draw_objects(object,screen,world_object)


    for animal in world_object.animals:
        renderer.draw_objects(animal,screen,world_object)
        # The problem is the parameter Berry is being forced on every Animal
        animal.species_behavior(world_object,asset_manage,screen)


    # this was for a test delete it
  

    # deer_tempX = deer_temp.location[0] - world_object.camera[0]
    # deer_tempY = deer_temp.location[1] - world_object.camera[1]
    # deer_temp_tuple = (deer_tempX + deer_temp.image.get_width() / 2,
    # deer_tempY + deer_temp.image.get_height() / 2)
    # pygame.draw.circle(screen,(0,0,0), deer_temp_tuple,50,2)
    # renderer.draw_objects(deer_temp,screen,world_object)
    # wolf_temp.update()
    # renderer.draw_objects(wolf_temp,screen,world_object)

    #displays fps
    if (debug_tools.fps_on):
        screen.blit(debug_tools.fps_counter(clock), (10,0))
    

    # world.mouse_position()
    world_object.move_camera()
    pygame.display.flip()

    clock.tick(60)

pygame.quit()