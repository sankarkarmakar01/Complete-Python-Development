from ui.console_handler import ConsoleHandler


class Menu:

    @staticmethod
    def show_main_menu():

        ConsoleHandler.display_header(
            "SCHOOL MANAGEMENT SYSTEM"
        )

        print("1. Student Login")
        print("2. Faculty Login")
        print("3. Exit")

    @staticmethod
    def get_choice():

        return input(
            "\nEnter your choice: "
        )