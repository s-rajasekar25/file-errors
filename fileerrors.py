# Program to read a file and handle errors

try:  
    file = open("sample.txt", "r")
    for line in file:
        print(line.strip())
    file.close()
except FileNotFoundError:
    print("The file does not exist. Please check the filename and try again.")


# Program to write, append, and read data from a file

data = input("Enter some text to write into the file: ")
with open("output.txt", "w") as file:
    file.write(data + "\n")
with open("output.txt", "a") as file:
    file.write("This is additional appended text.\n")
with open("output.txt", "r") as file:
    print("\nFinal file content:")
    print(file.read())
