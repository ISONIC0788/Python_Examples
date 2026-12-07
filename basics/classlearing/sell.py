courses = {}

while True:
    course = input("Enter course name (or 'done' to finish): ")
    if course.lower() == 'done':
        break

    student = input("Enter student name: ")

    if course not in courses:
        courses[course] = []

    courses[course].append(student)

print("\nRegistered Students:")
for course, students in courses.items():
    print(f"{course}: {students}")



Courses = {
    "Python": ["Mary", "Jane", "Janet", "Peter"],
    "Networking": ["David", "James"],
    "Java": ["Chantal", "Henry"]
}

for course, students in Courses.items():
    print(course, ":", students)