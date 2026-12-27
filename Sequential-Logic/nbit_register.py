from d_flipflop import d_flipflop

def nbit_register(data,enable,prev_Q):

    Q=[]
    if enable == "1":
        for a,b in zip(data,prev_Q):
            result=d_flipflop(a,CLK="1",prev_CLK="0",Q=b)
            Q.append(result)
    elif enable=="0":
        for a,b in zip(data,prev_Q):
            result=d_flipflop(a,CLK="1",prev_CLK="1",Q=b)
            Q.append(result)
    else:
        raise ValueError("value should be binary")
    return "".join(Q)

