from sr_latch import nor_sr_latch

def sr_flipflop(S,R,CLK,prev_CLK,Q):
    if prev_CLK =="0" and CLK=="0": #flat edge
        Q=Q
    elif prev_CLK=="0" and CLK=="1": # rising edge
        Q=nor_sr_latch(S,R,Q)
    elif prev_CLK=="1" and CLK=="0": # falling edge
        Q=Q
    elif prev_CLK=="1" and CLK=="1": # flat edge
        Q=Q
    else:
        raise ValueError("invalid input, should be binary")
    return Q


    