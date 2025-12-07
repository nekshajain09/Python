def skip_header(f1):
    with open("f1.txt") as f1:
        next(f1)
        print(f1)

def skip_comment(f2):
    with open("f2.txt") as f2:
        a=f2.readlines()
        for i in a:
            if i.startswith('#'):
                continue
            else:
                print(i)

skip_header("f1.txt")
skip_comment("f2.txt") 
                
                
        
