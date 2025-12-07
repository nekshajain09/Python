try:
    with( open("f1.txt") as fl1,
      open("f2.txt") as fl2,
      open("number.txt") as fl3
    ):
        d1=fl1.read()
        d2=fl2.read()
        d3=fl3.read()
        print(d1,d2,d3)

except Exception as e:
    print("check txt file again",e)
        
    
