def base_counter():
    import time
    d2a={0: '0', 1: '1', 2: '2', 3: '3', 4: '4', 5: '5', 6: '6', 7: '7', 8: '8', 9: '9', 10: 'a', 11: 'b', 12: 'c', 13: 'd', 14: 'e', 15: 'f', 16: 'g', 17: 'h', 18: 'i', 19: 'j', 20: 'k', 21: 'l', 22: 'm', 23: 'n', 24: 'o', 25: 'p', 26: 'q', 27: 'r', 28: 's', 29: 't', 30: 'u', 31: 'v', 32: 'w', 33: 'x', 34: 'y', 35: 'z'}
    start=float(input("Specify the point of start: "))
    end=float(input("Specify the ending point where the operation must stop: "))
    num_base=int(input("Specify number's base-format: "))
    leap=float(input("Specify exactly the incremental flow counter: "))
    base=num_base
    if start>end:
    	start,end=end,start
    if start==end:
    	return start
    while start<end:
        time.sleep(0.3)
        start+=leap
        num=str(start)
        if "e-" in str(num):
            print("base 10: ",str(num))
            continue
        num1=num
        if "." in str(num):
            num1=str(num)[:str(num).index(".")]+str(num)[str(num).index(".")+1:]
        try: errmsg="!!! Enter a valid integer !!!";int(num1);base=int(base)
        except TypeError: return errmsg
        except ValueError: return errmsg
        if str(num)[0]==".":
            num="0"+str(num)
        if str(num).count(".")>1:
            return "Abnormal format! Use only one fraction point for fractional numbers!"
        if base==0:
            return "Zero Division Error! Base should not be 0 !!!"
        if base<=1:
            return "Enter a valid base!"
        result,num_,base_="",num,base
        fract=False
        if "." in str(num_):
            fraction="."
            fraction_=float(f'0.{str(num_)[str(num_).index(".")+1:]}')
            while fraction_!=0 and len(fraction)<40:
                fraction_*=base
                _fraction=int(fraction_)
                if "e" in str(fraction_):
                    fraction+=d2a[_fraction]
                    fraction_-=_fraction
                else:
                    fraction+=d2a[int(str(fraction_)[:str(fraction_).index(".")])]
                    fraction_=float("0."+str(fraction_)[str(fraction_).index(".")+1:])
            num_=int(str(num)[:str(num).index(".")])
            fract=True
        num_,num__=int(num_),int(num_)
        while num_>1:
            if num__>=base:
                remain=str(d2a[num_%base])
                num_//=base
                result+=remain
            else:
                result=d2a[num_]
                base_=0
                break
        if num_<base_:
            result+=str(d2a[num_])
        if result[len(result)-1]=="0" and len(result)>1:
            result=result[:len(result)-1]
        if fract:
            result=result[::-1]+fraction
            print(result)
            continue
        result=result[::-1]
        print(result)
        continue
