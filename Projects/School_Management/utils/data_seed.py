from entities.student import Student
from entities.faculty import Faculty


class DataSeed:

    @staticmethod
    def seed_students(student_repository):

        students = [

            Student(
                "U101",
                "Sankar",
                "sankar@gmail.com",
                "password123",
                "S101"
            ),

            Student(
                "U102",
                "Rahul",
                "rahul@gmail.com",
                "password123",
                "S102"
            ),

            Student(
                "U103",
                "Ankit",
                "ankit@gmail.com",
                "password123",
                "S103"
            )
        ]

        for student in students:
            student_repository.add(student)

    @staticmethod
    def seed_faculties(faculty_repository):

        faculties = [

            Faculty(
                "F101",
                "Dr Smith",
                "smith@gmail.com",
                "faculty123",
                "FAC101",
                "Computer Science"
            ),

            Faculty(
                "F102",
                "Dr John",
                "john@gmail.com",
                "faculty123",
                "FAC102",
                "Mathematics"
            )
        ]

        for faculty in faculties:
            faculty_repository.add(faculty)