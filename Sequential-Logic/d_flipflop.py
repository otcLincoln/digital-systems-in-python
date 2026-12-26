from d_latch import d_latch

def d_flipflop(D,CLK,prev_CLK,Q):
    if prev_CLK =="0" and CLK=="0": #flat edge
        Q=Q
    elif prev_CLK=="0" and CLK=="1": # rising edge
        Q=d_latch("1",D,Q)
    elif prev_CLK=="1" and CLK=="0": # falling edge
        Q=Q
    elif prev_CLK=="1" and CLK=="1": # flat edge
        Q=Q
    else:
        raise ValueError("invalid input, should be binary")
    return Q


