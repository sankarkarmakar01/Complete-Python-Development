from repositories.interfaces.repository_interface import RepositoryInterface


class FacultyRepository(RepositoryInterface):

    def __init__(self):
        self.__faculties = {}

    def add(self, faculty):

        if faculty.faculty_id in self.__faculties:
            raise ValueError(
                "Faculty ID already exists"
            )

        self.__faculties[faculty.faculty_id] = faculty

    def get_by_id(self, faculty_id):
        return self.__faculties.get(faculty_id)

    def get_all(self):
        return list(self.__faculties.values())

    def update(self, faculty):

        if faculty.faculty_id not in self.__faculties:
            raise ValueError(
                "Faculty not found"
            )

        self.__faculties[faculty.faculty_id] = faculty

    def delete(self, faculty_id):

        if faculty_id not in self.__faculties:
            raise ValueError(
                "Faculty not found"
            )

        del self.__faculties[faculty_id]

    def search_by_department(self, department):

        matched_faculties = []

        for faculty in self.__faculties.values():

            if (
                    faculty.department.lower()
                    == department.lower()
            ):
                matched_faculties.append(faculty)

        return matched_faculties