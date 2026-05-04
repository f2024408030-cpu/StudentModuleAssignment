from student_module import Student, GraduateStudent

print("----- Student Info -----")
s1 = Student("Ali", 20, "S101", "CS", 85)
s1.display_student()

print("\n")

print("----- Graduate Student Info -----")
g1 = GraduateStudent("Sara", 25, "G201", "AI", 90, "Machine Learning")
g1.display_research()


# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
