def typical_person(salaries):
    # salaries: one number per person in the room, in thousands
    # ret(urn the salary of a typical person
    import math
    salaries.sort()
    print(salaries)
    midean = len(salaries)/2
    print(math.floor(midean))
    if len(salaries) % 2 == 0:
        return (salaries[int(midean)]+salaries[int(midean)-1])/2

    return salaries[int(midean)]
