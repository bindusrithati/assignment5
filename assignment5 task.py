# 1.   Creates a dictionary where student names are keys and their marks are values.
# 2.   Asks the user to input a student's name.
# 3.   Retrieves and displays the corresponding marks.
# 4.   If the student’s name is not found, display an appropriate message.
student= {"alice":85}
name = input("enter a student name:")
if name in student:
    print(f"{name}'s marks:{student[name]}")
else:
    print("student not found")