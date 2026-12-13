# f = open("demotext.txt" ,"r")

# print(f.read())
with open("demotext.txt") as f: #this it take care of close file after using it 
    print(f.read())  

ff = open("demotext.txt" , "r")
print(ff.read())
ff.close()

fs = open("demotext.txt" ,"r")
print(fs.readline())
print(fs.readline())
fs.close()

with open("demotext.txt") as fs:
    print(fs.readline())
    
