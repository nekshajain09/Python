with (
    open("f1.txt") as file1,
    open("f2.txt") as file2
):
    data1=file1.read()
    data2=file2.read()
print(data1, data2)
