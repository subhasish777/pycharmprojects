
#append mode
#a mode also creates a new file if it doesnt exist
fh=open("file2.txt","at")

fh.write("\n")
fh.write("This line is being written using the append mode A mode \n")
fh.write("A mode also creates a new file if it doesnt exist\n")
fh.write("this is the next line")



fh.close()