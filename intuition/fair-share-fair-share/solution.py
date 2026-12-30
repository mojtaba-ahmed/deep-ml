def typical(values):
    # values: a list of numbers
    # return one number that stands for the whole list
    num = 0
    for i in values:
        num = num +i
    return num/(len(values))
