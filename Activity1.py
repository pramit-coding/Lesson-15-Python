file = open('Codingal.txt','r')
print(file.read())
file.close()

file = open('Codingal.txt','r')
print("\n The lines of  the file is being read - this is the added line \n")
print(file.read(5))
file.close()

file = open('Codingal.txt', 'a')
file.write("Hi this is the write function")
file.close()

file = open('Codingal.txt','r')
print(file.read())
file.close()

