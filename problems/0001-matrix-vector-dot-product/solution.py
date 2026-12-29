def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.
    if (len(a[0]) !=len(b)):
        return -1
    else:
        res = []
        for li in a:
            num = 0
            for el in range(len(li)):
                
                num = num + (li[el]*b[el])
            res.append(num)
    return res