from repositories.student_repository import (
    StudentRepository
)

from repositories.faculty_repository import (
    FacultyRepository
)

from repositories.grade_repository import (
    GradeRepository
)

from services.student_service import (
    StudentService
)

from services.grade_service import (
    GradeService
)

from services.authentication_service import (
    AuthenticationService
)

from strategies.student_strategy import (
    StudentStrategy
)

from strategies.faculty_strategy import (
    FacultyStrategy
)

from ui.menu import Menu

from ui.console_handler import (
    ConsoleHandler
)

from utils.data_seed import (
    DataSeed
)

student_repository = StudentRepository()

faculty_repository = FacultyRepository()

grade_repository = GradeRepository()

student_service = StudentService(
    student_repository
)

grade_service = GradeService(
    student_repository,
    grade_repository
)

authentication_service = (
    AuthenticationService(
        student_repository,
        faculty_repository
    )
)

DataSeed.seed_students(
    student_repository
)

DataSeed.seed_faculties(
    faculty_repository
)

while True:

    Menu.show_main_menu()

    choice = Menu.get_choice()

    if choice == "1":

        try:

            student_id = input(
                "\nEnter Student ID: "
            )

            password = input(
                "Enter Password: "
            )

            authentication_service.authenticate_student(
                student_id,
                password
            )

            ConsoleHandler.display_message(
                "Student login successful"
            )

            strategy = StudentStrategy(
                grade_service
            )

            strategy.execute()

        except Exception as error:

            ConsoleHandler.display_error(
                str(error)
            )

    elif choice == "2":

        try:

            faculty_id = input(
                "\nEnter Faculty ID: "
            )

            password = input(
                "Enter Password: "
            )

            authentication_service.authenticate_faculty(
                faculty_id,
                password
            )

            ConsoleHandler.display_message(
                "Faculty login successful"
            )

            strategy = FacultyStrategy(
                student_service,
                grade_service
            )

            strategy.execute()

        except Exception as error:

            ConsoleHandler.display_error(
                str(error)
            )

    elif choice == "3":

        ConsoleHandler.display_message(
            "Exiting application..."
        )

        break

    else:

        ConsoleHandler.display_error(
            "Invalid menu choice"
        )