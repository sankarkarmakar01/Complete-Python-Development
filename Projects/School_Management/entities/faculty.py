from entities.user import User


class Faculty(User):

    def __init__(
            self,
            user_id: str,
            name: str,
            email: str,
            password: str,
            faculty_id: str,
            department: str
    ):
        super().__init__(
            user_id,
            name,
            email,
            password,
            "FACULTY"
        )

        self.__faculty_id = faculty_id
        self.__department = department
        self.__assigned_subjects = []

    @property
    def faculty_id(self):
        return self.__faculty_id

    @faculty_id.setter
    def faculty_id(self, value):
        self.__faculty_id = value

    @property
    def department(self):
        return self.__department

    @department.setter
    def department(self, value):
        self.__department = value

    @property
    def assigned_subjects(self):
        return self.__assigned_subjects

    @assigned_subjects.setter
    def assigned_subjects(self, value):
        self.__assigned_subjects = value

    def assign_subject(self, subject):
        self.__assigned_subjects.append(subject)





























