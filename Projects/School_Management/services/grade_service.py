from entities.grade_record import GradeRecord


class GradeService:

    def __init__(
            self,
            student_repository,
            grade_repository
    ):

        self.__student_repository = (
            student_repository
        )

        self.__grade_repository = (
            grade_repository
        )

    def add_grade(
            self,
            student_id,
            subject_id,
            marks,
            remarks=""
    ):

        student = (
            self.__student_repository
            .get_by_id(student_id)
        )

        if not student:
            raise ValueError(
                "Student not found"
            )

        grade_record = GradeRecord(
            student_id,
            subject_id,
            marks,
            remarks
        )

        self.__grade_repository.add(
            grade_record
        )

        student.add_grade_record(
            grade_record
        )

    def update_grade(
            self,
            student_id,
            subject_id,
            new_marks,
            remarks=""
    ):

        grade_records = (
            self.__grade_repository
            .get_by_id(student_id)
        )

        if not grade_records:
            raise ValueError(
                "No grade records found"
            )

        updated = False

        for grade_record in grade_records:

            if (
                    grade_record.subject_id
                    == subject_id
            ):

                grade_record.marks = new_marks
                grade_record.remarks = remarks

                self.__grade_repository.update(
                    grade_record
                )

                updated = True
                break

        if not updated:
            raise ValueError(
                "Subject grade not found"
            )

    def get_student_grades(self, student_id):

        return (
            self.__grade_repository
            .get_by_id(student_id)
        )