file_read = open('Ps6.txt', 'r')
print("File in read mode....")
print(file_read.read())
file_read.close()

file__write = open('Ps6.txt', 'w')
print("File in write mode....")
file__write.write("THEGOODRATINGS.COM Has REVIEWED THE PS6 AND IT IS AMAZING")
file__write.close()

file_append = open('Ps6.txt', 'a')
print("File in append mode....")
file_append.write("the ps6 can run games at 4k resolution and 120 frames per second")
file_append.close()
