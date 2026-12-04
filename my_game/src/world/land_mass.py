

class Land_Mass:

    def __init__(self,color,x,y,width,height):
        self.color = color
        self.location = (x,y)
        self.width = width
        self.height = height
        self.location_center = (x + width / 2, y + height / 2)


    