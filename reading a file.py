#use R mode to read files
fh=open("file1.txt","rt")
#content = fh.read() # store the contents in a variable , the return type is string
#for reading a fixed number of characters using fh.read(10)
#for reading a compete line

line1 = fh.readlines()#readlines() will return a list where each line is an element
line2= fh.readline()#reads the second line
fh.close()

'''
step-by-step:
- fh.readlines()
- This reads the entire file into memory.
- The file pointer (cursor) moves to the end of the file.
- fh.readline()
- At this point, the cursor is already at the end.
- There’s nothing left to read, so it returns an empty string ("").
- Result
- line1 contains a list of all lines.
- line2 is empty because the file pointer had no more data.
- print(type(line1)) correctly shows <class 'list'>.

'''


print(line1)
print(line2)
print(type(line1)) #Return type is a string value