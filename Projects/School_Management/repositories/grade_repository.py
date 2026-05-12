from repositories.interfaces.repository_interface import RepositoryInterface


class GradeRepository(RepositoryInterface):

    def __init__(self):
        self.__grade_records = {}

    def add(self, grade_record):

        student_id = grade_record.student_id

        if student_id not in self.__grade_records:
            self.__grade_records[student_id] = []

        self.__grade_records[student_id].append(
            grade_record
        )

    def get_by_id(self, student_id):

        return self.__grade_records.get(
            student_id,
            []
        )

    def get_all(self):
        return self.__grade_records

    def update(self, updated_grade_record):

        student_id = updated_grade_record.student_id

        if student_id not in self.__grade_records:
            raise ValueError(
                "Grade record not found"
            )

        student_records = self.__grade_records[
            student_id
        ]

        for index, existing_record in enumerate(
                student_records
        ):

            if (
                    existing_record.subject_id
                    == updated_grade_record.subject_id
            ):

                student_records[index] = (
                    updated_grade_record
                )

                return

        raise ValueError(
            "Subject grade record not found"
        )

    def delete(self, student_id):

        if student_id not in self.__grade_records:
            raise ValueError(
                "Grade record not found"
            )

        del self.__grade_records[student_id]