"""
Generate Course Use Case.

This use case is responsible for generating the initial structure
of a course from a natural language instruction.

Responsibilities
----------------
- Request the AI service to generate a course structure.
- Create the Course entity.
- Create all associated Module entities.
"""

import logging

from django.db import transaction

from course_builder.models import Course, Module
from course_builder.services.ai_service import AIService

logger = logging.getLogger(__name__)


class GenerateCourseUseCase:
    """
    Generates the initial draft of a course.
    """

    def __init__(self):
        self.ai_service = AIService()

    @transaction.atomic
    def execute(
        self,
        instruction: str,
    ) -> Course:
        """
        Generates a course and its modules.

        Parameters
        ----------
        instruction : str
            User prompt describing the desired course.

        Returns
        -------
        Course
            Newly created course.
        """

        try:

            structure = self.ai_service.generate_course_structure(
                instruction
            )

            course = Course.objects.create(
                instruction=instruction,
                title=structure["title"],
                description=structure["description"],
                status=Course.Status.PENDING_CONTENT,
            )

            modules = structure.get(
                "modules",
                [],
            )

            for index, module_data in enumerate(
                modules,
                start=1,
            ):

                Module.objects.create(
                    course=course,
                    order=index,
                    title=module_data["title"],
                    description=module_data["description"],
                )

            logger.info(
                "Course %s generated successfully.",
                course.id,
            )

            return course

        except Exception:

            logger.exception(
                "Unexpected error generating course."
            )

            raise