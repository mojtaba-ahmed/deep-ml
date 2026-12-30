
def rotation_layer(X, angle):
    import math
    cosAngle = math.cos(angle)
    sinAngle = math.sin(angle)
    r = [[cosAngle, -sinAngle], [sinAngle,cosAngle]]
    final = []
    for p in X:
        arr = []
        for i in range(len(p)):
            x=p[i] * r[0][i]
            y=p[i] * r[1][i]

            t = [x,y]
            arr.append(t)
        res = [arr[0][0]+ arr[1][0], arr[0][1]+ arr[1][1]]
        final.append(res)
    return final