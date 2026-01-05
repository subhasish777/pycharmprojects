#The W mode in python basically will write into file or Overwrite existing contents
#if file doesnt exist W mode creates a new file
fh=open("practise.txt","wt")


fh.write("This file has been overwritten by using the python W mode")

fh.close()