with open("demo.txt","r+") as f:
    print(f.read(2))
    print(f.tell())
    print(f.read(2))
    print(f.read(2))
    print(f.tell())
    f.seek(0)
    print(f.tell())
