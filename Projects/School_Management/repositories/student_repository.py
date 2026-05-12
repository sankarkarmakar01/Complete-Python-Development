from entities.user import User
from repositories.interfaces.repository_interface import RepositoryInterface


class StudentRepository(RepositoryInterface):
    
    def __init__(self):
        self.__students = {}
    
    def add(self, student):
        if student.student_id in self.__students:
            raise ValueError(
                "Student ID already already exists"
            )
        self.__students[student.student_id] = student

    def get_by_id(self, student_id):
        return self.__students.get(student_id)

    def get_all(self):
        return list(self.__students.values())

    def update(self, student):
        if student.student_id not in self.__students:
            raise ValueError(
                "Student not found"
            )
        self.__students[student.student_id] = student

    def delete(self, student_id):
        if student_id not in self.__students:
            raise ValueError(
                "Student not found"
            )
        del self.__students[student_id]

    def search_by_name(self, name):
        matched_students = []
        for student in self.__students.values():
            if name.lower() in student.name.lower():
                matched_students.append(student)

        return matched_students