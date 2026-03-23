file1 = open('ps6.txt', 'r')

file2 = open('ps 7 .txt', 'w')

for line in file1.readlines():

    if not (line.startswith('Ps')):

        print(line)

        file2.write(line)

file1.close()
file2.close()

