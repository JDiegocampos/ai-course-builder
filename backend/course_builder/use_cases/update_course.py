"""
Update Course Use Case.

Allows the user to edit the generated draft
before the content generation starts.
"""

from django.db import transaction

from course_builder.models import Course


class UpdateCourseUseCase:
    """
    Updates editable course fields.
    """

    @transaction.atomic
    def execute(
        self,
        course: Course,
        data: dict,
    ) -> Course:

        course.title = data["title"]

        course.description = data["description"]

        course.save(
            update_fields=[
                "title",
                "description",
            ]
        )

        return course