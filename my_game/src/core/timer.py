import pygame
class Timer:
    def __init__(self,timer_duration):
        self.start_timer = pygame.time.get_ticks()
        self.timer_duration = timer_duration
        self.current_time = 0 # should current time be in here or methods erase in scope anyway


