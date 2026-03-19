file=open("A.txt","w")
file.write("Hello how are you?")
file.close()
file=open("A.txt","r")
print("File in read mode:")
print(file.read())
file.close()

file_write=open("A.txt","w")
print("File in write mode:")
file_write.write("Hi! My name is Anupriya and I am learning how to open files in python.")
file_write.close()
file_write=open("A.txt","r")
print(file_write.read())
file_write.close()


