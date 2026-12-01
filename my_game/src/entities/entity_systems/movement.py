

class Movement:
    def __init__(self,location, speed):
        self.location = location
        self.speed = speed

    def move_up(self):
        self.location[1] -= self.speed

    def move_down(self):
        self.location[1] += self.speed

    def move_left(self):
        self.location[0] -= self.speed

    def move_right(self):
        self.location[0] += self.speed