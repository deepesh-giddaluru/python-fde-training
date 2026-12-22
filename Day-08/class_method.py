class Student:

    college = "KPRIT"

    @classmethod
    def change_college(cls, new_college):
        cls.college = new_college


Student.change_college("KPRIT College")

print(Student.college)