def calc_common_chars(names=input("Input all names: ").split(), inp=input("Specify what char to count? ")[0]):
    s_ = ""
    undesired = []
    for i_ in names:
        s_+=i_
    s_ = s_.lower()
    lset = set(list(s_))
    desired = f'"{inp}" count: {s_.count(inp)}'
    for i in lset:
        per_cent = (s_.count(i)/len(s_))*100
        if per_cent >= 1:
            per_cent = int(per_cent)
        else:
            per_cent = float(str(per_cent)[0:5])
        undesired.append(f'"{i}" count: {s_.count(i)} ({per_cent}%)《☆{(int(per_cent)//11)*"☆"}》')
    print(f"\n\n\nThe number of {inp} --> {desired}\n\n")
    input("    __《PRESS ANY KEY FOR CHAR FREQUENCY DETAILS》__\n\n")
    for jey in undesired:
        print("\n",jey,"\n")
    print("\n\n    --------- --------- ---------    \n\n")
    ask = input("Rank in Order? Y-N: ")
    while not (ask == "Y" or ask == "N"):
        ask = input("Please input a valid Y(for Yes) or N(for No) :")
    if ask == "Y":
        print("\n\n   --- Ranked In Order (Sorted by Highest to Lowest in Count) ---  \n\n")
        bool_=True
        ranking=1
        while len(undesired) != 0:
            for i in undesired:
                for j in undesired:
                    if int(i[11:i.index("(")-1]) < int(j[11:j.index("(")-1]):
                        bool_=False
                        break
                    else:
                        bool_=True
                if bool_==True:
                    print(f"[#{ranking}] {i}")
                    undesired.remove(i)
                    ranking+=1
    else:
        print("GOOD LUCK!")
        return

calc_common_chars()
