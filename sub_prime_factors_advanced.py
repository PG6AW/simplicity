def is_prime(num:int):
    if num==2 or num==3 or num==5 or num==7 or num==11 or num ==13 or num==17 or num==19 or num==23 or num==29 or num==31:
        return True
    elif num%2==0 or num%3==0 or num%5==0 or num%7==0 or num%11==0 or num%13==0 or num%17==0 or num%19==0 or num%23==0 or num%29==0 or num%31==0:
        return False
    else:
        skipped=0
        start,end=37,9990
        if num>100000:
            while end<num:
                for i in range(start,end+1,2):
                    if skipped>0:
                        skipped-=1
                        continue
                    while (i%3==0 or i%5==0 or i%7==0 or i%11==0 or i%13==0 or i%17==0 or i%19==0 or i%23==0 or i%29==0 or i%31==0):
                        i+=2
                        skipped+=1
                    if num%i==0 and num>i:
                        return False
                    if i > int(num**0.5)+1:
                        return True
                start=end+1
                end+=9990
        if num<=100000:
            for i in range(37,int(num)+1,2):
                if skipped>0:
                    skipped-=1
                    continue
                while (i%3==0 or i%5==0 or i%7==0 or i%11==0 or i%13==0 or i%17==0 or i%19==0 or i%23==0 or i%29==0 or i%31==0):
                    i+=2
                    skipped+=1
                if num%i==0 and num>i:
                    return False
                if i > int(num**0.5)+1:
                    return True

def sub_prime_factors(thenum:int):
    if thenum == 0:
        return
    if is_prime(thenum):
        return str(thenum)
    divisibles = []
    power = []
    number_ = thenum
    lowermost = 37
    leap_ = 2
    if number_%2==0:
        divisibles.append(2)
        while number_%2==0 and number_!=1 and number_!=0 and number_>=2:
            number_//=2
    if number_%3==0:
        divisibles.append(3)
        while number_%3==0 and number_!=1 and number_!=0 and number_>=3:
            number_//=3
    if number_%5==0:
        divisibles.append(5)
        while number_%5==0 and number_!=1 and number_!=0 and number_>=5:
            number_//=5
    if number_%7==0:
        divisibles.append(7)
        while number_%7==0 and number_!=1 and number_!=0 and number_>=7:
            number_//=7
    if number_%11==0:
        divisibles.append(11)
        while number_%11==0 and number_!=1 and number_!=0 and number_>=11:
            number_//=11
    if number_%13==0:
        divisibles.append(13)
        while number_%13==0 and number_!=1 and number_!=0 and number_>=13:
            number_//=13
    if number_%17==0:
        divisibles.append(17)
        while number_%17==0 and number_!=1 and number_!=0 and number_>=17:
            number_//=17
    if number_%19==0:
        divisibles.append(19)
        while number_%19==0 and number_!=1 and number_!=0 and number_>=19:
            number_//=19
    if number_%23==0:
        divisibles.append(23)
        while number_%23==0 and number_!=1 and number_!=0 and number_>=23:
            number_//=23
    if number_%29==0:
        divisibles.append(29)
        while number_%29==0 and number_!=1 and number_!=0 and number_>=29:
            number_//=29
    if number_%31==0:
        divisibles.append(31)
        while number_%31==0 and number_!=1 and number_!=0 and number_>=31:
            number_//=31
    while (number_-lowermost>100000) and number_>1:
        if is_prime(number_):
            divisibles.append(number_)
            break
        lowermost_ = lowermost
#        lowermost+=int(f"{'9'*(len(str(number_-lowermost))-1)}")-9
        lowermost+=9990
        skipped=0
        for i in range(lowermost_,int(lowermost)+1,leap_):
            if skipped>0:
                skipped-=1
                continue
            while (i%3==0 or i%5==0 or i%7==0 or i%11==0 or i%13==0 or i%17==0 or i%19==0 or i%23==0 or i%29==0 or i%31==0):
                i+=2
                skipped+=1
            if number_%i==0 and number_>=i:
                if is_prime(i):
                    divisibles.append(i)
                while number_%i==0 and number_>=i and i>1:
                    number_//=i
            if number_<i or i<=1:
                break
    skipped=0
    for i in range(lowermost,int(number_)+1,leap_):
        if skipped>0:
            skipped-=1
            continue
        if number_<=1:
            break
        if is_prime(number_):
            divisibles.append(number_)
            break
        while (i%3==0 or i%5==0 or i%7==0 or i%11==0 or i%13==0 or i%17==0 or i%19==0 or i%23==0 or i%29==0 or i%31==0):
            skipped+=1
            i+=2
        if number_%i==0 and number_>=i:
            if is_prime(i):
                divisibles.append(i)
            while number_%i==0 and number_!=0 and number_!=1 and number_>=i and i>1:
                number_//=i
        if number_<i or i<=1:
            break
    number = thenum
    divisible_ = list(set(divisibles))
    for j in divisible_:
        pn = 0
        while number%j==0 and number!=0 and number!=1 and number>=j:
            pn+=1
            number//=j
        power.append(pn)
    pow_ = power
    output_ = ""
    while len(pow_)>0:
        if max(pow_)>1:
            output_+=f" ({divisible_[pow_.index(max(pow_))]}^{max(pow_)}) ×"
            divisible_.remove(divisible_[pow_.index(max(pow_))])
        elif max(pow_)==1:
            output_+=f" ({max(divisible_)}) ×"
            divisible_.remove(max(divisible_))
        pow_.remove(max(pow_))
    output_ = output_[:len(output_)-1]
    return output_


import datetime
t = datetime.datetime.now()
print(sub_prime_factors(179920998166285927166),datetime.datetime.now()-t)
