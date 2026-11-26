file = open("students.txt","w")

file.write("Hadiya\n")
file.write("Ansa\n")
file.write("Munazah")

file.close()
print("File written successfully")

with open("students.txt","r") as file:
 data=file.read()
 print(data)
 