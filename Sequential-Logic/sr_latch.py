## It's binary use 1s and 0s only

## NOR BASED SR-LATCH
def nor_sr_latch(S,R,Q):
    if S=="0"and R=="0":
        Q=Q
    elif S=="0"and R=="1":
        Q="0"
    elif S=="1"and R=="0":
        Q="1"
    else:
        raise ValueError("invalid input,should be binary")
    return Q


## NAND BASED SR-LATCH
def nand_sr_latch(S,R,Q):
    if S=="1"and R=="1":
        Q=Q
    elif S=="0"and R=="1":
        Q="1"
    elif S=="1"and R=="0":
        Q="0"
    else:
        Q="inavlid"
    return Q

