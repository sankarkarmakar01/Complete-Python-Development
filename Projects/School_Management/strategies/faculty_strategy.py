from session.session_manager import (
    SessionManager
)


class FacultyStrategy:

    def __init__(
            self,
            student_service,
            grade_service
    ):

        self.__student_service = (
            student_service
        )

        self.__grade_service = (
            grade_service
        )

    def show_menu(self):

        print("\n===== FACULTY DASHBOARD =====")

        print("1. View All Students")
        print("2. Search Student")
        print("3. Add Grade")
        print("4. Update Grade")
        print("5. Logout")

    def execute(self):

        faculty = (
            SessionManager.get_current_user()
        )

        while True:

            self.show_menu()

            choice = input(
                "\nEnter your choice: "
            )

            if choice == "1":

                students = (
                    self.__student_service
                    .get_all_students()
                )

                print(
                    "\n===== STUDENTS ====="
                )

                if not students:
                    print("No students found")

                else:

                    for student in students:

                        print(
                            student.display_basic_info()
                        )

                        print("-" * 40)

            elif choice == "2":

                name = input(
                    "Enter student name: "
                )

                students = (
                    self.__student_service
                    .search_student_by_name(
                        name
                    )
                )

                if not students:
                    print("No student found")

                else:

                    for student in students:

                        print(
                            student.display_basic_info()
                        )

                        print("-" * 40)

            elif choice == "3":

                try:

                    student_id = input(
                        "Enter student ID: "
                    )

                    subject_id = input(
                        "Enter subject ID: "
                    )

                    marks = float(
                        input(
                            "Enter marks: "
                        )
                    )

                    remarks = input(
                        "Enter remarks: "
                    )

                    self.__grade_service.add_grade(
                        student_id,
                        subject_id,
                        marks,
                        remarks
                    )

                    print(
                        "Grade added successfully"
                    )

                except Exception as error:
                    print(error)

            elif choice == "4":

                try:

                    student_id = input(
                        "Enter student ID: "
                    )

                    subject_id = input(
                        "Enter subject ID: "
                    )

                    new_marks = float(
                        input(
                            "Enter new marks: "
                        )
                    )

                    remarks = input(
                        "Enter remarks: "
                    )

                    self.__grade_service.update_grade(
                        student_id,
                        subject_id,
                        new_marks,
                        remarks
                    )

                    print(
                        "Grade updated successfully"
                    )

                except Exception as error:
                    print(error)

            elif choice == "5":

                SessionManager.logout()

                print(
                    "Logged out successfully"
                )

                break

            else:
                print("Invalid choice")