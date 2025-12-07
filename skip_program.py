def skip_header(f1):
    with open("f1.txt") as f1:
        next(f1)
        for i in f1:
            print(i.strip(), i.split())

def skip_comment(f2):
    with open("f2.txt") as f2:
        a=f2.readlines()
        for i in a:
            if i.startswith('#'):
                continue
            else:
                print(i.strip())

skip_header("f1.txt")
skip_comment("f2.txt") 
                
