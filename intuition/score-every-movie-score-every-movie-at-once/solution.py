def scores(movies, taste):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # taste: how much you like each genre (a numpy array), the same genres in the same order
    # return how much you'll enjoy each movie: one score per movie
    # enjoy = []
    # for l in range(len(movies)):
    #     mov = movies[l]
    #     num = 0
    #     for i in range(len(mov)):
    #         num = num + mov[i]*taste[l]
    #     enjoy.append(num)
    # print(enjoy)
    # return enjoy
    print(":::::")
    arr = []
    res = []
    for i in range(len(taste)):
        s = taste[i]
        v = []
        for mov in movies:
            v.append(s*mov[i])
        arr.append(v)
    for m in range(len(arr[0])):
        num = 0
        for ar in arr:
            num = num + ar[m]
        res.append(num)
    print(res)
    return res
