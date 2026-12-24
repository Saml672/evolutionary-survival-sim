import pygame
# from src.entities.objects.berry_bush import BerryBush
world_offset = [0,0]
screen_offset = [0,0]
# draws the landmass relative to the camera and applies camera zoom
def draw_landmass(pygame,surface,world,landmass):

        world_offset[0] = (landmass.location[0] - world.camera.x)
        world_offset[1] = (landmass.location[1] - world.camera.y) 
        screen_offset[0] = world.half_width + ((world_offset[0]) - world.half_width) * world.camera.zoom
        screen_offset[1] = world.half_height + ((world_offset[1]) - world.half_height) * world.camera.zoom
        pygame.draw.rect(surface,landmass.color,(screen_offset[0],screen_offset[1],landmass.width * world.camera.zoom,landmass.height * world.camera.zoom))

# draws any object put into this method and applies camera and its zoom
def draw_objects(obj, screen,world):

    world_offset[0] = (obj.location[0] - world.camera.x)
    world_offset[1] = (obj.location[1] - world.camera.y)
    screen_offset[0] = world.half_width + ((world_offset[0]) - world.half_width) * world.camera.zoom
    screen_offset[1] = world.half_height + ((world_offset[1]) - world.half_height) * world.camera.zoom
#     print("Zoom:", world.camera.zoom)
#     print("Size:", obj.size)
    scaled_img = pygame.transform.scale(obj.image, (obj.size *  world.camera.zoom, obj.size * world.camera.zoom))
    image_rect = scaled_img.get_rect(center=screen_offset)
    screen.blit(scaled_img,image_rect)
