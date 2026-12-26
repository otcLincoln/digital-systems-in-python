## It's binary use 1s and 0s only

def d_latch(E,D,Q):
    if D not in ("0","1") or Q not in ("0","1"):
        raise ValueError("D and Q must be binary")
    if E =="1":
        Q=D
    elif E=="0":
        Q=Q
    else:
        raise ValueError("invalid input")
    return Q
    


   