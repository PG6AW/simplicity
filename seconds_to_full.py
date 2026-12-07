def clockf(n):
    if len(str(n)) == 1:
        return f"0{n}"
    elif len(str(n)) == 2:
        return str(n)
        
def calc(s):
    sec = s % 60
    minp = s // 60
    mins = minp % 60
    hourp = minp // 60
    hours = hourp % 24
    dayp = hourp // 24
    days = dayp % 30
    monthp = dayp // 30
    months = monthp % 12
    years = monthp // 12
    return f"Y{years}:M{clockf(months)}:D{clockf(days)}:h{clockf(hours)}:m{clockf(mins)}:s{clockf(sec)}"
    
print(calc(int(input("seconds: "))))
