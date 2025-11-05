file = open('Codingal.txt','r')
empty = open('empty.txt','w')

cont = file.readlines()
type(cont)

for i in range(1,len(cont)+1):
    if(i % 2 != 0):
        empty.write(cont[i-1])

    else:
        pass
file.close()
empty.close()
empty = open('empty.txt','r')
cont1 = empty.read()

print(cont1)

file.close()
empty.close()

