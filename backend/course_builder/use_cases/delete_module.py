"""
Delete Module Use Case.

Deletes a module from a course.
"""

from django.db import transaction

from course_builder.models import Module


class DeleteModuleUseCase:
    """
    Deletes a module.

    Prevents deleting the last module of a course.
    """

    @transaction.atomic
    def execute(
        self,
        module: Module,
    ):

        course = module.course

        if course.modules.count() <= 1:
            raise ValueError(
                "A course must contain at least one module."
            )

        module.delete()

        return course