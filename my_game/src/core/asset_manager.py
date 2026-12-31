import pygame
class Asset_Manager:
    def __init__(self):
        pass

    # Holds all the assets/textures in the game and allows other classes to call for their textures
    def load_assets(self):
        # loaded object assets
        self.tree_img = pygame.image.load("/Users/sammy/Programming/Python/Simulation/my_game/assets/objects/tree/tree.png").convert_alpha()
        self.berry_bush_ripe = pygame.image.load("/Users/sammy/Programming/Python/Simulation/my_game/assets/objects/berry_bush/berry_bush.png").convert_alpha()
        self.berry_bush_unripe = pygame.image.load("/Users/sammy/Programming/Python/Simulation/my_game/assets/objects/berry_bush/empty_berry_bush.png").convert_alpha()
        self.rock_img = pygame.image.load("/Users/sammy/Programming/Python/Simulation/my_game/assets/objects/rock/rock.png").convert_alpha()
        # loaded item assets
        self.berry = pygame.image.load("/Users/sammy/Programming/Python/Simulation/my_game/assets/items/berry.png")
        self.apple = pygame.image.load("/Users/sammy/Programming/Python/Simulation/my_game/assets/items/apple.png")
        self.venison = pygame.image.load("/Users/sammy/Programming/Python/Simulation/my_game/assets/items/venison.png")
        # loaded entity assets
        # most likely gonna run into issues due to spritesheet
        self.deer = pygame.image.load("/Users/sammy/Programming/Python/Simulation/my_game/assets/animals/deer/deer.png")
        self.wolf = pygame.image.load("/Users/sammy/Programming/Python/Simulation/my_game/assets/animals/wolf/wolf.png")
        self.placeholder = pygame.image.load("/Users/sammy/Programming/Python/Simulation/my_game/assets/placeholders/test_texture.png")

        # effects

        self.attack_animation = pygame.image.load("/Users/sammy/Programming/Python/Simulation/my_game/assets/effects/attack_animation.png")

