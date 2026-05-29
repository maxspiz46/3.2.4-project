from course import Course
from student import Student

math = Course("Algebra I")
language = Course("Spanish I")
science = Course("Earth Science")
history = Course("U.S. History I")
phys_ed = Course("Physical Education I")
cse = Course("Computer Science Essentials")
poe = Course("principles of engineering")


test_student = Student("Jill", "Sample")
test_student.add_course(math)
test_student.add_course(language)
test_student.add_course(science)
test_student.add_course(history)

test_student2 = Student("Bill", "Sample")
test_student2.add_course(math)
test_student2.add_course(phys_ed)
test_student2.add_course(science)
test_student2.add_course(history)


test_student3 = Student("Liam", "Sample")
test_student3.add_course(math)
test_student3.add_course(cse)
test_student3.add_course(science)
test_student3.add_course(history)


students=[]
students.append(test_student)
students.append(test_student2)
students.append(test_student3)

print(students)

for x in students:
    print(x)

"""
 for this part you may need to review the other skeleton code to:
    - see how to get items from a list
    - see if there is code (like a function) in that file you can call in this file
    - verify that running this file gets you the correct output with information from that file
  Also, review syntax of pulling items from a list from other activities 
"""