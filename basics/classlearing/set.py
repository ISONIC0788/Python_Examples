


data = {
    "country": "Rwanda",
    "age":26,
    "province": "Western Province",
    "district": "Karongi",
    "year": 2026
}

data["sector"]="Bwishyura" #add new 
data["age"]= 28;
data.pop("district")
data.pop("province")
print (data)


student = {"name":"Peter" , "Course":"Networking"}
student["Course"]="Python and Fundamentals of Ai"

print(student)

# marks ={ "Math": 80 , "English": 70 , "Python":90 , "Networking":60}
# total = sum(marks.values())
# average = total / len(marks)
# print("Total Marks" , total)
# print("availabe " , average)


marks = { "Math": 80, "English": 70,"Python": 90,"Networking": 60}


total = sum(marks.values())
average = total / len(marks)


best_subject = max(marks, key=marks.get)
highest_marks = marks[best_subject]


print("Total Marks:", total)
print("Average Marks:", average)
print("Best Performing Subject:", best_subject)
print("Highest Obtained Marks:", highest_marks)

marks2={"Math":80 , "English":70 , "Python":90 ,"Networkin":60}
print(marks2.get("Python"));

best_subject = max(marks2 , key=marks2.get)


print("Best Subject ",best_subject)
print("Best Marks " , marks2[best_subject])
