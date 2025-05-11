s = "I am Coding in Python"
f = open("test.txt", "w")
f.write(s)
f.close()
f = open("test.txt", "r")
print(f.read())
f.close()

# with open("test.txt", "w") as f:
#     f.write(s)


# Apend Mode
with open("test.txt", "a") as f:
    f.write("\nwith the append mode")


fs = open("test.txt", "r")
print(fs.read())
fs.close()