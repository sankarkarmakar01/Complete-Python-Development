class ConsoleHandler:

    @staticmethod
    def display_header(title):

        print("\n" + "=" * 50)
        print(title.center(50))
        print("=" * 50)

    @staticmethod
    def display_message(message):

        print(f"\n[INFO] {message}")

    @staticmethod
    def display_error(error_message):

        print(f"\n[ERROR] {error_message}")

    @staticmethod
    def pause():

        input("\nPress Enter to continue...")