from pathlib import Path



filename = Path("C:/Users/subha/PyCharmMiscProject/file3.txt")

if filename.exists():
    print("file exists")

else :
    print("file does not exists")
    fh = open("file3.txt","xt")
    fh.write("Hello there this is file3")
    print("file3 has now been created", fh)

