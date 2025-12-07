with open("numbers_even&odd.txt") as file:
    list=[]
    for i in file:
        a=i.split()
        for p in a:
            if p.startswith('1') or p.startswith('2') or p.startswith('3') or p.startswith('4') or p.startswith('5') or p.startswith('6') or p.startswith('7') or p.startswith('8') or p.startswith('9') or p.startswith('10') or p.startswith('11') or p.startswith('12'):
                list.append(int(p))
            else:
                continue

evenno_list=[]
oddno_list=[]
for i in list:
    if(i%2==0):
        evenno_list.append(i)
    else:
        oddno_list.append(i)

with open("even.txt","w") as file2:
    str1=str(evenno_list)
    file2.write(str1)

with open("odd.txt","w") as file3:
    str2=str(oddno_list)
    file3.write(str2)

        
