file_read = open('Codingal.txt','r')
print("This is the First Line Being Read")
print(file_read.readline())
file_read.close()

file_read = open ('Codingal.txt','r')
print("The 1st line")
print(file_read.readline())
print("The 2nd line")
print(file_read.readline())
print(file_read.readline())
print("The 3rd line")
print(file_read.readline())
print(file_read.readline())
print(file_read.readline())
file_read.close()


file_read = open('Codingal.txt','r')
print("The below text is the foramt of a for loop")
for x in file_read:
    print(x)

file_read.close()