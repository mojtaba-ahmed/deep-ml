def shadow(arrow, direction):
    # arrow, direction: [across, up], e.g. [3, 4] and [1, 0]
    # return how far the arrow's shadow reaches along the direction
    # (negative if it falls backward)
    import math
    # print(arrow, direction)
    # arr_len = math.sqrt(arrow[0]**2+arrow[1]**2)
    # proj_len= math.sqrt(direction[1]**2+direction[1]**2)
    ab = arrow[0]*direction[0]+arrow[1]*direction[1]
    b = math.sqrt(direction[0]**2+direction[1]**2)
    return ab/b
