class Helper:

    @staticmethod
    def print_separator():

        print("-" * 50)

    @staticmethod
    def print_student(student):

        print(
            student.display_basic_info()
        )

    @staticmethod
    def print_grades(grades):

        if not grades:
            print("No grades available")
            return

        for grade in grades:
            print(grade)