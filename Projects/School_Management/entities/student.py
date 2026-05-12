from entities.user import User

class Student(User):

    def __init__(
            self,
            user_id: str,
            name: str,
            email: str,
            password: str,
            student_id:str
    ):
        super().__init__(user_id, name, email, password, "STUDENT")

        self.__student_id = student_id
        self.__subjects = []
        self.__grade_records = []
        self.__attendance = 0
        self.__remarks = ""

    @property
    def student_id(self):
        return self.__student_id

    @student_id.setter
    def student_id(self, value):
        self.__student_id = value

    @property
    def subjects(self):
        return self.__subjects

    @subjects.setter
    def subjects(self, value):
        self.__subjects = value

    @property
    def grade_records(self):
        return self.__grade_records

    @grade_records.setter
    def grade_records(self, value):
        self.__grade_records = value

    @property
    def attendance(self):
        return self.__attendance

    @attendance.setter
    def attendance(self, value):
        self.__attendance = value

    @property
    def remarks(self):
        return self.__remarks

    @remarks.setter
    def remarks(self, value):
        self.__remarks = value

    def add_subjects(self, subjects):
        self.__subjects.append(subjects)

    def add_grade_record(self, grade_record):
        self.__grade_records.append(grade_record)

    def view_grades(self):
        if not self.__grade_records:
            print("no grades available")
            return
        for grade in self.__grade_records:
            print(grade)





























