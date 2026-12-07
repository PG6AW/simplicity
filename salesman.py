def salesman():
    auto_,prod_,count_,price_,receipt_,result=list(),list(),list(),list(),list(),""
    askaut=input("A for Auto or M for Manual: ").upper()
    if askaut=="A":
        while "_end_" not in auto_:
            auto_.append(input("Input Product Barcode: "))
        auto_.remove("_end_")
        for i in auto_:
            _auto,c=i,0
            while c<2:
                if c==0:
                    prod_.append(_auto[:_auto.index("$")])
                if c==1:
                    price_.append(_auto)
                c+=1
                try:
                    _auto=_auto[_auto.index("$")+1:]
                except ValueError: pass
        for i in range(len(price_)):
            for j in price_[i]:
                if j not in ["1","2","3","4","5","6","7","8","9","0"]:
                    insertee_=price_[i];price_.remove(insertee_);price_.insert(i,insertee_[:insertee_.index(j)]);break
        tprice_,zip_=0,list(zip(prod_,price_))
        for i in zip_:
            count_.append(zip_.count(i))
        for i in price_:
            tprice_+=int(float(i))
        dlist_=list()
        for i in range(len(prod_)):
            dlist_.append((prod_[i],price_[i],count_[i]))
        dlist_=list(set(dlist_))
        discnt_=input("Discount? Y/N: ").upper()
        _tprice=tprice_
        if discnt_=="Y":
            for i in dlist_:
                discount_=input(f"Enter discount for {i[0]}: ")
                if "/" in discount_:
                    tprice_-=int(float(eval(str(discount_))*int(i[1])))*int(i[2])
                else:
                    tprice_-=int(float(eval(str(discount_))))*int(i[2])
        for i in range(len(prod_)):
            receipt_.append((prod_[i],price_[i],count_[i]))
        receipt_=set(receipt_)
        for i in receipt_:
            result+="\n\n"+f"Product: 《{i[0]}》 --> Per-Price: 《{i[1]}》 --> Count: 《{i[2]}》 --> Product Total Price: 《{int(float(i[1])*int(i[2]))}》"
        result+="\n\n\n"+f"    ~~~~~~~ TOTAL PRICE : 《{int(float(tprice_))}》 ~~~~~~~"
        if discnt_=="Y":
            result+=f"\n --Discount_Math--> ({_tprice}-{_tprice-tprice_}≈{tprice_})"
    elif askaut=="M":
        while "_end_" not in prod_:
            prod_.append(input("Enter product name: "))
            if "_end_" in prod_:
                prod_.remove("_end_")
                break
            price_.append(input(f"Enter {prod_[len(prod_)-1]}'s price: "))
            count_.append(input(f"Enter {prod_[len(prod_)-1]}'s product count: "))
        for i in range(len(price_)):
            for j in price_[i]:
                if j not in ["1","2","3","4","5","6","7","8","9","0"]:
                    insertee_=price_[i];price_.remove(insertee_);price_.insert(i,insertee_[:insertee_.index(j)]);break
        tprice_,zip_=0,list(zip(prod_,price_))
        for i in zip_:
            count_.append(zip_.count(i))
        for i in range(len(price_)):
            tprice_+=int(float(price_[i]))*int(count_[i])
        dlist_=list()
        for i in range(len(prod_)):
            dlist_.append((prod_[i],price_[i],count_[i]))
        dlist_=list(set(dlist_))
        discnt_=input("Discount? Y/N: ").upper()
        _tprice=tprice_
        if discnt_=="Y":
            for i in dlist_:
                discount_=input(f"Enter discount for {i[0]}: ")
                if "/" in discount_:
                    tprice_-=int(float(eval(str(discount_))*int(i[1])))*int(i[2])
                else:
                    tprice_-=int(float(eval(str(discount_))))*int(i[2])
        for i in range(len(prod_)):
            receipt_.append((prod_[i],price_[i],count_[i]))
        receipt_=set(receipt_)
        for i in receipt_:
            result+="\n\n"+f"Product: 《{i[0]}》 --> Per-Price: 《{i[1]}》 --> Count: 《{i[2]}》 --> Product Total Price: 《{int(float(i[1])*int(i[2]))}》"
        result+="\n\n\n"+f"    ~~~~~~~ TOTAL PRICE : 《{int(float(tprice_))}》 ~~~~~~~"
        if discnt_=="Y":
            result+=f"\n --Discount_Math--> ({_tprice}-{_tprice-tprice_}≈{tprice_})"
    else:
        return f"Try again!\n{salesman()}"
    return result
