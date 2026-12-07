def replace_(str_,sep_,sepe):
    start,end,new_=0,0,""
    for i in str_:
        if i == sep_:
            new_+=str_[start:end]
            new_+=sepe
            start=end+1
        end+=1
    new_+=str_[start:]
##    new_=""
##    for i in str_:
##        if i==sep_:
##            new_+=str_[:str_.index(sep_)]
##            new_+=sepe
##            str_=str_[str_.index(sep_)+1:]
##    new_+=str_
    return new_
txt_=input("enter: ")
print(replace_(txt_," ",","))
