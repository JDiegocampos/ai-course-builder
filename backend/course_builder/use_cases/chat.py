"""
Chat Use Case.

Allows the user to ask questions about
the generated course.

The complete course context is sent to the AI.
"""

from django.shortcuts import get_object_or_404

from course_builder.models import Course
from course_builder.services.ai_service import AIService


class ChatUseCase:
    """
    Answers questions about a generated course.
    """

    def __init__(self):

        self.ai = AIService()

    def execute(
        self,
        course_id: int,
        question: str,
    ) -> dict:

        course = get_object_or_404(
            Course,
            pk=course_id,
        )

        modules = "\n\n".join(

            f"""
Module:
{module.title}

Description:
{module.description}

Content:
{module.content}
"""

            for module in course.modules.all()

        )

        answer = self.ai.answer_question(

            course_title=course.title,

            course_description=course.description,

            modules=modules,

            question=question,

        )

        return {

            "course": course.title,

            "question": question,

            "answer": answer,

        }