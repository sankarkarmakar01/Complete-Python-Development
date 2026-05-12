from validators.validation import Validation


class GradeRecord:

    def __init__(
            self,
            student_id: str,
            subject_id: str,
            marks: float,
            remarks: str = ""
    ):
        self.__student_id = student_id
        self.__subject_id = subject_id
        self.__marks = None
        self.__grade = None
        self.__remarks = remarks

        self.marks = marks

    @property
    def student_id(self):
        return self.__student_id

    @property
    def subject_id(self):
        return self.__subject_id

    @property
    def marks(self):
        return self.__marks

    @marks.setter
    def marks(self, value):
        Validation.validate_marks(value)
        self.__marks = value
        self.__grade = self.calculate_grade(value)

    @property
    def grade(self):
        return self.__grade

    @property
    def remarks(self):
        return self.__remarks

    @remarks.setter
    def remarks(self, value):
        self.__remarks = value

    @staticmethod
    def calculate_grade(marks):
        if marks >= 90:
            return 'A'
        elif marks >= 80:
            return 'B'
        elif marks >= 70:
            return 'C'
        elif marks >= 60:
            return 'D'
        return 'F'
    def __str__(self):
        return (
            f"Subject ID: {self.subject_id} | "
            f"Marks: {self.marks} | "
            f"Grade: {self.grade}"
        )