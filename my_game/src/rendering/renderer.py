
# from src.entities.objects.berry_bush import BerryBush
world_offset = [0,0]
def draw_landmass(pygame,surface,world,landmass):
        # world_offset[0] = (world.half_width - 300) - world.camera[0]
        # world_offset[1] = (world.half_height - 300) - world.camera[1]
        world_offset[0] = (landmass.location[0] - world.camera.x)
        world_offset[1] = (landmass.location[1] - world.camera.y) 
        pygame.draw.rect(surface,landmass.color,(world_offset[0],world_offset[1],landmass.width,landmass.height))

def draw_objects(obj, screen,world):
    # have to fix trees not drawing here
    
    world_offset[0] = (obj.location[0] - world.camera.x)
    world_offset[1] = (obj.location[1] - world.camera.y)
    screen.blit(obj.image,world_offset)
