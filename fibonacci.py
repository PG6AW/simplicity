def fibonacci(num):
    f1,f2,fib=0,1,[]
    while len(fib)<=num:
        fib.append(f1)
        fb = f2
        f2 += f1
        f1 = fb
    return fib
print(fibonacci(200))
