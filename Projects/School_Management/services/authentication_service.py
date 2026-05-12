from session.session_manager import SessionManager


class AuthenticationService:

    def __init__(
            self,
            student_repository,
            faculty_repository
    ):

        self.__student_repository = (
            student_repository
        )

        self.__faculty_repository = (
            faculty_repository
        )

    def authenticate_student(
            self,
            student_id,
            password
    ):

        student = (
            self.__student_repository
            .get_by_id(student_id)
        )

        if not student:
            raise ValueError(
                "Student not found"
            )

        if student.password != password:
            raise ValueError(
                "Invalid password"
            )

        SessionManager.login(student)

        return student

    def authenticate_faculty(
            self,
            faculty_id,
            password
    ):

        faculty = (
            self.__faculty_repository
            .get_by_id(faculty_id)
        )

        if not faculty:
            raise ValueError(
                "Faculty not found"
            )

        if faculty.password != password:
            raise ValueError(
                "Invalid password"
            )

        SessionManager.login(faculty)

        return faculty