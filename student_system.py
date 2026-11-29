class Student:
    def __init__(self, name, student_id, email, age, department):
        self.name = name
        self.student_id = student_id
        self.__email = email
        self.age = age
        self.department = department
        self.__marks = []

    def get_email(self):
        return self.__email

    def set_email(self, new_email):
        if "@" in new_email:
            self.__email = new_email
        else:
            print("Invalid email")

    def get_marks(self):
        return self.__marks

    def add_marks(self, *marks):
        for mark in marks:
            if not isinstance(mark, (int, float)):
                raise ValueError("Marks must be numbers")
        self.__marks.extend(marks)

    def get_student_type(self):
        return "General Student"

    def calculate_result(self):
        if not self.__marks:
            return "No marks added yet"
        average = sum(self.__marks) / len(self.__marks)
        return f"Average: {average:.2f}"

    def display_info(self, show_email=True):
        print(f"Name       : {self.name}")
        print(f"ID         : {self.student_id}")
        if show_email:
            print(f"Email      : {self.__email}")
        print(f"Age        : {self.age}")
        print(f"Department : {self.department}")
        print(f"Type       : {self.get_student_type()}")
        print(f"Result     : {self.calculate_result()}")


class UndergraduateStudent(Student):
    def __init__(self, name, student_id, email, age, department, semester):
        super().__init__(name, student_id, email, age, department)
        self.semester = semester

    def get_student_type(self):
        return f"Undergraduate (Semester {self.semester})"

    def calculate_result(self):
        marks = self.get_marks()
        if not marks:
            return "No marks added yet"
        average = sum(marks) / len(marks)
        status = "Pass" if average >= 40 else "Fail"
        return f"Average: {average:.2f} -> {status}"


class GraduateStudent(Student):
    def __init__(self, name, student_id, email, age, department, research_topic):
        super().__init__(name, student_id, email, age, department)
        self.research_topic = research_topic

    def get_student_type(self):
        return f"Graduate (Research: {self.research_topic})"

    def calculate_result(self):
        marks = self.get_marks()
        if not marks:
            return "No marks added yet"
        average = sum(marks) / len(marks)
        status = "Pass" if average >= 60 else "Fail"
        return f"Average: {average:.2f} -> {status}"


s1 = UndergraduateStudent("Rahim", 101, "rahim@mail.com", 20, "CSE", 4)
s2 = GraduateStudent("Karim", 201, "karim@mail.com", 25, "CSE", "Machine Learning")

s1.add_marks(70, 55, 48)
s2.add_marks(65, 58)

students = [s1, s2]
for st in students:
    st.display_info()
    print("-" * 30)

print(s1.get_email())
s1.set_email("new_rahim@mail.com")