import pygame
from src.effects.effect import Effect
class Attack_Effect(Effect):
    def __init__(self,x,y,assets,center):
        super().__init__(x,y,assets.attack_animation)
        self.center = center


    def update(self):
            self.effect_time_limit()
            self.center_on_entity(self.center)
            self.image_frame = self.animation_system.play_animation("effect", self.animations, 100)
            self.image = pygame.transform.scale(self.image_frame, (self.size,self.size))

    # now we should write the function to center the effect on the attacked pray
    def center_on_entity(self,entity):
        # get entity x and y
        self.location[0], self.location[1] = entity.location[0], entity.location[1]
        # play animation at x and y

        # make sure animation follows entity x and y
        
        # self.renderer.draw_objects(self.image_frame,screen,world)

    def effect_time_limit(self):
         self.effect_timer.current_time = pygame.time.get_ticks()
         if (self.effect_timer.current_time - self.effect_timer.start_timer >= self.effect_timer.timer_duration):
              self.effect_is_done = True
              print("Effect is_done IS TRUE")