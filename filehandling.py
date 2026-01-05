#opening a file in python
#open(filename, mode to open)
#modes r ,x ,w ,a ,t , b


file_handler= open("practise.txt", "rt") #readoperation

print(file_handler)

#close the file or it can get corrupted

file_handler.close()