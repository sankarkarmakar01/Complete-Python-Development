class Subject:

    def __init__(
            self,
            subject_id: str,
            subject_name: str,
            subject_code: str
    ):

        self.__subject_id = subject_id
        self.__subject_name = subject_name
        self.__subject_code = subject_code

    @property
    def subject_id(self):
        return self.__subject_id

    @subject_id.setter
    def subject_id(self, value):
        self.__subject_id = value

    @property
    def subject_name(self):
        return self.__subject_name

    @subject_name.setter
    def subject_name(self, value):
        self.__subject_name = value

    @property
    def subject_code(self):
        return self.__subject_code

    @subject_code.setter
    def subject_code(self, value):
        self.__subject_code = value

    def __str__(self):
        return (
            f"{self.subject_name} ({self.subject_code})"
        )























