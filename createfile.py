#to create file use the x==> create mode

fh= open("file1.txt","wt")

#write into file

fh.write("This is a sample file created using X mode in file handling \n")
fh.write("This is second line")

fh.close()