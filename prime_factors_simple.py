def is_prime(num:int):
    c=[2,3,5,7,11,13,17,19,23,29,31]
    for i in c:
        if num==i:
            return True
        if num%i==0:
            return False
    for i in range(37,int(num**0.5)+1,2):
#        for j in c:
#            if i%j==0:
#                continue
        if num%i==0:
            return False
    return True

import datetime
t=datetime.datetime.now()
print(is_prime(179920998166285927166),datetime.datetime.now()-t)

def prime_factors(num_):
    num=num_
    v=list()
    c=[2,3,5,7,11,13,17,19,23,29,31]
    for i in c:
        if num%i==0:
            v.append(i)
        while num%i==0:
            num//=i
    for i in range(37,int(num**0.5)+1,2):
        for j in c:
            if i%j==0:
                continue
        if is_prime(num):
            v.append(num)
            break
        if num%i==0:
            if is_prime(i):
                v.append(i)
                num//=i
    v=list(set(v))
    power=[]
    for j in v:
        pn = 0
        while num_%j==0 and num_>=j and num_>1:
            pn+=1
            num_//=j
        power.append(pn)
    pow_ = power
    output_ = ""
    while len(pow_)>0:
        if max(pow_)>1:
            output_+=f" ({v[pow_.index(max(pow_))]}^{max(pow_)}) ×"
            v.remove(v[pow_.index(max(pow_))])
        elif max(pow_)==1:
            output_+=f" ({max(v)}) ×"
            v.remove(max(v))
        pow_.remove(max(pow_))
    return str(output_)
print(prime_factors(9999999999999999),datetime.datetime.now()-t)
