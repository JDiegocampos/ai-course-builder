"""
Course Repository.

Centralizes all Course persistence operations.
"""

from django.shortcuts import get_object_or_404

from course_builder.models import Course


class CourseRepository:
    """
    Repository for Course entities.
    """

    @staticmethod
    def get(course_id: int) -> Course:
        """
        Retrieves a course by id.
        """
        return get_object_or_404(
            Course,
            pk=course_id,
        )

    @staticmethod
    def save(course: Course):
        """
        Persists changes.
        """
        course.save()
        return course
    
    @staticmethod
    def all():

        return Course.objects.all()


    @staticmethod
    def delete(course):

        course.delete()