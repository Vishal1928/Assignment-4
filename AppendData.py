#1.   Takes user input and writes it to a file named output.txt.
# Appends additional data to the same file.
# Reads and displays the final content of the file.


n=input("Enter first sentence ")
file1 = open('output.txt','w')
write_file = file1.write(n + "\n")
file1.close()

k=input("Enter sceond sentence ")
file1 = open('output.txt','a')
write_file = file1.write(k + "\n")
file1.close()

file1 = open('output.txt','r')
read_file = file1.read()
file1.close()