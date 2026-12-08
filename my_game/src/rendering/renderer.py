import pygame
# from src.entities.objects.berry_bush import BerryBush
world_offset = [0,0]
screen_offset = [0,0]
def draw_landmass(pygame,surface,world,landmass):
        # world_offset[0] = (world.half_width - 300) - world.camera[0]
        # world_offset[1] = (world.half_height - 300) - world.camera[1]
        world_offset[0] = (landmass.location[0] - world.camera.x)
        world_offset[1] = (landmass.location[1] - world.camera.y) 
        screen_offset[0] = world.half_width + ((world_offset[0]) - world.half_width) * world.camera.zoom
        screen_offset[1] = world.half_height + ((world_offset[1]) - world.half_height) * world.camera.zoom
        pygame.draw.rect(surface,landmass.color,(screen_offset[0],screen_offset[1],landmass.width * world.camera.zoom,landmass.height * world.camera.zoom))

def draw_objects(obj, screen,world):
    # have to fix trees not drawing here
    # screenX = screenWidth/2 + ((objectX - cameraX) - screenWidth/2) * zoom
    world_offset[0] = (obj.location[0] - world.camera.x)
    world_offset[1] = (obj.location[1] - world.camera.y)
    screen_offset[0] = world.half_width + ((world_offset[0]) - world.half_width) * world.camera.zoom
    screen_offset[1] = world.half_height + ((world_offset[1]) - world.half_height) * world.camera.zoom
    print("Zoom:", world.camera.zoom)
    print("Size:", obj.size)
    scaled_img = pygame.transform.scale(obj.image, (obj.size *  world.camera.zoom, obj.size * world.camera.zoom))
    screen.blit(scaled_img,screen_offset)
