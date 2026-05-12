class StudentService:

    def __init__(self, student_repository):

        self.__student_repository = (
            student_repository
        )

    def add_student(self, student):

        self.__student_repository.add(student)

    def get_student_by_id(self, student_id):

        student = (
            self.__student_repository
            .get_by_id(student_id)
        )

        if not student:
            raise ValueError(
                "Student not found"
            )

        return student

    def get_all_students(self):

        return (
            self.__student_repository
            .get_all()
        )

    def search_student_by_name(self, name):

        return (
            self.__student_repository
            .search_by_name(name)
        )

    def update_student(self, student):

        self.__student_repository.update(student)

    def delete_student(self, student_id):

        self.__student_repository.delete(
            student_id
        )