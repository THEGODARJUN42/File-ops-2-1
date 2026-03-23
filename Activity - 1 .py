file = open('Ps6.txt', 'r')
print(file.read())
file.close()

file = open('Ps6.txt', 'r')
print("/n Read in parts /n")
print(file.read(8))
file.close()    

file = open('Ps6.txt', 'a')
file.write("/n /n"" ps 6 is the best gaming console")
file.close()
