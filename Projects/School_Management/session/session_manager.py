class SessionManager:

    __current_user = None

    @classmethod
    def login(cls, user):
        cls.__current_user = user

    @classmethod
    def logout(cls):
        cls.__current_user = None

    @classmethod
    def get_current_user(cls):
        return cls.__current_user

    @classmethod
    def is_authenticated(cls):
        return cls.__current_user is not None