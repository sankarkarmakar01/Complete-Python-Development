from session.session_manager import (
    SessionManager
)


class StudentStrategy:

    def __init__(self, grade_service):

        self.__grade_service = (
            grade_service
        )

    def show_menu(self):

        print("\n===== STUDENT DASHBOARD =====")
        print("1. View Profile")
        print("2. View Grades")
        print("3. Logout")

    def execute(self):

        student = (
            SessionManager.get_current_user()
        )

        while True:

            self.show_menu()

            choice = input(
                "\nEnter your choice: "
            )

            if choice == "1":

                print(
                    "\n===== PROFILE ====="
                )

                print(
                    student.display_basic_info()
                )

            elif choice == "2":

                print(
                    "\n===== GRADES ====="
                )

                grades = (
                    self.__grade_service
                    .get_student_grades(
                        student.student_id
                    )
                )

                if not grades:
                    print("No grades available")

                else:

                    for grade in grades:
                        print(grade)

            elif choice == "3":

                SessionManager.logout()

                print(
                    "Logged out successfully"
                )

                break

            else:
                print("Invalid choice")