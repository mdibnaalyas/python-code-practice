

#FILE I/O in Python
# RAM is volatil

# 'r' = open for reading(default)
# 'w' = open for wriring, truncating the file first
# 'x' = create a new file and open it for writing
# 'a' = open for writing, appending to the end of the file if it exists
# 'b' = binary mode
# 't' = text mode (default)
# '+' = open a disk file for updating (reading and writing)



#read mode
# f = open("demo.txt","r+")
# data = f.read()
# print(data)
# print(type(data))
# f.close()


# f = open("sample.txt","a+")
# print(f.read())
# f.close()



# with open("sample.txt","r") as f:
#     data = f.read()
#     print(data)

# with open("sample.txt","w") as f:
#     data = f.write("New data")
#     print(data)


# import os
# os.remove("sample.txt")

with open("practice.txt","r") as f:
    data = f.read()
new_data = data.replace("Java","Python")
print(new_data)

with open("practice.txt", "w") as f:
    f.write(new_data)