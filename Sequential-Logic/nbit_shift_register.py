from shifters import nbit_left_shifter,nbit_right_shifter

def nbit_shift_register(data,direction,enable,prev_CLK,CLK,Q):
    if prev_CLK=="0" and CLK =="1":
        
        if enable=="1"and direction=="left":
            carry,Q=nbit_left_shifter(Q) # nbit shifter gives carry and result in tuple form but only result is needed
            Q=Q[:-1]+data
       
        elif enable=="1" and direction=="right":
            carry,Q=nbit_right_shifter(Q)
            Q=data+Q[1:]
       
        elif enable=="0":
            Q=Q
        else:
            raise ValueError("specify binary input and direction")
    elif prev_CLK=="1" and CLK=="1" or prev_CLK =="0" and CLK=="0" or  prev_CLK =="1" and CLK=="0":
        Q=Q
    else:
        raise ValueError("clock input should be binary")
    return Q
                
