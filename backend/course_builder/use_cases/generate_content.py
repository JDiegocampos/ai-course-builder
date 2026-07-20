"""
Generate Content Use Case.

Coordinates the generation of all educational resources
associated with a course.

Responsibilities
----------------
- Generate lesson content.
- Generate PDF resources.
- Generate images.
- Generate narrated audio.
- Update module status.
- Update course status.
"""

import logging

from django.db import transaction

from course_builder.models import Course, Module
from course_builder.services.ai_service import AIService
from course_builder.services.audio_service import AudioService
from course_builder.services.image_service import ImageService
from course_builder.services.pdf_service import PDFService

logger = logging.getLogger(__name__)


class GenerateContentUseCase:
    """
    Generates all educational resources for every module.
    """

    def __init__(self):

        self.ai_service = AIService()

        self.pdf_service = PDFService()

        self.image_service = ImageService()

        self.audio_service = AudioService()

    def execute(
        self,
        course: Course,
    ) -> Course:
        """
        Executes the complete content generation workflow.

        Parameters
        ----------
        course : Course
            Course to process.

        Returns
        -------
        Course
            Updated course.
        """

        try:

            course.status = Course.Status.GENERATING_CONTENT

            course.save(
                update_fields=[
                    "status",
                ]
            )

            for module in course.modules.all():

                self._generate_module(
                    course,
                    module,
                )

            course.status = Course.Status.READY

            course.save(
                update_fields=[
                    "status",
                ]
            )

        except Exception:

            logger.exception(
                "Unexpected error while generating content."
            )

            course.status = Course.Status.FAILED

            course.save(
                update_fields=[
                    "status",
                ]
            )

        return course

    @transaction.atomic
    def _generate_module(
        self,
        course: Course,
        module: Module,
    ) -> None:
        """
        Generates all resources associated with one module.
        """

        module.status = Module.Status.GENERATING

        module.save(
            update_fields=[
                "status",
            ]
        )

        # --------------------------------------------------
        # Lesson content
        # --------------------------------------------------

        module.content = self.ai_service.generate_module_content(
            course_title=course.title,
            module_title=module.title,
            module_description=module.description,
        )

        module.save(
            update_fields=[
                "content",
            ]
        )

        # --------------------------------------------------
        # PDF
        # --------------------------------------------------

        pdf = self.pdf_service.generate(
            module
        )

        if pdf is not None:

            module.pdf_file = pdf

        # --------------------------------------------------
        # Image
        # --------------------------------------------------

        image = self.image_service.generate(
            module
        )

        if image is not None:

            module.image_file = image

        # --------------------------------------------------
        # Audio
        # --------------------------------------------------

        audio = self.audio_service.generate(
            module
        )

        if audio is not None:

            module.audio_file = audio

        module.status = Module.Status.READY

        module.save(
            update_fields=[
                "content",
                "pdf_file",
                "image_file",
                "audio_file",
                "status",
            ]
        )