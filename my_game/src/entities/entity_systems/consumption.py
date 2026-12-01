
def consume(obj,animal):
    if (obj.edible == True):
        animal.hunger = animal.hunger + obj.saturation
        if (animal.hunger > animal.max_hunger):
            animal.hunger = animal.max_hunger
    """
    animal consumes obj
    animal gains saturation

    """
