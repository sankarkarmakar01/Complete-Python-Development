import re

class Validation:

    @staticmethod
    def validate_email(email: str):
        pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

        if not re.match(pattern, email):
            raise ValueError("Invalid email format")

    @staticmethod
    def validate_password(password: str):
        if len(password) < 8:
            raise ValueError(
                "Password must contain minimum 8 characters"
            )

    @staticmethod
    def validate_marks(marks: float):
        if marks < 0 or marks > 100:
            raise ValueError(
                "Marks must be between 0 to 100"
            )

    @staticmethod
    def validate_non_empty(value: str, field_name: str):
        if not value.strip():
            raise ValueError(
                f"{field_name} cannot be empty"
            )