from logic_gates import NOT

def jk_flipflop(J,K,CLK,prev_CLK,Q):
    if prev_CLK =="0" and CLK=="0": #flat edge
        Q=Q
    elif prev_CLK=="0" and CLK=="1": # rising edge
        if J=="0" and K=="0":
            Q=Q
        elif J=="0" and K=="1":
            Q="0"
        elif J=="1" and K=="0":
            Q="1"
        elif J=="1" and K=="1":
            Q=NOT(int(Q))
        else:
            raise ValueError("value should be binary")
    elif prev_CLK=="1" and CLK=="0": # falling edge
        Q=Q
    elif prev_CLK=="1" and CLK=="1": # flat edge
        Q=Q
    else:
        raise ValueError("invalid input, should be binary")
    return Q

print(jk_flipflop(J="1",K="1",CLK="1",prev_CLK="0",Q="1"))