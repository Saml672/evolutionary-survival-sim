from src.entities.items.berry import Berry


debug_objects = {
    "berry": Berry,
}
def spawn_at_mouse(mouse_position,spawn_objects,obj,*obj_arguments):

    mos_pos = mouse_position()
    print(mos_pos)
    x,y = mos_pos
    obj_item = spawn_objects(obj,x,y,*obj_arguments)

    
