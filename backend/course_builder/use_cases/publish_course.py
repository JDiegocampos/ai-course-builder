"""
Publish Course Use Case.

Responsible for publishing a generated course
into Moodle.

Current implementation is a stub.
"""

from course_builder.models import Course
from course_builder.services.moodle_service import (
    MoodleService,
)


class PublishCourseUseCase:

    def __init__(self):

        self.moodle = MoodleService()

    def execute(self, course: Course):

        moodle_course_id = self.moodle.publish_course(
            course
        )

        course.status = Course.Status.PUBLISHED

        course.moodle_course_id = moodle_course_id

        course.save(
            update_fields=[
                "status",
                "moodle_course_id",
            ]
        )

        return {
            "course_id": course.id,
            "moodle_course_id": moodle_course_id,
            "status": course.status,
        }