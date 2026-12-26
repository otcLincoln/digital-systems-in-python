from logic_gates import NOT

def T_flipflop(T,CLK,prev_CLK,Q):
    if prev_CLK =="0" and CLK=="0": #flat edge
        Q=Q
    elif prev_CLK=="0" and CLK=="1": # rising edge
        if T=="0":
            Q=Q
        elif T=="1":
            Q=NOT(int(Q))
           
    elif prev_CLK=="1" and CLK=="0": # falling edge
        Q=Q
    elif prev_CLK=="1" and CLK=="1": # flat edge
        Q=Q
    else:
        raise ValueError("invalid input, should be binary")
    return Q

