from validators.validation import Validation


class User:

    def __init__(
            self,
            user_id: str,
            name: str,
            email: str,
            password: str,
            role: str
    ):
        self.__user_id = None
        self.__name = None
        self.__email = None
        self.__password = None
        self.__role = None

        self.user_id = user_id
        self.name = name
        self.email = email
        self.password = password
        self.role = role

    @property
    def user_id(self):
        return self.__user_id

    @user_id.setter
    def user_id(self, value):
        Validation.validate_non_empty(value, "User ID")
        self.__user_id = value

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        Validation.validate_non_empty(value, "Name")
        self.__name = value

    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, value):
        Validation.validate_email(value)
        self.__email = value

    @property
    def password(self):
        return self.__password

    @password.setter
    def password(self, value):
        Validation.validate_password(value)
        self.__password = value

    @property
    def role(self):
        return self.__role

    @role.setter
    def role(self, value):
        Validation.validate_non_empty(value, "Role")
        self.__role = value

    def display_basic_info(self):
        return (
            f"ID: {self.user_id}\n"
            f"Name: {self.name}\n"
            f"Email: {self.email}\n"
            f"Role: {self.role}\n"
        )
