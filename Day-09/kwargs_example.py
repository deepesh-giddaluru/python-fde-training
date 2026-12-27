def student_details(**kwargs):

    for key, value in kwargs.items():
        print(key, ":", value)


student_details(
    name="Deepesh",
    branch="CSE",
    college="KPRIT",
    year=3
)