"""
Create Module Use Case.
"""

from django.db import transaction

from course_builder.models import (
    Course,
    Module,
)


class CreateModuleUseCase:
    """
    Creates a new module at the end of the course.
    """

    @transaction.atomic
    def execute(
        self,
        course: Course,
        data: dict,
    ) -> Module:

        last_module = (
            course.modules
            .order_by("-order")
            .first()
        )

        order = 1

        if last_module:
            order = last_module.order + 1

        module = Module.objects.create(
            course=course,
            order=order,
            title=data["title"],
            description=data["description"],
            status=Module.Status.PENDING,
        )

        return module