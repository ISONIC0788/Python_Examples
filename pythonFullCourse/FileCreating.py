import os

with open("demotext.txt" , "a") as f:
    f.write("Now the file has more content!")

with open("demotext.txt") as f:
    print(f.read())

with open("demotext.txt" ,"w") as f:
    f.write("Woops! I have deleted the content!")

with open("demotext.txt")as f:
    print(f.read()) 

#creating new file using 

# s = open("demo.txt" ,"x")

os.remove("demo.txt")
