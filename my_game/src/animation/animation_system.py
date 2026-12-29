import pygame

class Animation_System:
    def __init__(self,sprite_sheet):
        self.sprite_sheet = sprite_sheet
        self.starting_animation_time = pygame.time.get_ticks()
        self.current_frame_index = 0
        self.target_key = None
        # print(id(self))




    # x and y = positions for extraction
    # width and height = how large is the frame we're extracting (most of the time 32 by 32)
    # count = how many frames in the animation are we extracting.
    def spritesheet_extraction(self,x,y,width,height, count):
        """
        trigger is when count is 0:
            we create a list. 
            then we make a rec for the dimensions
            sub = subsurface of rec
            we move x to grab next frame (this will affect next subsurface)
            we append previous sub
            we deincrement count.

        """
        animation_list = []
        while(count != 0):

            rectangle = pygame.Rect(x,y,width,height)
            sub = self.sprite_sheet.subsurface(rectangle)
            x = x + 32
            animation_list.append(sub)
            count = count - 1

            # sub = self.sprite_sheet.subsurface(0,0,)
        return animation_list
    
    # might need to add duration as a scope(different animations require different speeds)
    def play_animation(self,target_key, animation_list, duration):
        
        # print(id(self))
        # print(f"constuctor key: {self.target_key}")
        # print(f"local key: {target_key}")       
        if self.target_key != target_key:
            self.current_frame_index = 0
            self.starting_animation_time = pygame.time.get_ticks()
            self.target_key = target_key
        
        current_time = pygame.time.get_ticks()
        if current_time - self.starting_animation_time >= duration:
            if self.current_frame_index == len(animation_list[target_key]) - 1:
                self.current_frame_index = 0
            else:
                self.current_frame_index = self.current_frame_index + 1

            self.starting_animation_time = pygame.time.get_ticks()
        # print(f"start time: {self.starting_animation_time}")
        # print(f"current time: {current_time}")
        # print(self.current_frame_index)
        current_frame = animation_list[target_key][self.current_frame_index]
        return current_frame

        

